"""Request and response models for the API."""

from pydantic import BaseModel


class SimulationRequest(BaseModel):
    """Body of POST /api/simulate."""


class SimulationResult(BaseModel):
    """Response of POST /api/simulate."""
