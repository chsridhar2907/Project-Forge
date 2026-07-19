"""Provider interfaces and Sprint 1 topic providers."""

from typing import Protocol

from services.topic_discovery.models import Topic


class TopicProvider(Protocol):
    """Contract implemented by each source of topic candidates."""

    def discover_topics(self) -> list[Topic]:
        """Return topic candidates available from this provider."""


class YouTubeProvider:
    """Return static YouTube topic examples for the Sprint 1 MVP."""

    def discover_topics(self) -> list[Topic]:
        """Return the current static set of YouTube topic candidates."""
        return [
            Topic(
                title="Top AI Tools",
                source="youtube",
                category="AI tools",
                score=0.9,
            ),
            Topic(
                title="Python Automation",
                source="youtube",
                category="Programming",
                score=0.8,
            ),
            Topic(
                title="ChatGPT Tips",
                source="youtube",
                category="AI tools",
                score=0.7,
            ),
        ]


class RedditProvider:
    """Placeholder for a future Reddit-based topic provider."""

    def discover_topics(self) -> list[Topic]:
        """Return no topics until external Reddit integration is implemented."""
        return []


class NewsProvider:
    """Placeholder for a future news-based topic provider."""

    def discover_topics(self) -> list[Topic]:
        """Return no topics until external news integration is implemented."""
        return []
