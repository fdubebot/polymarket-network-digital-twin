import json
import random
from dataclasses import asdict, dataclass

from .market import MarketConfig, MarketSimulator
from .network import NetworkConfig, NetworkSimulator
from .strategy import ACTION_PROFILES, ContextualBanditPolicy


@dataclass
class BacktestSummary:
    steps: int
    pnl_bps: float
    fills: int
    fill_rate: float
    stale_quotes: int
    stale_rate: float
    cancel_failures: int
    cancel_failure_rate: float
    action_values: dict


class BacktestEngine:
    def __init__(self, seed: int = 0):
        self.rng = random.Random(seed)
        self.market = MarketSimulator(MarketConfig(), self.rng)
        self.network = NetworkSimulator(NetworkConfig(), self.rng)
        self.policy = ContextualBanditPolicy(self.rng)

    def run(self, steps: int = 2000) -> BacktestSummary:
        pnl = 0.0
        fills = stale_quotes = cancel_failures = 0

        for _ in range(steps):
            m = self.market.step()
            n = self.network.step()
            action = self.policy.choose(m.vol_regime)
            profile = ACTION_PROFILES[action]

            # stale exposure rises with latency and volatility
            stale_prob = min(0.9, (n.latency_ms / 250.0) * (1.8 if m.vol_regime == "high_vol" else 1.0))
            stale = self.rng.random() < stale_prob

            # fill probability trades off with edge and network reliability
            base_fill = (m.spread_bps / 80.0) * profile["fill_boost"]
            fill_prob = max(0.0, min(0.95, base_fill * (0.5 if n.loss else 1.0)))
            filled = self.rng.random() < fill_prob

            edge = profile["edge_bps"]
            adverse = abs(m.drift) * 10000.0 * (1.6 if stale else 0.8)
            slippage = (n.latency_ms / 120.0) * (0.8 if filled else 0.2)
            trade_pnl = (edge if filled else 0.0) - adverse - slippage
            pnl += trade_pnl

            if filled:
                fills += 1
            if stale:
                stale_quotes += 1
            if n.loss and self.rng.random() < 0.35:
                cancel_failures += 1

            self.policy.learn(m.vol_regime, action, trade_pnl)

        return BacktestSummary(
            steps=steps,
            pnl_bps=round(pnl, 2),
            fills=fills,
            fill_rate=round(fills / steps, 4),
            stale_quotes=stale_quotes,
            stale_rate=round(stale_quotes / steps, 4),
            cancel_failures=cancel_failures,
            cancel_failure_rate=round(cancel_failures / steps, 4),
            action_values={k: round(v, 4) for k, v in self.policy.value.items()},
        )


def to_json(summary: BacktestSummary) -> str:
    return json.dumps(asdict(summary), indent=2, sort_keys=True)
