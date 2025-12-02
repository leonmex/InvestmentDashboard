from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class InvestmentConfig:
    """Inputs that define the basic investment setup."""
    current_price: float
    investment_amount: float
    expected_price: float


@dataclass(frozen=True)
class ScenarioConfig:
    """Configuration for running deterministic price scenarios."""
    min_price: float
    max_price: float
    steps: int


@dataclass(frozen=True)
class MonteCarloConfig:
    """Configuration for the Monte Carlo simulation."""
    volatility_pct: int
    n_simulations: int
    random_seed: int = 42


@dataclass(frozen=True)
class BasicProjection:
    """Simple projection result for a single expected price."""
    asset_bought: float
    future_value: float
    profit: float
    roi_percent: float


@dataclass(frozen=True)
class MonteCarloResult:
    """Result of a Monte Carlo simulation run."""
    simulated_prices: np.ndarray
    future_values: np.ndarray
    profits: np.ndarray
    roi_percent: np.ndarray
