import numpy as np
import pandas as pd

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

# -----------------------------
# Simulation settings
# -----------------------------

TOTAL_MASS = 60.0

frequencies = [10, 20, 30, 40]

q_values = np.linspace(0.01, 1.0, 100)

summary = []

for f0 in frequencies:

    eta_all = []
    memory_all = []

    print(f"\nRunning f0 = {f0} Hz")

    for q in q_values:

        m1 = TOTAL_MASS / (1 + q)
        m2 = TOTAL_MASS - m1

        binary = BinarySystem(m1, m2)

        solver = Inspiral(binary, f0=f0)

        t, f = solver.evolve_to_merger()

        flux = EnergyFlux(binary, f)

# cumulative radiated energy
        energy = flux.radiated_energy(t)

# memory object
        memory = Memory(energy)

# strain
        h = memory.strain()

        memory_all.append(h[-1])
        eta_all.append(binary.eta)
    eta_all = np.array(eta_all)
    memory_all = np.array(memory_all)

    # Fit through origin
    A = np.sum(eta_all * memory_all) / np.sum(eta_all**2)

    fit = A * eta_all

    ss_res = np.sum((memory_all-fit)**2)
    ss_tot = np.sum((memory_all-np.mean(memory_all))**2)

    r2 = 1 - ss_res/ss_tot

    sigma2 = ss_res/(len(eta_all)-1)
    stderr = np.sqrt(sigma2/np.sum(eta_all**2))

    summary.append([f0, A, stderr, r2])

summary = pd.DataFrame(
    summary,
    columns=[
        "f0 (Hz)",
        "Slope A",
        "Std Error",
        "R2"
    ]
)

print("\n")
print(summary)

summary.to_csv(
    "frequency_dependence.csv",
    index=False
)

print("\nSaved as frequency_dependence.csv")