# ChainSleuth 🔍⛓️

**An educational blockchain security and digital forensics platform** combining cryptographic verification, transaction tracing, and smart contract security analysis.

ChainSleuth brings together blockchain fundamentals and cybersecurity concepts in one hands-on Python and Solidity project.

## 🚀 Features

- **Toy Blockchain:** SHA-256 hashing, block creation, and proof-of-work mining.
- **Merkle Trees:** Transaction integrity verification and Merkle root generation.
- **Digital Signatures:** RSA-PSS signing and signature verification.
- **CryptoTracer:** Synthetic wallet transaction tracing and suspicious activity analysis.
- **Smart Contract Security:** Solidity examples covering common contract patterns and vulnerabilities.
- **Security Reporting:** Generate readable reports from transaction investigations.

## 🛠️ Technologies

- Python
- Solidity
- SHA-256
- RSA-PSS
- Ethereum smart contract concepts
- Pytest

## 📁 Project Structure

```text
ChainSleuth/
├── chainsleuth/
│   ├── blockchain.py
│   ├── merkle.py
│   ├── signatures.py
│   ├── forensics.py
│   ├── reporting.py
│   ├── demo_data.py
│   └── __main__.py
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
├── LICENSE
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Radhesh-Mutreja/ChainSleuth.git
cd ChainSleuth
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

For development and testing:

```bash
pip install -r requirements-dev.txt
```

## ▶️ Usage

Run the complete demonstration:

```bash
python -m chainsleuth demo
```

Explore individual modules:

```bash
python -m chainsleuth chain
python -m chainsleuth merkle
python -m chainsleuth signature
python -m chainsleuth trace Victim
python -m chainsleuth report
```

Run the test suite:

```bash
pytest
```

## 🔐 Security Concepts Demonstrated

| Concept | Implementation |
|---|---|
| Cryptographic hashing | SHA-256 |
| Data integrity | Merkle Trees |
| Authentication | RSA-PSS Digital Signatures |
| Blockchain fundamentals | Hash-linked blocks and proof-of-work |
| Transaction analysis | Wallet tracing and red-flag detection |
| Smart contract vulnerabilities | Reentrancy |
| Secure contract development | Checks-Effects-Interactions pattern |

## ⚠️ Disclaimer

ChainSleuth is an educational project. Its blockchain and transaction-tracing components use simplified logic and synthetic data.

It is not a production blockchain, a real-world cryptocurrency investigation platform, or a substitute for professional forensic tools. The Solidity contracts are intended for security education and should not be deployed with real funds.

## 🔮 Future Improvements

- Interactive transaction graph visualization
- Integration with Ethereum testnets
- Expanded smart contract vulnerability demonstrations
- More advanced forensic heuristics
- Automated investigation report generation

## 👨‍💻 Author

**Radhesh Mutreja**

GitHub: [@Radhesh-Mutreja](https://github.com/Radhesh-Mutreja)

MSc Digital Forensics and Information Security | Cybersecurity | Blockchain Security | Digital Forensics

---

*Built as a hands-on exploration of blockchain technology, cryptography, and digital forensics.*
