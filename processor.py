import re
from typing import Any, Dict, List


class TransactionValidationError(Exception):
    pass


class TransactionProcessor:
    def __init__(self) -> None:
        self._eth_address_regex = re.compile(r"^0x[a-fA-F0-9]{40}$")
        self._supported_currencies = {"BTC", "ETH", "USDT", "SOL"}

    def validate_payload(self, payload: Dict[str, Any]) -> None:
        if not isinstance(payload, dict):
            raise TransactionValidationError("Payload must be a dictionary")

        required_fields = {"tx_hash", "address", "amount", "currency"}
        missing_fields = required_fields - payload.keys()
        if missing_fields:
            raise TransactionValidationError(
                f"Missing required fields: {', '.join(sorted(missing_fields))}"
            )

        if not isinstance(payload["tx_hash"], str) or not payload["tx_hash"]:
            raise TransactionValidationError("Invalid transaction hash")

        address = payload["address"]
        if not isinstance(address, str) or not self._eth_address_regex.match(address):
            raise TransactionValidationError("Invalid EVM wallet address format")

        amount = payload["amount"]
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise TransactionValidationError("Amount must be a positive number")

        currency = payload["currency"]
        if currency not in self._supported_currencies:
            raise TransactionValidationError(f"Unsupported currency: {currency}")

    def process_batch(self, raw_transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        processed = []
        for tx in raw_transactions:
            try:
                self.validate_payload(tx)
                processed.append({
                    "hash": tx["tx_hash"],
                    "recipient": tx["address"].lower(),
                    "value": float(tx["amount"]),
                    "token": tx["currency"],
                    "status": "validated",
                })
            except TransactionValidationError as err:
                processed.append({
                    "hash": tx.get("tx_hash", "unknown") if isinstance(tx, dict) else "unknown",
                    "status": "failed",
                    "error": str(err),
                })
        return processed
