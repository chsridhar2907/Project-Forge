"""Execution management for registered topic connectors."""

from collections.abc import Sequence

from services.connectors.base import TopicConnector
from services.topic_discovery.models import Topic


class ConnectorManager:
    """Execute registered connectors and aggregate their topic candidates."""

    def __init__(self, connectors: Sequence[TopicConnector]) -> None:
        """Create a manager for the supplied topic connectors."""
        self._connectors = connectors

    def collect_topics(self) -> list[Topic]:
        """Execute every registered connector and collect its topic candidates."""
        topics: list[Topic] = []
        for connector in self._connectors:
            topics.extend(connector.fetch_topics())
        return topics
