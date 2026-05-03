"""
Quick-start example: connect to a local Anvil fork and read vault state.

Run with:
    python src/examples/transfer.py

Requires ANVIL_RPC_URL set in environment, or defaults to localhost:8545.
"""

import os
from web3 import Web3

RPC_URL = os.getenv("ANVIL_RPC_URL", "http://127.0.0.1:8545")
VAULT_ADDRESS = "0x1234000000000000000000000000000000abcdef"

def main():
    w3 = Web3(Web3.HTTPProvider(RPC_URL))

    if not w3.is_connected():
        raise ConnectionError(f"Could not connect to RPC at {RPC_URL}. Is Anvil running?")

    block = w3.eth.block_number
    print(f"Connected to local fork at block {block}")

    # Dummy read — replace with actual ABI call
    balance = w3.eth.get_balance(VAULT_ADDRESS)
    formatted = w3.from_wei(balance, "ether")
    print(f"Vault balance: {formatted} ETH")

if __name__ == "__main__":
    main()
