"""Streamlit dashboard UI for the asset investment simulator."""

from typing import Tuple

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from models import (
    BasicProjection,
    InvestmentConfig,
    MonteCarloConfig,
    MonteCarloResult,
    ScenarioConfig,
)
from simulator import AssetSimulator

APP_TITLE = "Asset Investment Simulator"


class InvestmentDashboard:  # pylint: disable=too-few-public-methods
    """Streamlit UI wrapper that orchestrates inputs, calculations, and visuals."""

    def __init__(self) -> None:
        """Configure the Streamlit page."""
        st.set_page_config(page_title=APP_TITLE, layout="wide")

    def run(self) -> None:
        """Execute the Streamlit dashboard."""
        st.title(APP_TITLE)
        investment_config, scenario_config, mc_config = self._render_sidebar()

        simulator = AssetSimulator(investment_config)
        self._render_basic_projection(simulator.project())

        scenario_df = simulator.scenario_table(scenario_config)
        self._render_scenarios(scenario_df)

        mc_result = simulator.monte_carlo(mc_config)
        self._render_monte_carlo(mc_result)

    def _render_sidebar(self) -> Tuple[InvestmentConfig, ScenarioConfig, MonteCarloConfig]:
        st.sidebar.header("Input Parameters")
        current_price = st.sidebar.number_input(
            "Current Asset Price",
            min_value=1.0,
            value=80000.0,
            step=1000.0,
        )
        investment_amount = st.sidebar.number_input(
            "Investment Amount",
            min_value=1.0,
            value=2000.0,
            step=100.0,
        )
        expected_price = st.sidebar.number_input(
            "Expected Future Price",
            min_value=1.0,
            value=120000.0,
            step=1000.0,
        )

        st.sidebar.markdown("---")
        st.sidebar.subheader("Price Scenario Analysis")
        min_future = st.sidebar.number_input(
            "Minimum Future Price",
            min_value=1.0,
            value=60000.0,
            step=1000.0,
        )
        max_future = st.sidebar.number_input(
            "Maximum Future Price",
            min_value=min_future + 1.0,
            value=200000.0,
            step=1000.0,
        )
        steps = st.sidebar.slider("Number of Scenarios", min_value=3, max_value=20, value=6)

        st.sidebar.markdown("---")
        st.sidebar.subheader("Monte Carlo Simulation")
        volatility_pct = st.sidebar.slider(
            "Volatility (%)", min_value=10, max_value=200, value=50
        )
        n_simulations = st.sidebar.slider(
            "Simulations", min_value=1000, max_value=50000, value=10000, step=1000
        )

        investment_config = InvestmentConfig(
            current_price=current_price,
            investment_amount=investment_amount,
            expected_price=expected_price,
        )
        scenario_config = ScenarioConfig(
            min_price=min_future,
            max_price=max_future,
            steps=steps,
        )
        mc_config = MonteCarloConfig(
            volatility_pct=volatility_pct,
            n_simulations=n_simulations,
        )
        return investment_config, scenario_config, mc_config

    def _render_basic_projection(self, projection: BasicProjection) -> None:
        st.header("Base Projection")
        st.write(f"**Asset Units Purchased:** {projection.asset_bought:.8f}")
        st.write(f"**Estimated Future Value:** {projection.future_value:.2f} €")
        st.write(f"**Estimated Profit:** {projection.profit:.2f} €")
        st.write(f"**Estimated ROI:** {projection.roi_percent:.2f} %")

    def _render_scenarios(self, scenario_df: pd.DataFrame) -> None:
        st.markdown("---")
        st.header("Future Price Scenarios")
        st.dataframe(
            scenario_df.style.format(
                {
                    "Future Price": "{:.0f}",
                    "Future Value (€)": "{:.2f}",
                    "Profit (€)": "{:.2f}",
                    "ROI (%)": "{:.2f}",
                }
            )
        )
        self._plot_scenario_profit(scenario_df)
        self._plot_scenario_roi(scenario_df)

    def _plot_scenario_profit(self, scenario_df: pd.DataFrame) -> None:
        fig, ax = plt.subplots()
        ax.plot(scenario_df["Future Price"], scenario_df["Profit (€)"], marker="o")
        ax.set_xlabel("Future Price")
        ax.set_ylabel("Profit (€)")
        ax.set_title("Profit by Future Price")
        ax.grid(True)
        st.pyplot(fig)

    def _plot_scenario_roi(self, scenario_df: pd.DataFrame) -> None:
        fig, ax = plt.subplots()
        ax.plot(scenario_df["Future Price"], scenario_df["ROI (%)"], marker="o")
        ax.set_xlabel("Future Price")
        ax.set_ylabel("ROI (%)")
        ax.set_title("ROI by Future Price")
        ax.grid(True)
        st.pyplot(fig)

    def _render_monte_carlo(self, mc_result: MonteCarloResult) -> None:
        st.markdown("---")
        st.header("Monte Carlo Simulation")
        st.write(f"**Average Simulated Price:** {mc_result.simulated_prices.mean():.2f} €")
        st.write(f"**Average Simulated Profit:** {mc_result.profits.mean():.2f} €")
        st.write(f"**Average Simulated ROI:** {mc_result.roi_percent.mean():.2f} %")

        fig_price, ax_price = plt.subplots()
        ax_price.hist(mc_result.simulated_prices, bins=50)
        ax_price.set_xlabel("Simulated Future Price")
        ax_price.set_ylabel("Frequency")
        ax_price.set_title("Simulated Future Price Distribution")
        st.pyplot(fig_price)

        fig_profit, ax_profit = plt.subplots()
        ax_profit.hist(mc_result.profits, bins=50)
        ax_profit.set_xlabel("Simulated Profit (€)")
        ax_profit.set_ylabel("Frequency")
        ax_profit.set_title("Simulated Profit Distribution")
        st.pyplot(fig_profit)


def main() -> None:
    """Entrypoint to launch the Streamlit dashboard."""
    app = InvestmentDashboard()
    app.run()


if __name__ == "__main__":
    main()
