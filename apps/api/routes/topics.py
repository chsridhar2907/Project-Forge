"""Topic discovery API routes."""

from typing import Annotated

from fastapi import APIRouter, Depends

from services.topic_discovery.models import TopicDiscoveryResponse
from services.topic_discovery.service import TopicService, create_default_topic_service

router = APIRouter(
    prefix="/topics",
    tags=["Topics"],
)


def get_topic_service() -> TopicService:
    """Provide the configured topic discovery service to API handlers."""
    return create_default_topic_service()


@router.get("/", response_model=TopicDiscoveryResponse)
def get_topics(
    topic_service: Annotated[TopicService, Depends(get_topic_service)],
) -> TopicDiscoveryResponse:
    """Return topic candidates gathered from the configured providers."""
    topics = topic_service.discover_topics()
    return TopicDiscoveryResponse(count=len(topics), topics=topics)
