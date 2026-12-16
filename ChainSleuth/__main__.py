import argparse
import json
from .blockchain import Blockchain
from .demo_data import DEMO_TRANSACTIONS, LABELS
from .forensics import TransactionTracer
from .merkle import merkle_root, inclusion_proof, verify_inclusion
from .reporting import build_report, save_report
from .signatures import generate_keypair, sign_message, verify_signature


def run_chain():
    chain = Blockchain(difficulty=3)
    chain.add_block(["Alice pays Bob 10"])
    chain.add_block(["Bob pays Carol 5"])
    print(chain.describe())
    print("Chain valid:", chain.is_valid())
    chain.chain[1].data = ["Alice pays Bob 1000"]
    print("After tampering:", chain.is_valid())


def run_merkle():
    txs = ["A->B:5", "B->C:3", "C->D:2", "D->A:1"]
    root = merkle_root(txs)
    proof = inclusion_proof(txs, 2)
    print("Merkle root:", root)
    print("Proof for transaction:", txs[2])
    print(json.dumps(proof, indent=2))
    print("Proof valid:", verify_inclusion(txs[2], proof, root))


def run_signature():
    private_key, public_key = generate_keypair()
    payload = b"Transfer 100 coins to Bob"
    signature = sign_message(private_key, payload)
    print("Original valid:", verify_signature(public_key, payload, signature))
    print("Tampered valid:", verify_signature(public_key, b"Transfer 900 coins to Bob", signature))


def run_trace(start):
    tracer = TransactionTracer(DEMO_TRANSACTIONS, LABELS)
    result = tracer.trace_forward(start)
    print(tracer.format_trace(result))
    for flag in tracer.red_flags(start, result["reached"]):
        print(f"[!] {flag}")


def run_report():
    chain = Blockchain(difficulty=2)
    chain.add_block(["Synthetic case transaction batch"])
    tracer = TransactionTracer(DEMO_TRANSACTIONS, LABELS)
    result = tracer.trace_forward("Victim")
    report = build_report(chain, DEMO_TRANSACTIONS, tracer, result, "Victim")
    path = save_report(report, "chainsleuth-report.json")
    print(json.dumps(report, indent=2))
    print(f"\nSaved report: {path}")


def run_demo():
    print("\n=== 1. BLOCKCHAIN INTEGRITY ===")
    run_chain()
    print("\n=== 2. MERKLE TREE ===")
    run_merkle()
    print("\n=== 3. DIGITAL SIGNATURE ===")
    run_signature()
    print("\n=== 4. CRYPTO FORENSICS ===")
    run_trace("Victim")
    print("\n=== 5. CASE REPORT ===")
    run_report()


def main():
    parser = argparse.ArgumentParser(description="ChainSleuth blockchain security and forensics lab")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("demo", help="run all demonstrations")
    sub.add_parser("chain", help="run blockchain integrity demonstration")
    sub.add_parser("merkle", help="run Merkle-tree demonstration")
    sub.add_parser("signature", help="run RSA-PSS signature demonstration")
    trace_parser = sub.add_parser("trace", help="trace transactions from a wallet")
    trace_parser.add_argument("wallet")
    sub.add_parser("report", help="generate a JSON investigation report")
    args = parser.parse_args()

    if args.command == "demo":
        run_demo()
    elif args.command == "chain":
        run_chain()
    elif args.command == "merkle":
        run_merkle()
    elif args.command == "signature":
        run_signature()
    elif args.command == "trace":
        run_trace(args.wallet)
    elif args.command == "report":
        run_report()


if __name__ == "__main__":
    main()
