# Asset Investment Simulator

This project provides an interactive Streamlit dashboard for estimating returns on volatile assets (e.g., Bitcoin).
It features:

A base price projection

Scenario analysis for different market conditions

A Monte Carlo simulation to explore potential future outcomes

The application retrieves investment-related insights using an LLM API, with credentials and settings defined in the .env file.

## Requirements

Install dependencies in your environment:

```bash
pip install streamlit numpy pandas matplotlib
```

## Run the app
The App run in port :8501
```bash
streamlit run streamlit_app.py
```

## Features

- Base projection for expected future price (units purchased, future value, profit, ROI).
- Customizable price scenarios with data table and line charts.
- Monte Carlo simulation with adjustable volatility and number of runs.

## Project structure

- `streamlit_app.py`: Streamlit UI that wires inputs to the simulator and renders tables/charts.
- `simulator.py`: Core investment math (projections, scenarios, Monte Carlo) kept independent of the UI.
- `models.py`: Dataclasses for configurations and result payloads shared across the app.
