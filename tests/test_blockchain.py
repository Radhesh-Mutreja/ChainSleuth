from chainsleuth.blockchain import Blockchain


def test_chain_valid_after_mining():
    chain = Blockchain(difficulty=2)
    chain.add_block({"payment": "A->B"})
    assert chain.is_valid()


def test_tampering_is_detected():
    chain = Blockchain(difficulty=2)
    chain.add_block({"payment": "A->B"})
    chain.chain[1].data = {"payment": "A->Mallory"}
    assert not chain.is_valid()
