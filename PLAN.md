# Plan (Daily Autonomous Run)

## Objective
Build a substantial, novel prototype for **network-aware prediction market execution** that can evolve into a research platform.

## Modules
1. `network.py` — stochastic network emulator with latency/jitter/loss and burst states.
2. `market.py` — synthetic midprice/spread/vol regimes and adverse selection proxy.
3. `strategy.py` — contextual bandit selecting quoting profile (`passive`, `balanced`, `aggressive`).
4. `backtest.py` — event loop integrating network + market + strategy + PnL.
5. `cli.py` — reproducible experiments and JSON report generation.
6. `tests/` — deterministic tests for stability and correctness.

## End-user value
- Helps quantify whether infra/network upgrades are worth it.
- Demonstrates where aggressive quoting fails under degraded links.
- Gives an extensible harness for polymarket/crypto microstructure R&D.

## Follow-ups
- Plug in real market snapshots.
- Add async gateway adapters for live paper trading.
- Expand RL policy beyond bandits.
