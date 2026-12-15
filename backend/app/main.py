"""FastAPI entry point.

Run from the backend folder, with the virtual environment active:
    uvicorn app.main:app --reload
Then open http://127.0.0.1:8000/docs for the interactive API page.
"""

from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(title="Monte Carlo Simulation", version="0.1.0")


@app.get("/api/health")
def health() -> dict[str, str]:
    """Liveness check."""
    return {"status": "ok"}


app.include_router(router, prefix="/api")
