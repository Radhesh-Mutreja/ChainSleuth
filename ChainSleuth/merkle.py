from __future__ import annotations
from hashlib import sha256


def hash_text(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


def _leaf_hash(transaction: str) -> str:
    return hash_text(transaction)


def _build_levels(transactions: list[str]) -> list[list[str]]:
    if not transactions:
        raise ValueError("Merkle tree requires at least one transaction")
    levels = [[_leaf_hash(tx) for tx in transactions]]
    while len(levels[-1]) > 1:
        current = levels[-1][:]
        if len(current) % 2:
            current.append(current[-1])
        parent = [
            hash_text(current[i] + current[i + 1])
            for i in range(0, len(current), 2)
        ]
        levels.append(parent)
    return levels


def merkle_root(transactions: list[str]) -> str:
    return _build_levels(transactions)[-1][0]


def inclusion_proof(transactions: list[str], index: int) -> list[dict[str, str]]:
    levels = _build_levels(transactions)
    if not 0 <= index < len(transactions):
        raise IndexError("transaction index out of range")
    proof = []
    position = index
    for level in levels[:-1]:
        nodes = level[:]
        if len(nodes) % 2:
            nodes.append(nodes[-1])
        sibling_index = position - 1 if position % 2 else position + 1
        proof.append({
            "side": "left" if sibling_index < position else "right",
            "hash": nodes[sibling_index],
        })
        position //= 2
    return proof


def verify_inclusion(transaction: str, proof: list[dict[str, str]], root: str) -> bool:
    current = _leaf_hash(transaction)
    for item in proof:
        sibling = item["hash"]
        if item["side"] == "left":
            current = hash_text(sibling + current)
        elif item["side"] == "right":
            current = hash_text(current + sibling)
        else:
            return False
    return current == root
