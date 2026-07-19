"""Models produced by topic normalization."""

from services.topic_discovery.models import Topic


class NormalizedTopic(Topic):
    """A topic retained after deterministic normalization and deduplication."""
