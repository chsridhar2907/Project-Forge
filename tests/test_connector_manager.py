"""Unit tests for the connector manager."""

from services.connectors.manager import ConnectorManager
from services.topic_discovery.models import Topic


class StubConnector:
    """Simple in-memory connector used to test manager behavior."""

    def __init__(self, topics: list[Topic]) -> None:
        """Create a connector that returns the supplied topic list."""
        self._topics = topics

    def fetch_topics(self) -> list[Topic]:
        """Return the configured test topics."""
        return self._topics


def test_connector_manager_collects_topics_from_all_connectors() -> None:
    """All registered connectors are executed and their topics are aggregated."""
    first_topic = Topic(
        title="First topic", source="first", category="Testing", score=0.5
    )
    second_topic = Topic(
        title="Second topic", source="second", category="Testing", score=0.6
    )
    manager = ConnectorManager(
        connectors=(StubConnector([first_topic]), StubConnector([second_topic]))
    )

    topics = manager.collect_topics()

    assert topics == [first_topic, second_topic]


def test_connector_manager_returns_no_topics_without_connectors() -> None:
    """An empty connector registry produces an empty topic list."""
    assert ConnectorManager(connectors=()).collect_topics() == []
