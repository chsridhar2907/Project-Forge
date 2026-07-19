"""Reddit connector backed by Reddit's public JSON endpoints."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import requests
from requests import Response

from services.topic_discovery.models import Topic

DEFAULT_SUBREDDITS = ("technology", "artificial", "programming", "entrepreneur")


@dataclass(frozen=True, slots=True)
class RedditConnectorConfig:
    """Runtime configuration for the Reddit public JSON connector."""

    request_timeout_seconds: float = 5.0
    user_agent: str = "ProjectForge/0.1.0"
    enabled_subreddits: tuple[str, ...] = DEFAULT_SUBREDDITS


class RedditConnector:
    """Discover topic candidates from configured Reddit subreddit feeds."""

    def __init__(
        self,
        config: RedditConnectorConfig | None = None,
        request_get: Callable[..., Response] = requests.get,
    ) -> None:
        """Create a connector with configurable HTTP behavior and subreddits."""
        self._config = config or RedditConnectorConfig()
        self._request_get = request_get

    def fetch_topics(self) -> list[Topic]:
        """Return normalized Reddit topics, skipping any failed subreddit request."""
        topics: list[Topic] = []
        for subreddit in self._config.enabled_subreddits:
            try:
                response = self._request_get(
                    f"https://www.reddit.com/r/{subreddit}/hot.json",
                    headers={"User-Agent": self._config.user_agent},
                    timeout=self._config.request_timeout_seconds,
                )
                response.raise_for_status()
                payload = response.json()
            except requests.RequestException, ValueError:
                continue

            topics.extend(self._normalize_topics(payload, subreddit))
        return topics

    @staticmethod
    def _normalize_topics(payload: Any, subreddit: str) -> list[Topic]:
        """Convert a Reddit listing payload into validated topic models."""
        if not isinstance(payload, dict):
            return []

        listing_data = payload.get("data")
        if not isinstance(listing_data, dict):
            return []

        children = listing_data.get("children")
        if not isinstance(children, list):
            return []

        topics: list[Topic] = []
        for child in children:
            if not isinstance(child, dict):
                continue

            post = child.get("data")
            if not isinstance(post, dict):
                continue

            title = post.get("title")
            score = post.get("score")
            if (
                not isinstance(title, str)
                or not title.strip()
                or isinstance(score, bool)
                or not isinstance(score, int | float)
            ):
                continue

            topics.append(
                Topic(
                    title=title,
                    source="reddit",
                    category=subreddit,
                    score=float(score),
                )
            )

        return topics
