import pytest
from fastapi.testclient import TestClient

from app.main import app
from seed_database import seed


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """Seed a fresh database before the test session."""
    seed()


@pytest.fixture()
def client():
    """Provide a TestClient for the FastAPI app."""
    return TestClient(app)
