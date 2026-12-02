from typing import Final

# Network identifiers
MAINNET_ID: Final[str] = 'mainnet'
TESTNET_ID: Final[str] = 'testnet'

# Default protocol settings
DEFAULT_TIMEOUT: Final[int] = 30
MAX_RETRIES: Final[int] = 3
BLOCK_TIME_SEC: Final[int] = 12

# Crypto assets
ASSET_BTC: Final[str] = 'BTC'
ASSET_ETH: Final[str] = 'ETH'
ASSET_SOL: Final[str] = 'SOL'

# Precision settings
DEFAULT_DECIMALS: Final[int] = 8
GAS_PRECISION: Final[int] = 18

# Error codes
ERR_CONNECTION: Final[int] = 1001
ERR_VALIDATION: Final[int] = 1002
ERR_TIMEOUT: Final[int] = 1003