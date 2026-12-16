from chainsleuth.demo_data import DEMO_TRANSACTIONS, LABELS
from chainsleuth.forensics import TransactionTracer


def test_forward_trace_reaches_expected_wallets():
    tracer = TransactionTracer(DEMO_TRANSACTIONS, LABELS)
    result = tracer.trace_forward("Victim")
    assert "Scammer1" in result["reached"]
    assert "Wallet9" in result["reached"]


def test_risk_indicators_are_explainable():
    tracer = TransactionTracer(DEMO_TRANSACTIONS, LABELS)
    result = tracer.trace_forward("Victim")
    flags = tracer.red_flags("Victim", result["reached"])
    assert any("distinct recipients" in flag for flag in flags)
    assert any("mixing service" in flag for flag in flags)
