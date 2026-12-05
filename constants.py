from typing import Final

# Network identifiers
MAINNET: Final[str] = 'mainnet'
TESTNET: Final[str] = 'testnet'

# Decimal precision standards
BTC_PRECISION: Final[int] = 8
USDT_PRECISION: Final[int] = 6

# Common protocol timeout thresholds in seconds
DEFAULT_TIMEOUT: Final[float] = 30.0
STRICT_TIMEOUT: Final[float] = 5.0

# Standardized API response keys
DATA_KEY: Final[str] = 'data'
STATUS_KEY: Final[str] = 'status'
ERROR_KEY: Final[str] = 'error'

# Cryptographic algorithms
ALGO_SHA256: Final[str] = 'sha256'
ALGO_ECDSA: Final[str] = 'ecdsa'

# HTTP status code references
HTTP_OK: Final[int] = 200
HTTP_BAD_REQUEST: Final[int] = 400
HTTP_UNAUTHORIZED: Final[int] = 401
HTTP_RATE_LIMITED: Final[int] = 429

# Precision mapping for supported assets
PRECISION_MAP: Final[dict[str, int]] = {
    'BTC': BTC_PRECISION,
    'USDT': USDT_PRECISION,
    'ETH': 18,
    'SOL': 9
}