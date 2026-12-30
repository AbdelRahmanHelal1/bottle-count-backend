import pytest
from fastapi.testclient import TestClient
from app.main import app

# Define a fixture to provide a reusable test client    
@pytest.fixture
def client():

    # Create and return a TestClient instance for testing API endpoints
    return TestClient(app)
