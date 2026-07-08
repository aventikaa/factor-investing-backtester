# Factor Investing in Indian Equities

An empirical evaluation of Momentum, Reversal, and Multi-Factor investment strategies within the NIFTY 50 universe from 2015–2025.

---

## Overview

Factor investing seeks to systematically exploit persistent market anomalies through rules-based portfolio construction.

This project investigates:

1. Whether momentum generates excess returns in Indian large-cap equities.
2. Whether reversal generates excess returns.
3. Whether combining momentum and reversal improves risk-adjusted performance.
4. Whether the observed factor premiums are statistically significant.

The project was developed as an independent quantitative finance research study using Python.

---

## Research Questions

- Do momentum and reversal strategies generate statistically significant excess returns in Indian equities?
- Does combining momentum and reversal improve portfolio performance?
- Do the factors provide diversification benefits through low correlation?

---

## Dataset

| Attribute | Value |
|------------|---------|
| Universe | NIFTY 50 |
| Data Source | Yahoo Finance |
| Period | 2015–2025 |
| Frequency | Daily Prices |
| Rebalancing | Monthly |

---

## Methodology

### Momentum

Standard 12–1 Momentum Signal:

M_t = log(P_(t-21)) - log(P_(t-252))

Stocks are ranked according to their historical performance while excluding the most recent month to mitigate short-term reversal effects.

---

### Reversal

A proxy reversal factor was constructed to evaluate mean-reversion behaviour in Indian equities.

---

### Portfolio Construction

At each monthly rebalance:

- Long Top 10 Stocks
- Short Bottom 10 Stocks
- Equal Weighting
- Market-Neutral Portfolio

Portfolio Return:

Long Return − Short Return

---

### Multi-Factor Strategy

Momentum and reversal ranks are combined using equal weighting:

Combined Rank = 0.5 × Momentum Rank + 0.5 × Reversal Rank

---

## Performance Metrics

The following metrics were evaluated:

- CAGR
- Sharpe Ratio
- Maximum Drawdown
- Calmar Ratio
- Value-at-Risk (VaR)
- Conditional VaR (CVaR)
- Win Rate
- Payoff Ratio

Statistical Tests:

- One-Sample t-Test
- Sharpe Ratio Significance Test

---

## Repository Structure
factor-investing/
│
├── notebooks/
│   └── factor_investing_backtester.ipynb
│
├── src/
│   ├── signals.py
│   ├── portfolio.py
│   └── metrics.py
│
├── report/
│   └── factor_investing_report.pdf + project summary.pdf
│
└── README.md


---

## Key Findings

- Momentum performance was highly regime-dependent.
- Reversal suffered from limited historical coverage.
- None of the tested strategies produced statistically significant returns at the 95% confidence level.
- The combined factor portfolio did not materially improve risk-adjusted performance.

---

## Most Important Insight

During validation, an indexing error was identified that unintentionally excluded approximately 40 months of historical data.

Correcting the error changed the estimated momentum Sharpe Ratio from:

0.57 → -0.13

This finding highlights the importance of data validation, reproducibility, and robustness testing in quantitative finance research.

---

## Limitations

- Historical valuation data unavailable.
- Reversal factor has limited sample size.
- Survivorship bias from current NIFTY 50 constituents.
- Transaction costs not included.
- Limited statistical power.

---

## Future Work

- FinBERT sentiment integration
- Portfolio optimization
- Risk-parity allocation
- Expansion to NIFTY 100 / NIFTY 500
- Institutional-grade datasets

---

## Author

Aventika Balaji

B.Tech Computational Data Science

National Institute of Technology Karnataka (NITK) Surathkal

---

## Full Report

See:

report/factor_investing_report.pdf
