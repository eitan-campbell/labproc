import numpy as np

from .equipment import EQUIPMENT


class Lab:
    """Gives each piece of equipment one random error per simulated run."""

    def __init__(self, n, seed, active):
        self.rng = np.random.default_rng(seed)
        self.n, self.active, self.errors = n, active, {}

    def measure(self, name, value):
        if name not in self.active:
            return value
        if name not in self.errors:
            tolerance, _unit = EQUIPMENT[name]
            self.errors[name] = self.rng.uniform(-tolerance, tolerance, self.n)
        return value + self.errors[name]


class Procedure:
    def __init__(self, steps, start_conc=None):
        self.steps, self.start_conc = steps, start_conc
        self.equipment = {name for step in steps for name in step.equipment}

    def run(self, n=100_000, seed=1, active=None):
        lab = Lab(n, seed, self.equipment if active is None else active)
        conc = self.start_conc
        for step in self.steps:
            conc = step.apply(conc, lab)
        return conc

    def biggest_errors(self):
        spread = {name: self.run(active={name}).std() for name in self.equipment}
        return sorted(spread.items(), key=lambda item: item[1], reverse=True)