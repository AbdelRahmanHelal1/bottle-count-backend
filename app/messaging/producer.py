import aio_pika
import json


async def publish_video_task(exchange ,video_name,video_path):
    

    task= {
                "video_name":video_name,
                "video_path":video_path

                }
    
    message = aio_pika.Message(
    body = json.dumps(task).encode(),
    content_type="application/json",
    delivery_mode=aio_pika.DeliveryMode.PERSISTENT
)

    await exchange.publish(
        message,
        routing_key="video_tasks"
    )

    print(f"Message {video_name} published successfully!")