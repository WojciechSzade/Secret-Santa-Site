from fastapi import FastAPI
from fastapi.routing import APIRoute

from app.api import health


def operation_id(route: APIRoute) -> str:
    """Name OpenAPI operations after their endpoint functions, so the generated
    frontend client reads naturally (`useHealth` instead of `useHealthApiHealthGet`)."""
    return route.name


def create_app() -> FastAPI:
    app = FastAPI(
        title="Secret Santa API",
        generate_unique_id_function=operation_id,
        # Everything under /api, so the docs are reachable through the same proxy route.
        openapi_url="/api/openapi.json",
        docs_url="/api/docs",
        redoc_url=None,
    )
    app.include_router(health.router, prefix="/api")
    return app


app = create_app()
