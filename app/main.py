from fastapi import FastAPI
from app.database.connection import engine,Base
from app.database import models
from app.api.routes import videos
from app.messaging.connection import (connect_to_rabbitmq,create_channel)

Base.metadata.create_all(bind=engine)




async def lifespan(app:FastAPI):

    connection = await connect_to_rabbitmq()


    channel = await create_channel(connection)

    exchange = await channel.get_exchange(
                    "main_exchange",
                    ensure=True
                         )

    app.state.rabbitmq_connection = connection
    app.state.rabbitmq_exchange = exchange

    print("FastAPI connected to RabbitMQ!")

    yield

    # Shutdown
    await connection.close()

    print("RabbitMQ connection closed!")
 
app=FastAPI(title="BottleCount",lifespan=lifespan)
@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(videos.router)