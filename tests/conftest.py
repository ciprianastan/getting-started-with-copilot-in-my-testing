from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def reset_activities_state():
    """Reset in-memory activity data after each test for isolation."""
    snapshot = deepcopy(activities)
    yield
    activities.clear()
    activities.update(deepcopy(snapshot))
