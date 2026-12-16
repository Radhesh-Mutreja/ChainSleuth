# ChainSleuth — Blockchain Security & Digital Forensics Lab

ChainSleuth is an offline, educational blockchain security and digital-forensics project. It combines a toy proof-of-work blockchain, Merkle-tree integrity checks, RSA digital signatures, wallet transaction tracing, suspicious-flow heuristics, and Solidity smart-contract security demonstrations.

> **Scope:** This is a local simulation, not a production blockchain, cryptocurrency, exchange-monitoring system, or attribution engine. Wallet labels and transactions are synthetic. Heuristic flags are investigative leads, not proof of wrongdoing.

## Features

- **Blockchain core:** SHA-256 block hashing, configurable proof-of-work, chain-link validation, and tamper detection.
- **Merkle tree:** transaction leaves, odd-leaf duplication, root calculation, and inclusion proofs.
- **Digital signatures:** RSA-PSS signing and verification, including tamper checks.
- **Transaction forensics:** directed wallet graph, forward/backward tracing, hop limits, known-entity labels, and explainable risk indicators.
- **Investigation report:** JSON report with chain status, transaction count, Merkle root, traced wallets, and flags.
- **Solidity lab:** storage, rental, voting, vulnerable reentrancy example, and secured withdrawal pattern.

## Architecture

```text
                     ChainSleuth CLI
                           |
       +-------------------+-------------------+
       |                   |                   |
   Blockchain           Crypto              Forensics
   - blocks             - Merkle tree       - wallet graph
   - PoW                - RSA-PSS           - tracing
   - validation         - verification      - risk flags
       |                   |                   |
       +-------------------+-------------------+
                           |
                    Investigation report
                           |
                  Solidity Security Lab
          - Storage / Rental / Voting contracts
          - VulnerableBank / SecureBank
```

## Quick start

Requires Python 3.10+.

```bash
# Optional: create a virtual environment
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
python -m chainsleuth demo
```

Run individual modules:

```bash
python -m chainsleuth chain
python -m chainsleuth merkle
python -m chainsleuth signature
python -m chainsleuth trace Victim
python -m chainsleuth report
```

Run tests:

```bash
pip install -r requirements-dev.txt
pytest -q
```

## Example investigation

The built-in dataset is entirely synthetic. It models a victim wallet sending funds to a suspicious wallet, which distributes funds across several intermediary wallets. Some funds then reach a synthetic mixer label or exchange label.

```bash
python -m chainsleuth trace Victim
python -m chainsleuth report
```

The tracer uses breadth-first search (BFS). It reports paths and simple indicators such as:
- one wallet sending to three or more distinct recipients;
- funds reaching an entity labelled as a mixing service;
- funds reaching an entity labelled as an exchange where a lawful investigator might seek records.

These labels are supplied by the demo dataset. The program does not identify real-world wallet owners.

## Solidity lab (Remix IDE)

Open the `.sol` files in `contracts/` using [Remix IDE](https://remix.ethereum.org/).

Suggested order:
1. `Storage.sol` — deploy, store a number, retrieve it.
2. `HouseRental.sol` — deploy with a rent amount in wei; test landlord and tenant functions.
3. `Voting.sol` — deploy with candidate names; vote, close voting, inspect winner.
4. `VulnerableBank.sol` — inspect the unsafe external call before the balance update.
5. `SecureBank.sol` — compare the checks-effects-interactions pattern and reentrancy guard.

**Important:** `VulnerableBank.sol` is intentionally insecure and must only be used in Remix VM or another isolated local test environment. Never deploy it with real funds.

The Solidity contracts are educational standalone contracts. They are not automatically connected to the Python simulator.

## Security design notes

### Blockchain integrity
Each block hashes its index, timestamp, data, previous hash, and nonce. Mining searches for a hash with a configurable number of leading zeroes. Validation recomputes hashes and checks previous-hash links.

This is a teaching implementation. It does not implement peer-to-peer consensus, difficulty adjustment, fork choice, networking, persistent storage, or production-grade transaction validation.

### Merkle tree
Transactions are hashed into leaves. Adjacent hashes are concatenated and hashed repeatedly until one root remains. When a level has an odd number of nodes, the final node is duplicated. Inclusion proofs allow a verifier to check whether a transaction hash is committed by a root.

### Digital signatures
RSA-PSS with SHA-256 is used to sign transaction payloads. The public key verifies authenticity and detects payload modification. The demo generates a fresh key pair each run; it does not provide identity certification or key management.

### Reentrancy
The vulnerable example transfers Ether before updating the caller's balance. A malicious receiver can call back into `withdraw()` before the balance is cleared. The secure example updates state before the external call and uses a reentrancy guard.

## Project structure

```text
ChainSleuth/
├── chainsleuth/
│   ├── __init__.py
│   ├── __main__.py
│   ├── blockchain.py
│   ├── merkle.py
│   ├── signatures.py
│   ├── forensics.py
│   ├── reporting.py
│   └── demo_data.py
├── contracts/
│   ├── Storage.sol
│   ├── HouseRental.sol
│   ├── Voting.sol
│   ├── VulnerableBank.sol
│   └── SecureBank.sol
├── tests/
│   ├── test_blockchain.py
│   ├── test_merkle.py
│   ├── test_signatures.py
│   └── test_forensics.py
├── docs/
│   └── SECURITY_MODEL.md
├── requirements.txt
├── requirements-dev.txt
└── LICENSE
```

## Roadmap

- [ ] Add persistent SQLite case storage.
- [ ] Add a Streamlit investigation dashboard.
- [ ] Add CSV transaction import with schema validation.
- [ ] Add configurable graph-risk rules and case notes.
- [ ] Add Solidity unit tests and static-analysis workflow.
- [ ] Add reproducible signed case-export bundles.

## Disclaimer

ChainSleuth is intended for education, defensive security training, and analysis of synthetic or lawfully obtained data. Do not use it to access wallets, deanonymize individuals, or investigate transactions without appropriate legal authority.
