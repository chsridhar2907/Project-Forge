"""Reusable connector framework for Project Forge."""

from services.connectors.base import TopicConnector
from services.connectors.manager import ConnectorManager
from services.connectors.reddit import RedditConnector, RedditConnectorConfig
from services.connectors.static import (
    NewsConnector,
    YouTubeStaticConnector,
)

__all__ = [
    "ConnectorManager",
    "NewsConnector",
    "RedditConnector",
    "RedditConnectorConfig",
    "TopicConnector",
    "YouTubeStaticConnector",
]
