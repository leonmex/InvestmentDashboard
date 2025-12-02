"""Core investment simulation logic isolated from the UI layer."""

from typing import Optional

import numpy as np
import pandas as pd

from models import (
    BasicProjection,
    InvestmentConfig,
    MonteCarloConfig,
    MonteCarloResult,
    ScenarioConfig,
)

class AssetSimulator:
    """Encapsulates the investment math so it stays testable and reusable."""

    def __init__(self, investment: InvestmentConfig) -> None:
        """Store investment configuration for subsequent calculations."""
        self.investment = investment

    def project(self, expected_price: Optional[float] = None) -> BasicProjection:
        """Return a single projection given an expected future price."""
        target_price = (
            expected_price if expected_price is not None else self.investment.expected_price
        )
        amount = self.investment.investment_amount
        asset_bought = amount / self.investment.current_price
        future_value = asset_bought * target_price
        profit = future_value - amount
        roi_percent = (profit / amount) * 100 if amount else 0
        return BasicProjection(asset_bought, future_value, profit, roi_percent)

    def scenario_table(self, scenario_config: ScenarioConfig) -> pd.DataFrame:
        """Compute a table of projections across a range of future prices."""
        scenario_prices = np.linspace(
            scenario_config.min_price,
            scenario_config.max_price,
            scenario_config.steps,
        )
        rows = []
        for price in scenario_prices:
            projection = self.project(expected_price=price)
            rows.append(
                {
                    "Future Price": price,
                    "Future Value (€)": projection.future_value,
                    "Profit (€)": projection.profit,
                    "ROI (%)": projection.roi_percent,
                }
            )
        return pd.DataFrame(rows)

    def monte_carlo(self, mc_config: MonteCarloConfig) -> MonteCarloResult:
        """Run a Monte Carlo simulation of possible future prices."""
        np.random.seed(mc_config.random_seed)
        volatility = mc_config.volatility_pct / 100.0
        std_dev = self.investment.expected_price * volatility

        simulated_prices = np.random.normal(
            loc=self.investment.expected_price,
            scale=std_dev,
            size=mc_config.n_simulations,
        )
        simulated_prices = np.maximum(simulated_prices, 0)

        asset_bought = self.investment.investment_amount / self.investment.current_price
        future_values = asset_bought * simulated_prices
        profits = future_values - self.investment.investment_amount
        roi_percent = (profits / self.investment.investment_amount) * 100

        return MonteCarloResult(simulated_prices, future_values, profits, roi_percent)
