# absolutegar-utils

`absolutegar-utils` is a high-performance Python toolkit designed for automated crypto-asset management and on-chain data analysis. It provides robust wrappers for interaction with major EVM-compatible chains and decentralized exchange protocols.

### Features
*   **Gas-Optimized Transaction Engine:** Built-in logic for dynamic fee estimation and EIP-1559 transaction submission to minimize slippage and costs.
*   **Multi-Chain Provider Manager:** Native support for managing multiple RPC endpoints with automatic failover and latency-based node selection.
*   **On-Chain Data Fetchers:** Specialized utilities for batch-fetching token balances, event logs, and liquidity pool metrics using multicall patterns.
*   **Secure Wallet Abstraction:** Simplified signing interfaces with support for encrypted local keystores and environment-based key management.

### Installation

Requires Python 3.9+. Install directly from PyPI:

```bash
pip install absolutegar-utils
```

For development mode:

```bash
git clone https://github.com/developer/absolutegar-utils.git
cd absolutegar-utils
pip install -e .
```

### Basic Usage

Initialize the client to interact with your preferred chain and execute a balance check:

```python
from absolutegar import Client, Wallet

# Initialize with private key and provider URL
wallet = Wallet(private_key="0x...")
client = Client(rpc_url="https://rpc.ankr.com/eth", wallet=wallet)

# Fetch ERC-20 token balance
balance = client.get_token_balance(
    token_address="0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48", 
    wallet_address=wallet.address
)

print(f"Current USDC Balance: {balance}")
```

### License
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.