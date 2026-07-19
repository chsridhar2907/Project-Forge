"""API contract tests for the topic discovery endpoint."""

from fastapi.testclient import TestClient

from apps.api.main import app
from services.topic_discovery.models import TopicDiscoveryResponse


def test_get_topics_returns_the_documented_contract() -> None:
    """The topics endpoint returns a successful, schema-valid topic response."""
    response = TestClient(app).get("/topics/")

    assert response.status_code == 200

    payload = response.json()
    assert set(payload) == {"status", "count", "topics"}
    assert payload["status"] == "success"
    assert payload["count"] == len(payload["topics"])

    TopicDiscoveryResponse.model_validate(payload)

    required_topic_fields = {"title", "source", "category", "score"}
    assert all(set(topic) == required_topic_fields for topic in payload["topics"])
