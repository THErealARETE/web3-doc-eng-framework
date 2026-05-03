---
title: "Quick Start"
description: "Get from zero to a working Polkadot SDK interaction in under five minutes using a local Anvil fork."
---

# Quick Start

This tutorial walks you through connecting to a local forked chain and executing your first read operation against a deployed contract. By the end, you will have a reproducible local environment that mirrors mainnet state exactly.

**Time to complete:** ~5 minutes  
**Difficulty:** Beginner

---

--8<-- "includes/prerequisites.md"

---

## Step 1: Fork Mainnet Locally

Start a local Anvil node forked from a known mainnet block:

```bash
anvil --fork-url $ETH_RPC_URL --fork-block-number 19500000
```

This pins your environment to block `19500000`. Every developer running this command works from identical state — no faucets, no testnet instability.

---

## Step 2: Run the Example

```bash
cargo run --example quick_start
```

This runs the following source file directly:

```rust
--8<-- "src/examples/transfer.py"
```

---

## Step 3: Verify the Output

You should see output similar to:

```text
Connected to local fork at block 19500000
Vault balance: 1000.00 USDC
Transaction submitted: 0xabc...
```

If you see a connection error, confirm Anvil is running and `$ETH_RPC_URL` is set in your environment.

---

--8<-- "includes/warning.md"

---

**Next:** [How to embed live source code in documentation →](../how-to/embed-source-code.md)
