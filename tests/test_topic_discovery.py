"""Unit tests for the Sprint 1 topic discovery implementation."""

from services.topic_discovery.models import Topic
from services.topic_discovery.providers import (
    NewsProvider,
    RedditProvider,
    YouTubeProvider,
)
from services.topic_discovery.service import TopicService, create_default_topic_service


def test_youtube_provider_returns_typed_topics() -> None:
    """The active MVP provider returns complete topic objects."""
    topics = YouTubeProvider().discover_topics()

    assert len(topics) == 3
    assert all(isinstance(topic, Topic) for topic in topics)
    assert all(topic.source == "youtube" for topic in topics)
    assert all(topic.title and topic.category and topic.score >= 0 for topic in topics)


def test_placeholder_providers_return_no_topics() -> None:
    """Inactive provider placeholders must not add topic candidates."""
    assert RedditProvider().discover_topics() == []
    assert NewsProvider().discover_topics() == []


def test_topic_service_aggregates_configured_providers() -> None:
    """The service owns provider aggregation rather than the API route."""
    service = TopicService(
        providers=(YouTubeProvider(), RedditProvider(), NewsProvider())
    )

    topics = service.discover_topics()

    assert len(topics) == 3
    assert [topic.title for topic in topics] == [
        "Top AI Tools",
        "Python Automation",
        "ChatGPT Tips",
    ]


def test_default_service_configures_the_sprint_one_providers() -> None:
    """The default composition includes active and placeholder providers."""
    assert len(create_default_topic_service().discover_topics()) == 3
