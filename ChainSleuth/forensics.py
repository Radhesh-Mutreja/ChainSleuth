from __future__ import annotations
from collections import defaultdict, deque
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Transaction:
    txid: str
    sender: str
    receiver: str
    amount: float


class TransactionTracer:
    def __init__(self, transactions: Iterable[tuple], labels: dict[str, str] | None = None):
        self.transactions = [Transaction(*row) for row in transactions]
        self.labels = labels or {}
        self.outgoing = defaultdict(list)
        self.incoming = defaultdict(list)
        for tx in self.transactions:
            self.outgoing[tx.sender].append(tx)
            self.incoming[tx.receiver].append(tx)

    def trace_forward(self, start: str, max_hops: int = 5) -> dict:
        queue = deque([(start, 0)])
        seen = {start}
        paths = []
        while queue:
            wallet, depth = queue.popleft()
            if depth >= max_hops:
                continue
            for tx in self.outgoing[wallet]:
                paths.append({
                    "hop": depth + 1, "txid": tx.txid, "sender": tx.sender,
                    "receiver": tx.receiver, "amount": tx.amount,
                    "receiver_label": self.labels.get(tx.receiver),
                })
                if tx.receiver not in seen:
                    seen.add(tx.receiver)
                    queue.append((tx.receiver, depth + 1))
        return {"start": start, "max_hops": max_hops, "paths": paths, "reached": sorted(seen - {start})}

    def trace_backward(self, wallet: str, max_hops: int = 5) -> list[dict]:
        queue = deque([(wallet, 0)])
        seen = {wallet}
        paths = []
        while queue:
            current, depth = queue.popleft()
            if depth >= max_hops:
                continue
            for tx in self.incoming[current]:
                paths.append({
                    "hop": depth + 1, "txid": tx.txid, "sender": tx.sender,
                    "receiver": tx.receiver, "amount": tx.amount,
                    "sender_label": self.labels.get(tx.sender),
                })
                if tx.sender not in seen:
                    seen.add(tx.sender)
                    queue.append((tx.sender, depth + 1))
        return paths

    def red_flags(self, start: str, reached: Iterable[str]) -> list[str]:
        flags = []
        for wallet in sorted({start, *reached}):
            recipients = {tx.receiver for tx in self.outgoing[wallet]}
            if len(recipients) >= 3:
                flags.append(
                    f"{wallet} distributes funds to {len(recipients)} distinct recipients (possible layering pattern)"
                )
            label = self.labels.get(wallet, "").lower()
            if "mixing" in label or "mixer" in label:
                flags.append(f"{wallet} is labelled as a mixing service in the supplied dataset")
            if "exchange" in label:
                flags.append(f"{wallet} is labelled as an exchange; records may require lawful process")
        return flags

    @staticmethod
    def format_trace(result: dict) -> str:
        lines = [f"Forward trace from {result['start']} (max {result['max_hops']} hops):"]
        for item in result["paths"]:
            label = f" [{item['receiver_label']}]" if item["receiver_label"] else ""
            lines.append(
                f"  Hop {item['hop']}: {item['txid']} {item['sender']} -> "
                f"{item['receiver']}{label} | {item['amount']} ETH"
            )
        lines.append("Reached wallets: " + (", ".join(result["reached"]) or "none"))
        return "\n".join(lines)
