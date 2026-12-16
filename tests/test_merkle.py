import pytest
from chainsleuth.merkle import merkle_root, inclusion_proof, verify_inclusion


def test_merkle_inclusion_proof():
    txs = ["tx-a", "tx-b", "tx-c", "tx-d"]
    root = merkle_root(txs)
    proof = inclusion_proof(txs, 2)
    assert verify_inclusion("tx-c", proof, root)


def test_merkle_detects_modified_transaction():
    txs = ["tx-a", "tx-b", "tx-c"]
    root = merkle_root(txs)
    proof = inclusion_proof(txs, 2)
    assert not verify_inclusion("tx-CORRUPTED", proof, root)


def test_empty_tree_rejected():
    with pytest.raises(ValueError):
        merkle_root([])
