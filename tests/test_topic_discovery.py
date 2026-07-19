"""Unit tests for the Sprint 1 topic discovery implementation."""

from services.connectors.manager import ConnectorManager
from services.connectors.static import (
    NewsConnector,
    YouTubeStaticConnector,
)
from services.topic_discovery.models import Topic
from services.topic_discovery.service import TopicService, create_default_topic_service
from services.topic_normalization.service import NormalizationService


def test_youtube_static_connector_returns_typed_topics() -> None:
    """The active MVP connector returns complete topic objects."""
    topics = YouTubeStaticConnector().fetch_topics()

    assert len(topics) == 3
    assert all(isinstance(topic, Topic) for topic in topics)
    assert all(topic.source == "youtube" for topic in topics)
    assert all(topic.title and topic.category and topic.score >= 0 for topic in topics)


def test_news_connector_returns_no_topics() -> None:
    """The inactive news connector placeholder must not add topics."""
    assert NewsConnector().fetch_topics() == []


def test_topic_service_uses_the_connector_manager() -> None:
    """The service delegates connector execution to its manager."""
    service = TopicService(
        connector_manager=ConnectorManager(
            connectors=(YouTubeStaticConnector(), NewsConnector())
        ),
        normalization_service=NormalizationService(),
    )

    topics = service.discover_topics()

    assert len(topics) == 3
    assert [topic.title for topic in topics] == [
        "Top AI Tools",
        "Python Automation",
        "ChatGPT Tips",
    ]


def test_default_service_configures_the_sprint_one_connectors() -> None:
    """The default composition is created without executing live connectors."""
    assert isinstance(create_default_topic_service(), TopicService)
