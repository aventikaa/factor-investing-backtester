import numpy as np
import pandas as pd
from scipy import stats
def cagr(returns):

    cumulative = (1 + returns).prod()

    years = len(returns) / 12

    return cumulative ** (1 / years) - 1
def annualized_volatility(returns):

    return returns.std() * np.sqrt(12)
def sharpe_ratio(returns,
                 risk_free_rate=0.06):

    ann_return = cagr(returns)

    ann_vol = annualized_volatility(
        returns
    )

    return (
        ann_return - risk_free_rate
    ) / ann_vol
def max_drawdown(returns):

    wealth = (1 + returns).cumprod()

    peak = wealth.cummax()

    drawdown = wealth / peak - 1

    return drawdown.min()
def calmar_ratio(returns):

    return (
        cagr(returns)
        /
        abs(max_drawdown(returns))
    )
def var_95(returns):

    return returns.quantile(0.05)
def cvar_95(returns):

    var = var_95(returns)

    return returns[
        returns <= var
    ].mean()
def win_rate(returns):

    return (returns > 0).mean()
def payoff_ratio(returns):

    avg_win = returns[
        returns > 0
    ].mean()

    avg_loss = abs(
        returns[
            returns < 0
        ].mean()
    )

    return avg_win / avg_loss
def one_sample_ttest(returns):

    t_stat, p_value = stats.ttest_1samp(
        returns,
        popmean=0
    )

    return t_stat, p_value
def sharpe_tstat(sharpe,
                 years):

    return (
        sharpe * np.sqrt(years)
    ) / np.sqrt(
        1 + sharpe**2 / 2
    )
def summary_metrics(returns):

    return {
        "CAGR": cagr(returns),
        "Volatility": annualized_volatility(returns),
        "Sharpe": sharpe_ratio(returns),
        "Max Drawdown": max_drawdown(returns),
        "Calmar": calmar_ratio(returns),
        "VaR95": var_95(returns),
        "CVaR95": cvar_95(returns),
        "Win Rate": win_rate(returns),
        "Payoff Ratio": payoff_ratio(returns)
    }