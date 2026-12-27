# 🍼 BottleCount
### Production Line Bottle Counting System

BottleCount is a computer vision-based system that automatically counts bottles moving along a production line.

Upload a video, and BottleCount uses **YOLO and ByteTrack** to detect and track bottles crossing a predefined counting line. It then calculates the total count and production rate per minute and stores the results in a database.

Video processing runs asynchronously in the background using RabbitMQ, allowing the API to respond immediately without waiting for processing to finish.

---

## 🏗️ System Architecture

```text
          Client
            |
            ▼
    FastAPI Upload Endpoint
            |
            ▼
    Save Video to Storage
       (storage/videos)
            |
            ▼
         Producer
            |
            ▼
    RabbitMQ (main_exchange)
            |
            ▼
       video_tasks
            |
            ▼
          Worker
            |
            ▼
     YOLO + ByteTrack
      Bottle Counting
            |
            ▼
          SQLite
            |
            ▼
    Count & Production Rate
```

### Failure Handling

BottleCount includes a message retry mechanism to handle processing failures:

- **Retry Queue:** Failed messages are delayed for 10 seconds before being retried.
- **Maximum Retries:** Messages are retried up to the configured limit.
- **Dead Letter Queue (DLQ):** Messages that exceed the retry limit are moved to a separate queue for inspection.

---

## 🧰 Tech Stack

| Component | Technology |
|---|---|
| Backend API | FastAPI |
| Message Broker | RabbitMQ |
| Async Messaging | aio-pika |
| Object Detection | YOLO |
| Object Tracking | ByteTrack |
| Video Processing | OpenCV |
| Database | SQLite |
| ORM | SQLAlchemy |
| Containerization | Docker |

---

## 📁 Project Structure

```text
BottleCount/
│
├── app/
│   ├── api/
│   │   └── routes/
│   ├── core/
│   ├── database/
│   ├── messaging/
│   ├── vision/
│   ├── workers/
│   └── main.py
│
├── storage/
│   └── videos/
│
├── tests/
├── .env
├── .gitignore
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/AbdelRahmanHelal1/bottle-count-backend.git

cd bottle-count-backend
```

### 2. Start RabbitMQ

```bash
docker run -d \
  --name rabbitmq \
  -p 5672:5672 \
  -p 15672:15672 \
  rabbitmq:3-management
```

RabbitMQ Management Dashboard:

http://localhost:15672

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
RABBITMQ_URL=amqp://user:password@localhost:5672/
```

Replace `user` and `password` with your RabbitMQ credentials.

### 4. Install Dependencies

```bash
python -m venv .venv
```

Activate the virtual environment:

**Windows:**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

### 5. Run the API

```bash
uvicorn app.main:app --reload --port 8001
```

API documentation:

http://127.0.0.1:8001/docs

### 6. Run the Worker

Open a separate terminal and activate the virtual environment, then run:

```bash
python -m app.workers.worker
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/videos/Upload` | Upload a video and publish a processing task |
| `GET` | `/videos/result` | Retrieve saved counting results |
| `GET` | `/health` | Check API health |

---

## ⚙️ Processing Workflow

1. The client uploads a video through the FastAPI endpoint.
2. The API saves the video in `storage/videos`.
3. The Producer publishes a JSON task containing the video name and path to RabbitMQ.
4. The Worker consumes the task asynchronously.
5. YOLO detects bottles while ByteTrack tracks individual objects.
6. The counting logic detects bottles crossing the predefined line.
7. The total count and production rate per minute are saved in SQLite.
8. The Worker acknowledges the message after successful processing.

---

## 📊 Results

Each processing result stores:

- Video name
- Total bottle count
- Production rate per minute
- Processing timestamp

---

## 🛠️ Future Improvements

- Real-time video monitoring.
- Support for multiple production lines.
- Dashboard for production analytics.
- Docker Compose deployment for the complete system.
- Improved worker scalability and monitoring.

---

## 👨‍💻 Author

**Abdelrahman Helal**

[GitHub](https://github.com/AbdelRahmanHelal1)