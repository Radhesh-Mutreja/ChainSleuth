from chainsleuth.signatures import generate_keypair, sign_message, verify_signature


def test_signature_verifies_and_detects_tampering():
    private_key, public_key = generate_keypair()
    message = b"Transfer 100 coins to Bob"
    signature = sign_message(private_key, message)
    assert verify_signature(public_key, message, signature)
    assert not verify_signature(public_key, b"Transfer 900 coins to Bob", signature)
