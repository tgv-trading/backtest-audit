import json
import sys


def audit(rows):
    findings = []
    for i, r in enumerate(rows, 1):

        def flag(message):
            findings.append((i, message))

        if (
            not isinstance(r, dict)
            or any(
                type(r.get(k)) is not int or r[k] < 0
                for k in "feature_ms signal_ms fill_ms bid ask price fee".split()
            )
            or r.get("side") not in ("buy", "sell")
            or r["bid"] > r["ask"]
        ):
            flag("invalid record")
            continue
        if r["feature_ms"] > r["signal_ms"]:
            flag("future feature")
        if r["fill_ms"] < r["signal_ms"]:
            flag("premature fill")
        if r["price"] < r["ask"] if r["side"] == "buy" else r["price"] > r["bid"]:
            flag("price improvement needs evidence")
        if not r["fee"]:
            flag("verify zero fees")
    return findings or ([(0, "no trades")] if not rows else [])


if __name__ == "__main__":
    findings = audit(json.load(sys.stdin))
    print(json.dumps(findings))
    sys.exit(bool(findings))
