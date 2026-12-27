🍼 BottleCount

Production line bottle counting system — upload a video, and BottleCount counts every bottle crossing the line using YOLO with tracking, then saves the count and the rate per minute to a database. Processing happens in the background through RabbitMQ, so uploads return instantly.

🏗️ Architecture
text
Client
  │
  ▼
FastAPI Upload Endpoint ──► Save video to storage/videos
  │
  ▼
Producer ──► RabbitMQ (main_exchange)
  │
  ▼
video_tasks Queue
  │
  ▼
Worker ──► YOLO + ByteTrack counting
  │
  ▼
SQLite (count, rate per minute, timestamp)


Failure handling: if processing fails, the message moves to a retry queue with a 10-second delay and is tried again. After the maximum retries, it lands in a dead letter queue for inspection.

🧰 Tech Stack
Part	Technology
API	FastAPI
Messaging	RabbitMQ + aio-pika
Vision	YOLO + ByteTrack, OpenCV
Database	SQLite + SQLAlchemy
Containers	Docker
🚀 Run

1. Start RabbitMQ

bash
docker run -d --name rabbitmq -p 5672:5672 -p 15672:15672 rabbitmq:3-management


Management dashboard: http://localhost:15672

2. Configure environment

Create a .env file in the project root:

env
RABBITMQ_URL=amqp://user:password@localhost:5672/


3. Install dependencies

bash
python -m pip install -r requirements.txt


4. Run the API

bash
uvicorn app.main:app --reload --port 8001


5. Run the worker (separate terminal)

bash
python -m app.workers.worker

🔌 Endpoints
Method	Endpoint	Description
POST	/videos/Upload	Upload a video and queue it for counting
GET	/videos/result	List saved counting results
GET	/health	Health check
✅ Current Status

Working end to end: video upload → RabbitMQ task → worker counting → result saved → results query, with retry and dead letter queue on failure.