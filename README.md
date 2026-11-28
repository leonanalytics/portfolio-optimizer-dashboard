# Portfolio Optimizer & Investment Analytics

An interactive Python dashboard for portfolio optimization, financial risk analysis, walk-forward backtesting, and statistical validation.

## Project Overview

This project explores portfolio construction and evaluation through Modern Portfolio Theory, quantitative risk metrics, historical backtesting, and statistical robustness analysis.

The interactive dashboard is built with Streamlit and Plotly. It presents portfolio analytics, model outputs, historical performance, and validation results in a unified interface.

## Asset Universe

The portfolio contains six US-listed equities:

| Company | Ticker |
|---|---|
| Microsoft | MSFT |
| JPMorgan Chase | JPM |
| Exxon Mobil | XOM |
| Johnson & Johnson | JNJ |
| Coca-Cola | KO |
| Caterpillar | CAT |

The underlying analysis uses approximately three years of historical daily market data obtained through Yahoo Finance.

## Key Features

### Portfolio Optimization
- Equal-weight portfolio benchmark.
- Minimum variance portfolio.
- Maximum Sharpe ratio portfolio.
- Mean-variance optimization using SciPy.
- Efficient frontier with 50 target-return portfolios.
- Portfolio allocation analysis.

### Risk Analytics
- Annualized volatility and Sharpe ratio.
- Maximum drawdown.
- Historical Value at Risk (VaR).
- Conditional Value at Risk (CVaR).
- Portfolio risk contribution.
- Financial stress scenarios.

### Walk-Forward Backtesting
- Rolling and expanding strategies.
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

## Interactive Dashboard

The Streamlit application contains six sections:

1. Executive Summary
2. Portfolio Optimization
3. Performance and Risk
4. Backtesting
5. Statistical Validation
6. Project Data Explorer

### Dashboard Screenshots

The following screenshots showcase the interactive dashboard and its main analytical modules.

#### 1. Executive Summary

![Executive Summary](screenshots/01_resumen_ejecutivo.png)

#### 2. Portfolio Optimization

![Portfolio Optimization](screenshots/02_optimizacion01.png)

![Optimization Analysis](screenshots/02_optimizacion02.png)

#### 3. Performance and Risk

![Performance and Risk](screenshots/03_rendimiento_riesgo.png)

![Risk Analysis](screenshots/03_rendimiento_riesgo01.png)

#### 4. Backtesting

![Walk-Forward Backtesting](screenshots/04_backtesting.png)

#### 5. Statistical Validation

![Statistical Validation](screenshots/05_validacion_estadistica.png)

![Bootstrap Analysis](screenshots/05_validacion_estadistica01.png)

#### 6. Project Data Explorer

![Project Data Explorer](screenshots/06_datos_proyecto.png)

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
| **Total** | **100.00%** |

These figures are historical model estimates, not forecasts or investment recommendations.

## Walk-Forward Backtesting

The latest evaluation covers 375 daily observations, from June 3, 2025, to November 27, 2026.

| Metric | Rolling | Expanding | Equal Weight |
|---|---:|---:|---:|
| CAGR | 30.56% | 27.97% | 32.42% |
| Total return | 48.72% | 44.35% | 51.86% |
| Annualized volatility | 12.97% | 13.88% | 10.85% |
| Sharpe ratio | 1.8134 | 1.5587 | 2.2755 |

During this evaluation period, the equal-weight benchmark outperformed both optimized strategies in CAGR and Sharpe ratio.

This result is reported transparently rather than assuming that portfolio optimization necessarily produces superior performance.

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

portfolio-optimizer-dashboard/
├── .devcontainer/
│   └── devcontainer.json
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   ├── backtest_expanding.csv
│   ├── backtest_rolling.csv
│   ├── comparacion_walk_forward.csv
│   ├── composicion_portafolio.csv
│   ├── contribucion_riesgo.csv
│   ├── frontera_eficiente.csv
│   ├── intervalos_bootstrap.csv
│   ├── precios_historicos.csv
│   ├── rendimientos_historicos.csv
│   ├── resultados_bootstrap.csv
│   ├── resultados_optimizacion.csv
│   └── sensibilidad_bootstrap.csv
└── screenshots/
    ├── 01_resumen_ejecutivo.png
    ├── 02_optimizacion01.png
    ├── 02_optimizacion02.png
    ├── 03_rendimiento_riesgo.png
    ├── 03_rendimiento_riesgo01.png
    ├── 04_backtesting.png
    ├── 05_validacion_estadistica.png
    ├── 05_validacion_estadistica01.png
    └── 06_datos_proyecto.png

```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/leonanalytics/portfolio-optimizer-dashboard.git
cd portfolio-optimizer-dashboard
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the dashboard

```bash
streamlit run app.py
```

The application will be available locally in your browser.

## Data and Reproducibility

This repository includes the CSV datasets consumed by the Streamlit dashboard.

The dashboard reads these local files and does not require a new Yahoo Finance download when launched.

The notebook and analytical workflow used to generate the underlying research outputs are maintained separately from this dashboard repository.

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

GitHub: [@leonanalytics](https://github.com/leonanalytics)
