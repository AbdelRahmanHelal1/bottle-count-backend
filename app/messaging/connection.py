import aio_pika
from dotenv import load_dotenv
from app.core.config import BASE_DIR 
import os


load_dotenv(BASE_DIR/".env")

RABBITMQ_URL=os.getenv("RABBITMQ_URL")

async def connect_to_rabbitmq():

    if not RABBITMQ_URL:
        raise ValueError("RABBITMQ_URL is not configured!")
    
    connection= await aio_pika.connect_robust(RABBITMQ_URL)

    return connection


async def create_channel(connection):

    channel=await connection.channel()

    return channel

async def create_queue(
    channel,
    queue_name: str,
    durable: bool = True,
    arguments: dict | None = None
            ):

    queue = await channel.declare_queue(
        queue_name,
        durable=durable,
        arguments=arguments
                    )

    return queue

async def create_exchange(
    channel,
    exchange_name: str,
    exchange_type: aio_pika.ExchangeType = aio_pika.ExchangeType.DIRECT,
    durable: bool = True
):

    exchange = await channel.declare_exchange(
        exchange_name,
        type=exchange_type,
        durable=durable
    )

    return exchange

async def bind_queue(queue, exchange, routing_key: str):
    await queue.bind(
        exchange,
        routing_key=routing_key
    )


