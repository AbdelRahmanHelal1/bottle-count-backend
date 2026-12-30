
from unittest.mock import AsyncMock, patch,MagicMock
from app.api.routes import videos
from app.core import config
from tests.conftest import client
from app.main import app
from app.database.connection import get_db

def test_upload_check(client,tmp_path,monkeypatch):

    # Create a mock for the asynchronous RabbitMQ publishing function
    mock_publish=AsyncMock()

    # Replace the real storage directory with a temporary directory
    monkeypatch.setattr(config,"STORAGE_DIR",tmp_path)
    
    # Set a placeholder RabbitMQ exchange for the test
    app.state.rabbitmq_exchange = object()

    
    # Temporarily replace publish_video_task with our mock
    with patch.object(videos, "publish_video_task", mock_publish):

         # Prepare a fake video file for the upload request
        files={
        "file":("test.mp4",b"fake video","video.mp4")

            }

        

        # Send a POST request to upload the video
        response=client.post("/videos/Upload",files=files)

         # Check that the request was successful
        assert response.status_code ==200 

        # Check the returned JSON response
        assert response.json()=={
            "filename": "test.mp4",
            "size": len(b"fake video")
            }
        
        # Verify that the uploaded file was saved successfully
        assert (tmp_path / "test.mp4").exists()
        
        # Verify that the RabbitMQ publishing function was awaited once
        mock_publish.assert_awaited_once()

def test_result_check(client,monkeypatch):

    # Create a fake database session
    mock_db=MagicMock()

    # Make query().all() return an empty list
    mock_db.query.return_value.all.return_value = []

    # Replace the real get_db dependency
    monkeypatch.setitem(
        app.dependency_overrides,
        get_db,
        lambda: mock_db

    )

    # Send GET request
    response=client.get("/videos/result")

    # Check response
    assert response.status_code ==200

    assert response.json()=={
            "result":[]
    }


