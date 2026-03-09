import random
from collections import defaultdict


ACTION_PROFILES = {
    "passive": {"edge_bps": 5.0, "fill_boost": 0.75},
    "balanced": {"edge_bps": 9.0, "fill_boost": 1.0},
    "aggressive": {"edge_bps": 14.0, "fill_boost": 1.25},
}


class ContextualBanditPolicy:
    def __init__(self, rng: random.Random, epsilon: float = 0.12):
        self.rng = rng
        self.epsilon = epsilon
        self.value = defaultdict(float)
        self.counts = defaultdict(int)

    def _key(self, regime: str, action: str) -> str:
        return f"{regime}:{action}"

    def choose(self, regime: str) -> str:
        actions = list(ACTION_PROFILES)
        if self.rng.random() < self.epsilon:
            return self.rng.choice(actions)

        scored = []
        for a in actions:
            k = self._key(regime, a)
            bonus = 1.0 / (1 + self.counts[k])
            scored.append((self.value[k] + bonus, a))
        scored.sort(reverse=True)
        return scored[0][1]

    def learn(self, regime: str, action: str, reward: float) -> None:
        k = self._key(regime, action)
        self.counts[k] += 1
        n = self.counts[k]
        self.value[k] += (reward - self.value[k]) / n
