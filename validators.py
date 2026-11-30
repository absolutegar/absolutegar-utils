import re
from typing import Any, Dict, Union


class ValidationError(Exception):
    pass


def validate_address(address: str, chain: str = "ETH") -> bool:
    if not isinstance(address, str):
        raise ValidationError("Address must be a string")
    chain_upper = chain.upper()
    if chain_upper == "ETH":
        if not re.match(r"^0x[a-fA-F0-9]{40}$", address):
            raise ValidationError(f"Invalid Ethereum address: {address}")
    elif chain_upper == "BTC":
        if not re.match(r"^(1|3|bc1)[a-zA-HJ-NP-Z0-9]{25,62}$", address):
            raise ValidationError(f"Invalid Bitcoin address: {address}")
    else:
        raise ValidationError(f"Unsupported chain: {chain}")
    return True


def validate_amount(amount: Union[int, float]) -> bool:
    if not isinstance(amount, (int, float)) or isinstance(amount, bool):
        raise ValidationError("Amount must be numeric")
    if amount <= 0:
        raise ValidationError("Amount must be greater than zero")
    return True


def validate_tx_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValidationError("Payload must be a dictionary")
    required_keys = {"address", "amount", "chain"}
    missing = required_keys - payload.keys()
    if missing:
        raise ValidationError(f"Missing required keys: {', '.join(missing)}")
    validate_address(payload["address"], payload.get("chain", "ETH"))
    validate_amount(payload["amount"])
    return payload
