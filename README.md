
BottleCount
Production line bottle counting system. Upload a video of a production line, and the system counts the bottles passing on it and stores the result in a database.

How it works
Upload video, then the counting job goes through RabbitMQ to a worker that counts bottles with YOLO and tracking, and the result is saved in SQL and can be queried through the API.

Current status
FastAPI app with a health endpoint, SQLite database with a count results table, and a video upload endpoint tested with Postman.

Run
python -m pip install -r requirements.txt

uvicorn app.main:app --reload