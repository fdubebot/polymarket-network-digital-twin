# polymarket-network-digital-twin

A Python simulation lab for **network-aware Polymarket quoting**.

This project models how latency/jitter/packet loss can degrade edge in short-horizon trading, and includes an adaptive "AI" policy layer to tune quoting aggressiveness by regime.

## Why this exists

Most trading backtests assume perfect networking. In practice, network microstructure can be the difference between positive and negative expectancy. This repo provides a compact but extensible digital twin with:

- Market state simulator (price path + spread + volatility)
- Network path simulator (latency, jitter, packet loss, burst degradation)
- Fill model sensitive to quote quality and message delays
- Adaptive policy optimizer (contextual bandit)
- CLI for scenario runs and result export

## Quickstart

```bash
python3 -m src.pndt.cli run --steps 2000 --seed 7 --out results.json
python3 -m pytest -q
```

## Outputs

The runner emits:

- PnL
- fill rate
- cancel failure rate
- stale quote exposure
- per-regime action performance

## Roadmap

See [PLAN.md](PLAN.md).
