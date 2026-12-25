from fastapi import FastAPI

from app.api.routes import health

app = FastAPI(
    title="Rogpa API",
    description="Backend API for the Rogpa AI front-desk assistant.",
    version="0.1.0",
)

app.include_router(health.router)
