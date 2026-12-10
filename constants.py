"""Cryptocurrency network constants and token specifications."""

from enum import IntEnum, unique
from typing import Dict, Final, Set


@unique
class ChainId(IntEnum):
    """Supported blockchain network IDs."""

    ETHEREUM: Final[int] = 1
    OPTIMISM: Final[int] = 10
    BSC: Final[int] = 56
    POLYGON: Final[int] = 137
    ARBITRUM: Final[int] = 42161
    AVALANCHE: Final[int] = 43114


DEFAULT_DECIMALS: Final[int] = 18
GWEI_TO_WEI: Final[int] = 10**9
ETHER_TO_WEI: Final[int] = 10**18
MAX_UINT256: Final[int] = 2**256 - 1

RPC_ENDPOINTS: Final[Dict[ChainId, str]] = {
    ChainId.ETHEREUM: "https://eth.llamarpc.com",
    ChainId.OPTIMISM: "https://mainnet.optimism.io",
    ChainId.BSC: "https://bsc-dataseed.binance.org",
    ChainId.POLYGON: "https://polygon-rpc.com",
    ChainId.ARBITRUM: "https://arb1.arbitrum.io/rpc",
    ChainId.AVALANCHE: "https://api.avax.network/ext/bc/C/rpc",
}

STABLECOIN_SYMBOLS: Final[Set[str]] = {
    "USDT",
    "USDC",
    "DAI",
    "BUSD",
    "FRAX",
    "TUSD",
}


def get_rpc_url(chain_id: ChainId) -> str:
    """Retrieve default RPC endpoint URL for a chain ID.

    Args:
        chain_id: Target blockchain network identifier.

    Returns:
        The default HTTPS RPC URL.

    Raises:
        ValueError: If chain_id is unsupported.
    """
    if chain_id not in RPC_ENDPOINTS:
        raise ValueError(f"Unsupported chain ID: {chain_id}")
    return RPC_ENDPOINTS[chain_id]
