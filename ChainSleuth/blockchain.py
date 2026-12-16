from __future__ import annotations
from dataclasses import dataclass
from hashlib import sha256
import json
import time
from typing import Any


def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


@dataclass
class Block:
    index: int
    timestamp: float
    data: Any
    previous_hash: str
    nonce: int = 0
    hash: str = ""

    def calculate_hash(self) -> str:
        payload = (
            f"{self.index}|{self.timestamp:.6f}|{canonical_json(self.data)}|"
            f"{self.previous_hash}|{self.nonce}"
        )
        return sha256(payload.encode("utf-8")).hexdigest()

    def mine(self, difficulty: int) -> None:
        target = "0" * difficulty
        while True:
            candidate = self.calculate_hash()
            if candidate.startswith(target):
                self.hash = candidate
                return
            self.nonce += 1


class Blockchain:
    def __init__(self, difficulty: int = 3):
        if not 1 <= difficulty <= 6:
            raise ValueError("difficulty must be between 1 and 6 for this demo")
        self.difficulty = difficulty
        genesis = Block(0, time.time(), {"message": "Genesis Block"}, "0")
        genesis.mine(self.difficulty)
        self.chain = [genesis]

    def add_block(self, data: Any) -> Block:
        previous = self.chain[-1]
        block = Block(len(self.chain), time.time(), data, previous.hash)
        block.mine(self.difficulty)
        self.chain.append(block)
        return block

    def is_valid(self) -> bool:
        for index, block in enumerate(self.chain):
            if block.hash != block.calculate_hash():
                return False
            if index == 0:
                if block.previous_hash != "0":
                    return False
            else:
                previous = self.chain[index - 1]
                if block.previous_hash != previous.hash:
                    return False
                if not block.hash.startswith("0" * self.difficulty):
                    return False
        return True

    def describe(self) -> str:
        lines = []
        for block in self.chain:
            lines.append(
                f"Block {block.index} | nonce={block.nonce}\n"
                f"  previous: {block.previous_hash}\n"
                f"  hash:     {block.hash}\n"
                f"  data:     {canonical_json(block.data)}"
            )
        return "\n".join(lines)
