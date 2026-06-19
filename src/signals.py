import numpy as np
import pandas as pd


def momentum_signal(prices: pd.DataFrame,
                    skip: int = 21,
                    lookback: int = 252) -> pd.DataFrame:
    """
    Standard 12-1 Momentum

    M_t = log(P_{t-21}) - log(P_{t-252})
    """

    return np.log(prices.shift(skip)) - np.log(prices.shift(lookback))


def reversal_signal(prices: pd.DataFrame,
                    short_window: int = 252,
                    long_window: int = 1260) -> pd.DataFrame:
    """
    5Y - 1Y reversal proxy

    R_t = log(P_{t-252}) - log(P_{t-1260})
    """

    return np.log(prices.shift(short_window)) - \
           np.log(prices.shift(long_window))


def cross_sectional_rank(signal: pd.DataFrame) -> pd.DataFrame:
    """
    Rank stocks at each date.
    Higher signal = higher rank.
    """

    return signal.rank(axis=1, method="average")


def combined_factor(momentum: pd.DataFrame,
                    reversal: pd.DataFrame,
                    w_mom: float = 0.5,
                    w_rev: float = 0.5) -> pd.DataFrame:
    """
    Equal weighted rank combination.
    """

    mom_rank = cross_sectional_rank(momentum)
    rev_rank = cross_sectional_rank(reversal)

    return w_mom * mom_rank + w_rev * rev_rank