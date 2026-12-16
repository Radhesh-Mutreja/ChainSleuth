# Synthetic data only: (txid, sender, receiver, amount)
DEMO_TRANSACTIONS = [
    ("tx01", "Victim", "Scammer1", 10.0),
    ("tx02", "Scammer1", "Mule1", 4.0),
    ("tx03", "Scammer1", "Mule2", 3.0),
    ("tx04", "Scammer1", "Mule3", 2.9),
    ("tx05", "Mule1", "Mixer", 3.9),
    ("tx06", "Mule2", "Mixer", 2.9),
    ("tx07", "Mule3", "Exchange", 2.8),
    ("tx08", "Mixer", "Wallet9", 6.5),
    ("tx09", "Alice", "Bob", 1.0),
]

LABELS = {
    "Mixer": "mixing service",
    "Exchange": "exchange (records may be available through lawful process)",
}
