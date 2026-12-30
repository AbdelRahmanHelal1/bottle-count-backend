from fastapi.testclient import TestClient
from app.main import app
from tests.conftest import client

def test_healthy_check(client):

    # Send a GET request to healthy endpoint
    response=client.get("/health")

    # Check that the request was successful
    assert response.status_code ==200 

    # Check the returned JSON response
    assert response.json()=={"status": "ok"}




