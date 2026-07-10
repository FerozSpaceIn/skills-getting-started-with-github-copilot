import copy

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def client():
    """Provide a test client with a fresh copy of activities for each test."""
    original_activities = copy.deepcopy(activities)
    activities.clear()
    activities.update(copy.deepcopy(original_activities))

    with TestClient(app) as test_client:
        yield test_client

    activities.clear()
    activities.update(copy.deepcopy(original_activities))
