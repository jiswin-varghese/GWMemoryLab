import numpy as np
import csv

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

TOTAL_MASS = 60.0

q_values = np.linspace(0.01, 1.00, 100)

with open("mass_ratio_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "q",
        "m1",
        "m2",
        "eta",
        "ISCO_Hz",
        "Duration_s",
        "Memory",
        "Radiated_Energy_J"
    ])

    for q in q_values:

        m1 = TOTAL_MASS / (1 + q)
        m2 = TOTAL_MASS * q / (1 + q)

        binary = BinarySystem(m1, m2)

        solver = Inspiral(binary)

        t, f = solver.evolve_to_merger()

        energy = EnergyFlux(binary, f)

        E = energy.radiated_energy(t)

        memory = Memory(E, distance=400)

        writer.writerow([
            q,
            binary.m1,
            binary.m2,
            binary.eta,
            binary.isco_frequency,
            t[-1],
            memory.strain()[-1],
            E[-1]
        ])

print("✓ 100 binary systems completed.")
print("✓ Results saved as mass_ratio_results.csv")