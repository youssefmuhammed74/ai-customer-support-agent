
from fastapi.testclient import TestClient
import api

client = TestClient(api.app)


def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200
    assert "running" in response.json()["message"]


def test_chat_endpoint(monkeypatch):

    # Mock the AI agent to avoid calling Groq
    def fake_chat(message, thread_id):
        return "Your order has been shipped."

    monkeypatch.setattr(
        api,
        "chat_with_agent",
        fake_chat
    )

    response = client.post(
        "/chat",
        json={
            "message": "Where is order 1025?",
            "thread_id": "test-thread"
        }
    )

    assert response.status_code == 200
    assert response.json()["answer"] == (
        "Your order has been shipped."
    )


def test_handoff_endpoint():

    response = client.post(
        "/handoff",
        json={
            "thread_id": "test-thread",
            "reason": "I need human support"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["ticket"]["thread_id"] == "test-thread"
    assert data["ticket"]["status"] == "pending"
