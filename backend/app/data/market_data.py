"""Price data and parameter estimation."""

import numpy as np
import pandas as pd


def fetch_prices(tickers: list[str], years: float) -> pd.DataFrame:
    """Daily adjusted close prices, one column per ticker."""
    raise NotImplementedError


def log_returns(prices: pd.DataFrame) -> pd.DataFrame:
    """Daily log returns, ln(P_t / P_{t-1})."""
    raise NotImplementedError


def estimate_parameters(returns: pd.DataFrame) -> dict[str, np.ndarray]:
    """Annualised drift and volatility per ticker, and the correlation matrix."""
    raise NotImplementedError
