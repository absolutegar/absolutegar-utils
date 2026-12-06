from decimal import Decimal
from typing import Dict, List, Optional, Tuple


class TradeProcessor:
    """Processor for aggregating and normalizing cryptocurrency trade executions."""

    def __init__(self, fee_rate: Decimal = Decimal("0.001")) -> None:
        self.fee_rate = fee_rate

    def calculate_effective_price(
        self, price: Decimal, quantity: Decimal, is_buy: bool
    ) -> Decimal:
        """Calculate total trade cost or yield inclusive of fee."""
        gross_value = price * quantity
        fee = gross_value * self.fee_rate
        return gross_value + fee if is_buy else gross_value - fee

    def aggregate_volume_by_side(
        self, trades: List[Dict[str, Decimal]]
    ) -> Tuple[Decimal, Decimal]:
        """Aggregate buy and sell volumes from trade history."""
        buy_volume = Decimal("0")
        sell_volume = Decimal("0")

        for trade in trades:
            price = trade["price"]
            amount = trade["amount"]
            if trade.get("is_buy", True):
                buy_volume += self.calculate_effective_price(price, amount, True)
            else:
                sell_volume += self.calculate_effective_price(price, amount, False)

        return buy_volume, sell_volume

    def compute_vwap(self, trades: List[Dict[str, Decimal]]) -> Optional[Decimal]:
        """Compute Volume-Weighted Average Price for trade list."""
        if not trades:
            return None

        total_volume = Decimal("0")
        total_traded = Decimal("0")

        for trade in trades:
            price = trade["price"]
            amount = trade["amount"]
            total_volume += amount
            total_traded += price * amount

        if total_volume == Decimal("0"):
            return None

        return total_traded / total_volume