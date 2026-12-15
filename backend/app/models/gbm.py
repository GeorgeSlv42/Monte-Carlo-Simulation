"""Geometric Brownian motion for a single asset.

    S_{t+dt} = S_t * exp((mu - sigma^2 / 2) * dt + sigma * sqrt(dt) * Z),   Z ~ N(0, 1)
"""

import numpy as np


def simulate_gbm(
    s0: float,
    mu: float,
    sigma: float,
    n_steps: int,
    n_paths: int,
    dt: float = 1 / 252,
    seed: int | None = None,
) -> np.ndarray:
    """Simulate price paths. Returns shape (n_steps + 1, n_paths); row 0 is s0."""
    raise NotImplementedError
