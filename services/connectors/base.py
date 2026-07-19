"""Connector contracts shared across Project Forge integrations."""

from typing import Protocol

from services.topic_discovery.models import Topic


class TopicConnector(Protocol):
    """Contract for connectors that supply content topic candidates."""

    def fetch_topics(self) -> list[Topic]:
        """Return topic candidates supplied by this connector."""
