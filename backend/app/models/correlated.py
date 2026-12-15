"""Correlated geometric Brownian motion for several assets (Cholesky)."""

import numpy as np


def simulate_correlated_gbm(
    s0: np.ndarray,
    mu: np.ndarray,
    sigma: np.ndarray,
    corr: np.ndarray,
    n_steps: int,
    n_paths: int,
    dt: float = 1 / 252,
    seed: int | None = None,
) -> np.ndarray:
    """Simulate paths for all assets together. Returns shape (n_steps + 1, n_paths, n_assets)."""
    raise NotImplementedError
