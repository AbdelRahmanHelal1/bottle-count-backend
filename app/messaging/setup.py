import aio_pika

from app.messaging.connection import (
    create_exchange,
    create_queue,
    bind_queue
)


async def setup_rabbitmq(channel):

    main_exchange = await create_exchange(
        channel,
        "main_exchange",
        aio_pika.ExchangeType.DIRECT
    )

    dead_letter_exchange = await create_exchange(
        channel,
        "dead_letter_exchange",
        aio_pika.ExchangeType.DIRECT
    )


    retry_exchange = await create_exchange(
    channel,
    "retry_exchange",
    aio_pika.ExchangeType.DIRECT
    )


    video_queue = await create_queue(
    channel,
    "video_tasks",
    arguments={
        "x-dead-letter-exchange": "retry_exchange",
        "x-dead-letter-routing-key": "retry"
    }
    )

    dead_letter_queue = await create_queue(
        channel,
        "dead_letter_queue"
    )


    retry_queue = await create_queue(
        channel,
        "retry_queue",
        arguments={
            "x-message-ttl": 10000,
            "x-dead-letter-exchange": "main_exchange",
            "x-dead-letter-routing-key": "video_tasks"
        }
    )


    await bind_queue(
        video_queue,
        main_exchange,
        "video_tasks"
    )

    await bind_queue(
        retry_queue,
        retry_exchange,
        "retry"
    )

    await bind_queue(
        dead_letter_queue,
        dead_letter_exchange,
        "failed"
    )


    return {
        "main_exchange": main_exchange,
        "dead_letter_exchange": dead_letter_exchange
    }