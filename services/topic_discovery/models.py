"""Models used by the topic discovery domain."""

from collections.abc import Sequence

from pydantic import BaseModel, Field


class Topic(BaseModel):
    """A candidate content topic supplied by a discovery provider."""

    title: str = Field(min_length=1)
    source: str = Field(min_length=1)
    category: str = Field(min_length=1)
    score: float


class TopicDiscoveryResponse(BaseModel):
    """API response containing discovered content topics."""

    status: str = "success"
    count: int = Field(ge=0)
    topics: Sequence[Topic]
