"""Business logic for discovering content topics."""

from services.connectors.manager import ConnectorManager
from services.connectors.reddit import RedditConnector
from services.connectors.static import (
    NewsConnector,
    YouTubeStaticConnector,
)
from services.topic_normalization.models import NormalizedTopic
from services.topic_normalization.service import NormalizationService


class TopicService:
    """Discover and normalize topic candidates from registered connectors."""

    def __init__(
        self,
        connector_manager: ConnectorManager,
        normalization_service: NormalizationService,
    ) -> None:
        """Create the service with connector and normalization dependencies."""
        self._connector_manager = connector_manager
        self._normalization_service = normalization_service

    def discover_topics(self) -> list[NormalizedTopic]:
        """Collect and deterministically normalize topic candidates without ranking."""
        topics = self._connector_manager.collect_topics()
        return self._normalization_service.normalize_topics(topics)


def create_default_topic_service() -> TopicService:
    """Create the default service with the registered Sprint 1 connectors."""
    return TopicService(
        connector_manager=ConnectorManager(
            connectors=(
                YouTubeStaticConnector(),
                RedditConnector(),
                NewsConnector(),
            )
        ),
        normalization_service=NormalizationService(),
    )
