import asyncio
import aio_pika
from app.services.counting import process_video 
import json
from app.messaging.setup import setup_rabbitmq

from app.messaging.connection import (
    connect_to_rabbitmq,
    create_channel
            )


def get_retry_count(message):

    headers = message.headers or {}

    x_death = headers.get("x-death", [])

    for death in x_death:

        if (
            death.get("queue") == "video_tasks"
            and death.get("reason") == "rejected"
        ):
            return death.get("count", 0)

    return 0


async def callback(message: aio_pika.IncomingMessage,dead_letter_exchange):

    retry_count = get_retry_count(message)

    print(f"Received: {message.body.decode()}")
    print(f"Previous failures: {retry_count}")

    if retry_count < 2:

        try:
          
            task=json.loads(message.body.decode())

            await asyncio.to_thread(process_video, task["video_path"], task["video_name"])

            await message.ack()
        except Exception as e:

            print(f"ُERROR : {e}")

            await message.nack(requeue=False)

    else:

        print("Maximum retries reached!")

        dead_letter_message = aio_pika.Message(
            body=message.body,
            headers=message.headers,
            delivery_mode=aio_pika.DeliveryMode.PERSISTENT
        )

        await dead_letter_exchange.publish(
            dead_letter_message,
            routing_key="failed"
        )

        await message.ack()

        print("Message moved to Dead Letter Queue!")


async def main():
    connection = await connect_to_rabbitmq()
    print("Connected to RabbitMQ successfully!")

    channel = await create_channel(connection)
    print("Channel created successfully!")

    exchanges = await setup_rabbitmq(channel)

    await channel.set_qos(prefetch_count=1)

    queue = await channel.get_queue("video_tasks")

    print(f"Connected to queue: {queue.name}")

    dead_letter_exchange = exchanges["dead_letter_exchange"]


    await queue.consume(
             lambda message: callback(message, dead_letter_exchange)
)

    print("Waiting for messages...")


    await asyncio.Future()

    # await connection.close()


if __name__ == "__main__":
    asyncio.run(main())