from fastapi.testclient import TestClient

from src import app as app_module
from src.app import app

client = TestClient(app)


def test_signup_rejects_full_activity():
    activity_name = "Chess Club"

    activity = app_module.activities[activity_name]
    original_participants = activity["participants"]
    activity["participants"] = [f"student{i}@mergington.edu" for i in range(12)]

    try:
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": "new@mergington.edu"},
        )

        assert response.status_code == 400
        assert "full" in response.json()["detail"].lower()
    finally:
        activity["participants"] = original_participants
