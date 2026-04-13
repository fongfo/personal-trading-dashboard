"""
P&L calculation engine — pure functions, no I/O.
"""
from dataclasses import dataclass

from data.portfolio import Holding


@dataclass(frozen=True)
class PositionPnL:
    ticker: str
    shares: float
    cost_per_share: float
    current_price: float

    @property
    def cost_basis(self) -> float:
        return self.shares * self.cost_per_share

    @property
    def market_value(self) -> float:
        return self.shares * self.current_price

    @property
    def unrealized_pnl(self) -> float:
        return self.market_value - self.cost_basis

    @property
    def pnl_pct(self) -> float:
        if self.cost_basis == 0:
            return 0.0
        return (self.unrealized_pnl / self.cost_basis) * 100


@dataclass(frozen=True)
class PortfolioSummary:
    total_cost: float
    total_value: float

    @property
    def total_pnl(self) -> float:
        return self.total_value - self.total_cost

    @property
    def total_pnl_pct(self) -> float:
        if self.total_cost == 0:
            return 0.0
        return (self.total_pnl / self.total_cost) * 100


def compute_positions(
    holdings: list[Holding],
    prices: dict[str, float],
) -> list[PositionPnL]:
    return [
        PositionPnL(
            ticker=h.ticker,
            shares=h.shares,
            cost_per_share=h.cost,
            current_price=prices.get(h.ticker, 0.0),
        )
        for h in holdings
    ]


def compute_portfolio_summary(positions: list[PositionPnL]) -> PortfolioSummary:
    return PortfolioSummary(
        total_cost=sum(p.cost_basis for p in positions),
        total_value=sum(p.market_value for p in positions),
    )
