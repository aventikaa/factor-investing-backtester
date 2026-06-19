import pandas as pd
import numpy as np


def select_long_short(scores,
                      n_long=10,
                      n_short=10):

    scores = scores.dropna()

    if len(scores) < (n_long + n_short):
        return [], []

    longs = scores.nlargest(n_long).index.tolist()
    shorts = scores.nsmallest(n_short).index.tolist()

    return longs, shorts


def generate_monthly_rebalance_dates(prices):

    return (
        prices
        .resample("M")
        .last()
        .index
    )


def backtest_long_short(signal,
                        prices,
                        n_long=10,
                        n_short=10):

    rebalance_dates = generate_monthly_rebalance_dates(prices)

    results = []

    for i in range(len(rebalance_dates)-1):

        reb_date = rebalance_dates[i]
        next_reb = rebalance_dates[i+1]

        signal_date = signal.index.asof(reb_date)

        if pd.isna(signal_date):
            continue

        scores = signal.loc[signal_date]

        longs, shorts = select_long_short(
            scores,
            n_long,
            n_short
        )

        if len(longs) == 0:
            continue

        start_prices = prices.loc[
            prices.index.asof(reb_date)
        ]

        end_prices = prices.loc[
            prices.index.asof(next_reb)
        ]

        monthly_returns = (
            end_prices / start_prices
        ) - 1

        long_return = monthly_returns[longs].mean()

        short_return = monthly_returns[shorts].mean()

        strategy_return = (
            long_return - short_return
        )

        results.append({
            "date": next_reb,
            "long_return": long_return,
            "short_return": short_return,
            "strategy_return": strategy_return
        })

    return (
        pd.DataFrame(results)
        .set_index("date")
    )