"""Unit tests for the Reddit connector."""

from unittest.mock import Mock

import requests

from services.connectors.reddit import RedditConnector, RedditConnectorConfig


def test_reddit_connector_normalizes_posts_from_a_public_listing() -> None:
    """A successful Reddit listing is normalized into topic models."""
    response = Mock()
    response.json.return_value = {
        "data": {
            "children": [
                {"data": {"title": "Useful Python tip", "score": 42}},
                {"data": {"title": "AI discussion", "score": 18}},
            ]
        }
    }
    request_get = Mock(return_value=response)
    config = RedditConnectorConfig(
        request_timeout_seconds=2.5,
        user_agent="ProjectForgeTests/1.0",
        enabled_subreddits=("programming",),
    )

    topics = RedditConnector(config=config, request_get=request_get).fetch_topics()

    assert [
        (topic.title, topic.source, topic.category, topic.score) for topic in topics
    ] == [
        ("Useful Python tip", "reddit", "programming", 42.0),
        ("AI discussion", "reddit", "programming", 18.0),
    ]
    request_get.assert_called_once_with(
        "https://www.reddit.com/r/programming/hot.json",
        headers={"User-Agent": "ProjectForgeTests/1.0"},
        timeout=2.5,
    )


def test_reddit_connector_returns_empty_topics_on_timeout() -> None:
    """Request timeouts are isolated and do not propagate to callers."""
    request_get = Mock(side_effect=requests.Timeout())
    connector = RedditConnector(
        config=RedditConnectorConfig(enabled_subreddits=("technology",)),
        request_get=request_get,
    )

    assert connector.fetch_topics() == []


def test_reddit_connector_returns_empty_topics_on_http_error() -> None:
    """HTTP errors are isolated and do not propagate to callers."""
    response = Mock()
    response.raise_for_status.side_effect = requests.HTTPError()
    connector = RedditConnector(
        config=RedditConnectorConfig(enabled_subreddits=("technology",)),
        request_get=Mock(return_value=response),
    )

    assert connector.fetch_topics() == []


def test_reddit_connector_returns_empty_topics_on_invalid_json() -> None:
    """Invalid JSON is isolated and does not propagate to callers."""
    response = Mock()
    response.json.side_effect = ValueError("invalid JSON")
    connector = RedditConnector(
        config=RedditConnectorConfig(enabled_subreddits=("technology",)),
        request_get=Mock(return_value=response),
    )

    assert connector.fetch_topics() == []
