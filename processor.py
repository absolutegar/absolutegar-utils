from typing import Dict, List, Optional
from decimal import Decimal

class CryptoProcessor:
    """Handles cryptographic data normalization and validation."""

    def __init__(self, fee_rate: Decimal) -> None:
        self.fee_rate: Decimal = fee_rate

    def calculate_net_amount(self, gross: Decimal) -> Decimal:
        """Computes net amount after applying fee rate."""
        return gross * (Decimal('1') - self.fee_rate)

    def validate_payload(self, data: Dict[str, str]) -> bool:
        """Ensures payload contains required keys."""
        required: List[str] = ['tx_hash', 'asset', 'amount']
        return all(key in data for key in required)

    def process_batch(self, transactions: List[Dict[str, str]]) -> List[Optional[Decimal]]:
        """Processes a list of transactions for net values."""
        results: List[Optional[Decimal]] = []
        for tx in transactions:
            if self.validate_payload(tx):
                amount = Decimal(tx['amount'])
                results.append(self.calculate_net_amount(amount))
            else:
                results.append(None)
        return results