# ChainSleuth Security Model

## Assets and evidence
- Block contents and previous-hash links.
- Ordered transaction strings committed by a Merkle root.
- Private signing keys and public verification keys.
- Synthetic wallet graph and investigator-generated report.

## Security properties demonstrated
| Component | Property | Demonstration |
|---|---|---|
| Blockchain | Tamper evidence | Recompute block hashes and verify chain links |
| Merkle tree | Data commitment | Inclusion proof against a root |
| RSA-PSS | Authenticity/integrity | Verify signature; reject modified message |
| Tracer | Explainable investigation | BFS paths and transparent heuristic flags |
| SecureBank | Reentrancy mitigation | Checks-effects-interactions and mutex |

## Important limitations
- The blockchain is a single-process toy chain, not a decentralized consensus system.
- SHA-256 chaining does not make data immutable against an attacker who can rewrite and re-mine the entire chain.
- RSA key generation is ephemeral. There is no secure key storage, certificate authority, or identity binding.
- Wallet graph heuristics can produce false positives and false negatives.
- Transaction amounts in the demo are floating-point ETH values for readability; production financial systems should use integer base units.
- The Solidity contracts omit production features such as access-control libraries, pausing, upgrade strategy, dispute resolution, and comprehensive testing.
- The vulnerable contract is intentionally unsafe and must never hold real assets.

## Responsible use
Only analyze synthetic data or records you are authorized to examine. Do not infer real-world identity from wallet addresses or treat heuristic flags as proof of misconduct.
