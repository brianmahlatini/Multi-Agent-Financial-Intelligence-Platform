from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import analyses, health, reports
from app.core.config import settings
from app.db.session import init_db


def create_app() -> FastAPI:
    app = FastAPI(
        title="Multi-Agent Financial Intelligence Platform",
        version="0.1.0",
        description="Agentic financial research, analytics, risk review, and approval workflows.",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.frontend_origin, "http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.on_event("startup")
    def on_startup() -> None:
        init_db()

    app.include_router(health.router, prefix="/api", tags=["health"])
    app.include_router(analyses.router, prefix="/api", tags=["analyses"])
    app.include_router(reports.router, prefix="/api", tags=["reports"])
    return app


app = create_app()
