from fastapi import FastAPI



app=FastAPI(title="BottleCount")

@app.get("/health")
def health():
    return {"status": "ok"}