from fastapi import FastAPI
from app.database.connection import engine,Base
from app.database import models
from app.api.routes import videos

Base.metadata.create_all(bind=engine)

app=FastAPI(title="BottleCount")

@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(videos.router)