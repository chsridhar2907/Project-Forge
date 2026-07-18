from fastapi import FastAPI
from apps.api.routes.topics import router as topics_router

app = FastAPI(
    title="Project Forge API",
    version="0.1.0",
    description="AI-powered autonomous content creation platform",
)

app.include_router(topics_router)


@app.get("/")
def root():
    return {
        "project": "Project Forge",
        "version": "0.1.0",
        "status": "running",
    }