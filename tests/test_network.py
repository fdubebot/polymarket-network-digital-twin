import random
from src.pndt.network import NetworkConfig, NetworkSimulator


def test_network_step_non_negative_latency():
    sim = NetworkSimulator(NetworkConfig(), random.Random(0))
    for _ in range(100):
        tick = sim.step()
        assert tick.latency_ms >= 0
