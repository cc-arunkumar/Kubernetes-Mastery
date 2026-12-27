from fastapi import FastAPI

from app import config
from app.database import get_database_connection


# Create the FastAPI application.
#
# The application name is read from the central configuration module.
# This keeps configuration separate from application code.
app = FastAPI(
    title=config.APP_NAME,
    description="Backend API for the Kubernetes Mastery application.",
    version="0.1.0",
)


# Basic application health endpoint.
#
# This confirms that the FastAPI application is running.
@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "application": "Kubernetes Mastery",
        "service": "backend",
        "status": "running",
    }


# Backend health endpoint.
#
# This checks only the FastAPI application.
# It does not check PostgreSQL.
@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
    }


# Database health endpoint.
#
# This verifies that the backend can connect to PostgreSQL
# and successfully execute a database query.
@app.get("/health/database")
def database_health_check() -> dict[str, str]:
    with get_database_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

    return {
        "status": "healthy",
        "database": "connected",
    }
