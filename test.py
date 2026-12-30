from audit import audit

row = dict(
    feature_ms=10,
    signal_ms=10,
    fill_ms=11,
    side="buy",
    bid=90,
    ask=100,
    price=100,
    fee=1,
)
assert not audit([row])
assert len(audit([dict(row, feature_ms=12, price=95, fee=0)])) == 3
assert audit([dict(row, side="sell", price=99)])
assert audit([dict(row, price=float("nan"))])
