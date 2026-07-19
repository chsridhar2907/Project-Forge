"""Business logic for discovering content topics."""

from collections.abc import Sequence

from services.topic_discovery.models import Topic
from services.topic_discovery.providers import (
    NewsProvider,
    RedditProvider,
    TopicProvider,
    YouTubeProvider,
)


class TopicService:
    """Aggregate topic candidates from configured discovery providers."""

    def __init__(self, providers: Sequence[TopicProvider]) -> None:
        """Create the service with the providers it should query."""
        self._providers = providers

    def discover_topics(self) -> list[Topic]:
        """Collect topic candidates without applying AI-based ranking."""
        topics: list[Topic] = []
        for provider in self._providers:
            topics.extend(provider.discover_topics())
        return topics


def create_default_topic_service() -> TopicService:
    """Create the Sprint 1 service with all available provider slots."""
    return TopicService(
        providers=(
            YouTubeProvider(),
            RedditProvider(),
            NewsProvider(),
        )
    )
