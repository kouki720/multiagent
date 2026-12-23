from fastapi import FastAPI

from apps.api.routes import health
from config.logging import setup_logging

setup_logging()

app = FastAPI(title="CDC Project 2 — Multi-Agent Coding System")
app.include_router(health.router, tags=["health"])
