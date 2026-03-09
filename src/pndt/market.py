import random
from dataclasses import dataclass

from .data_models import MarketTick


@dataclass
class MarketConfig:
    start_mid: float = 0.5
    low_vol_sigma: float = 0.0006
    high_vol_sigma: float = 0.002
    spread_bps_low: float = 18.0
    spread_bps_high: float = 60.0
    high_vol_prob: float = 0.2


class MarketSimulator:
    def __init__(self, cfg: MarketConfig, rng: random.Random):
        self.cfg = cfg
        self.rng = rng
        self.mid = cfg.start_mid

    def step(self) -> MarketTick:
        high = self.rng.random() < self.cfg.high_vol_prob
        sigma = self.cfg.high_vol_sigma if high else self.cfg.low_vol_sigma
        spread = self.cfg.spread_bps_high if high else self.cfg.spread_bps_low
        shock = self.rng.gauss(0.0, sigma)
        self.mid = min(0.99, max(0.01, self.mid + shock))
        regime = "high_vol" if high else "low_vol"
        return MarketTick(mid=self.mid, spread_bps=spread, vol_regime=regime, drift=shock)
