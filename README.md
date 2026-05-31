# Indian Equity Sector Rotation Dashboard 📈

## Overview
This project is an interactive equity research dashboard designed to analyze and visualize the relative performance, momentum, and risk metrics of key Indian market sector indices (NIFTY 50, Bank, IT, Pharma, FMCG, Auto). 

Built using Python and Streamlit, this tool is modeled after the analytical frameworks used in Asset Management Companies (AMCs) and Portfolio Management Services (PMS) to drive sector allocation decisions.

## Why This Matters (Analytical Edge)
Unlike standard stock trackers that only look at absolute returns, this dashboard focuses on the metrics that actually drive institutional portfolio construction:

1. **Relative Strength Analysis**: Tracks sector performance relative to the NIFTY 50 benchmark to identify true outperformance.
2. **Market Cycle Contextualization**: Includes predefined historical periods (e.g., the March 2020 COVID crash, the 2022-2024 RBI rate hiking cycle) to analyze how different sectors behave across varying macroeconomic regimes.
3. **Risk & Drawdown Profiling**: Calculates Maximum Drawdown from peak to assess downside risk.
4. **Correlation Matrices**: Evaluates daily return correlations to find natural portfolio hedges.

> **Key Insight:** During the 2022-2023 RBI rate-hiking cycle, NIFTY IT and NIFTY Bank historically demonstrated lower/negative correlation, suggesting a natural hedge for portfolios that are overweight on financials during tight liquidity environments.

## Tech Stack
*   **Language:** Python 3
*   **Web Framework:** Streamlit
*   **Data Acquisition:** `yfinance`
*   **Data Processing:** Pandas, NumPy
*   **Visualization:** Plotly Express & Plotly Graph Objects

## Local Setup & Usage
To run this dashboard locally:

1. Clone the repository:
   ```bash
   git clone https://github.com/kunalsingh010503-create/indian-equity-sector-dashboard.git
   cd indian-equity-sector-dashboard
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:
   ```bash
   streamlit run app.py
   ```

## Features
*   **Dynamic Timeframe Selection:** Toggle between trailing periods (1M to 3Y) or specific macroeconomic events.
*   **Absolute vs. Relative Toggle:** Switch views instantly to see true alpha generation vs standard price action.
*   **Rolling Momentum:** 30-day trailing momentum indicators for trend-following analysis.
*   **Data Export:** One-click export of raw prices, summary metrics, and correlation matrices to Excel for further manipulation.
