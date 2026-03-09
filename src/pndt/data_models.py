from dataclasses import dataclass


@dataclass
class NetworkTick:
    latency_ms: float
    loss: bool
    burst: bool


@dataclass
class MarketTick:
    mid: float
    spread_bps: float
    vol_regime: str
    drift: float


@dataclass
class StepResult:
    action: str
    edge_bps: float
    filled: bool
    stale: bool
    pnl_bps: float
