"""Unit tests for deterministic topic normalization."""

from services.connectors.manager import ConnectorManager
from services.topic_discovery.models import Topic
from services.topic_discovery.service import TopicService
from services.topic_normalization.models import NormalizedTopic
from services.topic_normalization.service import NormalizationService


class StubConnector:
    """In-memory connector that returns configured topic candidates."""

    def __init__(self, topics: list[Topic]) -> None:
        """Create a connector with deterministic topic output."""
        self._topics = topics

    def fetch_topics(self) -> list[Topic]:
        """Return the configured topic candidates."""
        return self._topics


def test_normalization_service_merges_case_punctuation_and_whitespace_variants() -> (
    None
):
    """Equivalent title variants merge into one topic with an average score."""
    topics = [
        Topic(title="Build AI Tools", source="youtube", category="AI", score=1.0),
        Topic(
            title="build-ai tools!", source="reddit", category="technology", score=3.0
        ),
        Topic(title="BUILD   AI... TOOLS", source="news", category="AI", score=5.0),
    ]

    normalized_topics = NormalizationService().normalize_topics(topics)

    assert normalized_topics == [
        NormalizedTopic(
            title="Build AI Tools",
            source="youtube",
            category="AI",
            score=3.0,
        )
    ]


def test_normalization_service_preserves_distinct_titles_and_first_seen_order() -> None:
    """Distinct normalized titles remain in deterministic input order."""
    topics = [
        Topic(title="Python Tips", source="youtube", category="Programming", score=1.0),
        Topic(title="AI Tools", source="reddit", category="technology", score=2.0),
        Topic(title="python tips!", source="news", category="Programming", score=3.0),
    ]

    normalized_topics = NormalizationService().normalize_topics(topics)

    assert [topic.title for topic in normalized_topics] == ["Python Tips", "AI Tools"]
    assert [topic.score for topic in normalized_topics] == [2.0, 2.0]


def test_normalization_service_returns_no_topics_for_empty_input() -> None:
    """Empty connector output remains empty after normalization."""
    assert NormalizationService().normalize_topics([]) == []


def test_topic_service_normalizes_connector_output_before_returning_it() -> None:
    """TopicService applies normalization after collecting connector output."""
    service = TopicService(
        connector_manager=ConnectorManager(
            connectors=(
                StubConnector(
                    [
                        Topic(
                            title="AI Tools", source="youtube", category="AI", score=1.0
                        )
                    ]
                ),
                StubConnector(
                    [
                        Topic(
                            title="ai-tools!",
                            source="reddit",
                            category="technology",
                            score=3.0,
                        )
                    ]
                ),
            )
        ),
        normalization_service=NormalizationService(),
    )

    topics = service.discover_topics()

    assert topics == [
        NormalizedTopic(title="AI Tools", source="youtube", category="AI", score=2.0)
    ]
