"""Deterministic topic normalization and deduplication logic."""

import re
from collections.abc import Sequence

from services.topic_discovery.models import Topic
from services.topic_normalization.models import NormalizedTopic

_PUNCTUATION_PATTERN = re.compile(r"[\W_]+")
_WHITESPACE_PATTERN = re.compile(r"\s+")


class NormalizationService:
    """Normalize titles and merge exact normalized-topic duplicates."""

    def normalize_topics(self, topics: Sequence[Topic]) -> list[NormalizedTopic]:
        """Merge matching normalized titles while preserving first-seen metadata order."""
        grouped_topics: dict[str, list[Topic]] = {}
        for topic in topics:
            normalized_title = self.normalize_title(topic.title)
            grouped_topics.setdefault(normalized_title, []).append(topic)

        return [
            self._merge_topics(duplicate_topics)
            for duplicate_topics in grouped_topics.values()
        ]

    @staticmethod
    def normalize_title(title: str) -> str:
        """Normalize a title by removing case, punctuation, and excess whitespace."""
        without_punctuation = _PUNCTUATION_PATTERN.sub(" ", title.casefold())
        return _WHITESPACE_PATTERN.sub(" ", without_punctuation).strip()

    @staticmethod
    def _merge_topics(topics: Sequence[Topic]) -> NormalizedTopic:
        """Create one topic with first-seen metadata and an average duplicate score."""
        first_topic = topics[0]
        merged_score = sum(topic.score for topic in topics) / len(topics)
        return NormalizedTopic(
            title=first_topic.title,
            source=first_topic.source,
            category=first_topic.category,
            score=merged_score,
        )
