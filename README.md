# backtest-audit

Flag future information, early fills, favorable prices and missing costs in trade logs.

## Try it

Pipe a JSON array to `python audit.py`. Use integer milliseconds on one clock, bid and ask at fill, and integer cents. Exit 1 means review the numbered findings. Better-than-touch fills may be valid. This cannot prove a strategy is free of overfitting.

```sh
echo '[{"feature_ms":12,"signal_ms":10,"fill_ms":11,"bid":90,"ask":100,"price":95,"side":"buy","fee":1}]' | python audit.py
```

Expect two flags: the feature arrived after the decision and the buy beat the ask.

## Verify

From the repository root with Python 3.11+, run `python test.py`. Examples are synthetic. Research preview, not trading advice.

[Terminal Gravity](https://github.com/tgv-trading)
