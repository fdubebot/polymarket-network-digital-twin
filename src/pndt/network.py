import random
from dataclasses import dataclass

from .data_models import NetworkTick


@dataclass
class NetworkConfig:
    base_latency_ms: float = 35.0
    jitter_ms: float = 25.0
    packet_loss_prob: float = 0.02
    burst_prob: float = 0.03
    burst_multiplier: float = 3.0


class NetworkSimulator:
    def __init__(self, cfg: NetworkConfig, rng: random.Random):
        self.cfg = cfg
        self.rng = rng

    def step(self) -> NetworkTick:
        burst = self.rng.random() < self.cfg.burst_prob
        jitter = abs(self.rng.gauss(0.0, self.cfg.jitter_ms))
        latency = self.cfg.base_latency_ms + jitter
        if burst:
            latency *= self.cfg.burst_multiplier

        loss_threshold = self.cfg.packet_loss_prob * (2.0 if burst else 1.0)
        loss = self.rng.random() < min(0.95, loss_threshold)
        return NetworkTick(latency_ms=latency, loss=loss, burst=burst)
