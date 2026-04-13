"""
Portfolio data loader — reads holdings.json and returns typed structures.
"""
import json
from dataclasses import dataclass
from pathlib import Path

from config import HOLDINGS_FILE


@dataclass(frozen=True)
class Holding:
    ticker: str
    shares: float
    cost: float  # average cost per share (in currency)

    @property
    def cost_basis(self) -> float:
        return self.shares * self.cost


def load_holdings(path: Path = HOLDINGS_FILE) -> list[Holding]:
    """Load holdings from JSON file. Raises on missing/malformed file."""
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    return [
        Holding(
            ticker=item["ticker"].upper(),
            shares=float(item["shares"]),
            cost=float(item["cost"]),
        )
        for item in raw["portfolio"]
    ]
