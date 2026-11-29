import pytest

from fastapi.testclient import TestClient

from src.main import app
from src.database import reset_data

@pytest.fixture()
def client():
    reset_data()

    with TestClient(app) as test_client:
        yield test_client

    reset_data()