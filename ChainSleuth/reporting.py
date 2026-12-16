from __future__ import annotations
from datetime import datetime, timezone
import json
from pathlib import Path
from .merkle import merkle_root


def build_report(chain, transactions, tracer, trace_result, start_wallet):
    tx_strings = [f"{txid}|{sender}|{receiver}|{amount}" for txid, sender, receiver, amount in transactions]
    return {
        "project": "ChainSleuth",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "case_type": "synthetic educational demonstration",
        "chain": {
            "valid": chain.is_valid(),
            "block_count": len(chain.chain),
            "difficulty": chain.difficulty,
        },
        "transaction_evidence": {
            "count": len(transactions),
            "merkle_root": merkle_root(tx_strings),
            "note": "Root commits to the ordered synthetic transaction strings in this report.",
        },
        "investigation": {
            "start_wallet": start_wallet,
            "forward_trace": trace_result["paths"],
            "reached_wallets": trace_result["reached"],
            "risk_indicators": tracer.red_flags(start_wallet, trace_result["reached"]),
        },
        "limitations": [
            "All data and entity labels are synthetic.",
            "Risk indicators are heuristics, not proof of criminal activity.",
            "Wallet labels do not establish the identity of a person.",
            "This report is not a substitute for validated forensic tooling or legal process.",
        ],
    }


def save_report(report: dict, path: str = "chainsleuth-report.json") -> str:
    output = Path(path)
    output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return str(output.resolve())
