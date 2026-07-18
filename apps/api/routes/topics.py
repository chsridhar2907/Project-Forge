from fastapi import APIRouter

router = APIRouter(
    prefix="/topics",
    tags=["Topics"]
)


@router.get("/")
def get_topics():
    return {
        "status": "success",
        "topics": [
            "Top AI Tools",
            "Python Automation",
            "ChatGPT Tips"
        ]
    }