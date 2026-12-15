"""Risk metrics computed from simulated portfolio values of shape (n_steps + 1, n_paths)."""

import numpy as np


def portfolio_values(paths: np.ndarray, weights: np.ndarray, initial_value: float) -> np.ndarray:
    """Buy-and-hold portfolio value from asset paths (n_steps + 1, n_paths, n_assets)."""
    raise NotImplementedError


def percentile_bands(values: np.ndarray, percentiles=(5, 25, 50, 75, 95)) -> dict[int, np.ndarray]:
    """For each percentile, one value per time step."""
    raise NotImplementedError


def value_at_risk(values: np.ndarray, confidence: float = 0.95) -> float:
    """Loss at the horizon exceeded in only (1 - confidence) of paths, as a positive number."""
    raise NotImplementedError


def conditional_var(values: np.ndarray, confidence: float = 0.95) -> float:
    """Average loss in the paths worse than VaR (expected shortfall)."""
    raise NotImplementedError


def probability_of_loss(values: np.ndarray) -> float:
    """Share of paths that end below their starting value."""
    raise NotImplementedError
