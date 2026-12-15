"""Historical bootstrap: simulated days are resampled from real past days."""

import numpy as np


def simulate_bootstrap(
    s0: np.ndarray,
    historical_log_returns: np.ndarray,
    n_steps: int,
    n_paths: int,
    seed: int | None = None,
) -> np.ndarray:
    """historical_log_returns has shape (n_days, n_assets).

    Returns shape (n_steps + 1, n_paths, n_assets).
    """
    raise NotImplementedError
