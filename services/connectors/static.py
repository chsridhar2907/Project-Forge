"""Static connector implementations used before external integrations exist."""

from services.topic_discovery.models import Topic


class YouTubeStaticConnector:
    """Return static YouTube topic examples for the Sprint 1 MVP."""

    def fetch_topics(self) -> list[Topic]:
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


class NewsConnector:
    """Placeholder for a future news topic connector."""

    def fetch_topics(self) -> list[Topic]:
        """Return no topics until a news integration is implemented."""
        return []
