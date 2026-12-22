import numpy as np

rng = np.random.default_rng(1)
n = 100_000

stock = 0.1000                                   # mol/L, treated as exact
pipet = rng.uniform(10 - 0.02, 10 + 0.02, n)     # 10 mL Class A
flask = rng.uniform(100 - 0.08, 100 + 0.08, n)   # 100 mL Class A

conc = stock * pipet / flask
print(f"{conc.mean():.6f} ± {conc.std():.6f} mol/L")