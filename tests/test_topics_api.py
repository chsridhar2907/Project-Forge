"""API contract tests for the topic discovery endpoint."""

from fastapi.testclient import TestClient

from apps.api.main import app
from apps.api.routes.topics import get_topic_service
from services.connectors.manager import ConnectorManager
from services.connectors.static import YouTubeStaticConnector
from services.topic_discovery.models import TopicDiscoveryResponse
from services.topic_discovery.service import TopicService
from services.topic_normalization.service import NormalizationService


def test_get_topics_returns_the_documented_contract() -> None:
    """The topics endpoint returns a successful, schema-valid topic response."""
    app.dependency_overrides[get_topic_service] = lambda: TopicService(
        connector_manager=ConnectorManager(connectors=(YouTubeStaticConnector(),)),
        normalization_service=NormalizationService(),
    )
    try:
        response = TestClient(app).get("/topics/")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200

    payload = response.json()
    assert set(payload) == {"status", "count", "topics"}
    assert payload["status"] == "success"
    assert payload["count"] == len(payload["topics"])

    TopicDiscoveryResponse.model_validate(payload)

    required_topic_fields = {"title", "source", "category", "score"}
    assert all(set(topic) == required_topic_fields for topic in payload["topics"])
