# Portfolio Optimizer & Investment Analytics

A Python-based portfolio optimization and investment analytics project integrating Modern Portfolio Theory, risk measurement, walk-forward backtesting, and statistical robustness analysis.

## Project Overview

This project develops an analytical framework to evaluate, optimize, and monitor a six-asset equity portfolio.

The application combines portfolio construction, financial risk analysis, historical performance evaluation, and statistical validation through an interactive Streamlit dashboard.

## Asset Universe

- Microsoft (MSFT)
- JPMorgan Chase (JPM)
- Exxon Mobil (XOM)
- Johnson & Johnson (JNJ)
- Coca-Cola (KO)
- Caterpillar (CAT)

Historical market data is obtained using Yahoo Finance. The optimization dataset covers approximately three years of daily observations.

## Key Features

### Portfolio Optimization
- Equal-weight portfolio benchmark.
- Minimum variance portfolio.
- Maximum Sharpe ratio portfolio.
- Mean-variance optimization using SciPy.
- Efficient frontier with 50 target-return portfolios.
- Portfolio composition and asset allocation analysis.

### Risk Analytics
- Annualized volatility and Sharpe ratio.
- Maximum drawdown.
- Historical Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Portfolio risk contribution.
- Portfolio stress scenarios.

### Backtesting
- Rolling and expanding walk-forward strategies.
- Equal-weight benchmark comparison.
- Transaction cost modeling.
- Transaction cost sensitivity analysis.
- Portfolio turnover and allocation stability.

### Statistical Validation
- Paired Moving Block Bootstrap.
- 2,000 bootstrap simulations.
- Confidence intervals for performance metrics.
- Bootstrap block-length sensitivity analysis.
- Parameter and risk-free rate sensitivity analysis.

### Interactive Dashboard
The Streamlit application includes six sections:
1. Executive Summary
2. Portfolio Optimization
3. Performance and Risk
4. Backtesting
5. Statistical Validation
6. Project Data Explorer

## Optimization Results

The maximum Sharpe ratio portfolio produced the following in-sample estimates:

| Metric | Result |
|---|---:|
| Annualized expected return | 24.62% |
| Annualized volatility | 11.55% |
| Sharpe ratio | 1.7850 |

### Portfolio Allocation

| Asset | Weight |
|---|---:|
| JNJ | 33.93% |
| JPM | 22.38% |
| XOM | 14.74% |
| MSFT | 13.79% |
| CAT | 8.34% |
| KO | 6.82% |

These are historical model outputs, not investment recommendations or forecasts.

## Walk-Forward Backtesting

The latest walk-forward evaluation contains 375 daily observations, from June 3, 2025, to November 27, 2026.

| Metric | Rolling | Expanding | Equal Weight |
|---|---:|---:|---:|
| CAGR | 30.56% | 27.97% | 32.42% |
| Total return | 48.72% | 44.35% | 51.86% |
| Annualized volatility | 12.97% | 13.88% | 10.85% |
| Sharpe ratio | 1.8134 | 1.5587 | 2.2755 |

In this evaluation period, the equal-weight benchmark outperformed both optimized strategies in CAGR and Sharpe ratio.

This result is reported transparently rather than presenting optimization as inherently superior.

## Technology Stack

- Python
- Pandas
- NumPy
- SciPy
- yfinance
- Streamlit
- Plotly
- Google Colab

## Repository Structure

```text
Portfolio_Optimizer_Dashboard/
├── app.py
├── requirements.txt
├── README.md
└── data/
    ├── backtest_expanding.csv
    ├── backtest_rolling.csv
    ├── comparacion_walk_forward.csv
    ├── composicion_portafolio.csv
    ├── contribucion_riesgo.csv
    ├── frontera_eficiente.csv
    ├── intervalos_bootstrap.csv
    ├── precios_historicos.csv
    ├── rendimientos_historicos.csv
    ├── resultados_bootstrap.csv
    ├── resultados_optimizacion.csv
    └── sensibilidad_bootstrap.csv
```

## Installation and Execution

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Portfolio_Optimizer_Dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

## Methodological Considerations and Limitations

- Historical performance does not guarantee future results.
- The asset universe contains only six US-listed equities.
- Optimization results depend on estimated historical returns and covariance.
- The walk-forward evaluation covers a limited historical period.
- Transaction costs are modeled proportionally and do not fully capture market impact, taxes, or all execution costs.
- Bootstrap confidence intervals depend on the sampling design and historical observations.
- The dashboard is an analytical tool, not an automated trading system or personalized investment advice.

## Author

Developed as a personal project applying Python to portfolio management, financial analysis, quantitative methods, and investment risk assessment.
