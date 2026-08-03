import csv
import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

# ------------------------------------
# Parameters
# ------------------------------------

total_masses = [20, 40, 60, 80, 100]

q_values = np.linspace(0.01, 1.0, 100)

# ------------------------------------
# Output CSV
# ------------------------------------

with open("total_mass_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "TotalMass",
        "q",
        "m1",
        "m2",
        "eta",
        "ISCO_Hz",
        "Duration_s",
        "Memory",
        "Radiated_Energy_J"
    ])

    for M in total_masses:

        print(f"\nRunning M = {M} Msun")

        for q in q_values:

            m1 = M / (1 + q)
            m2 = M * q / (1 + q)

            binary = BinarySystem(m1, m2)

            solver = Inspiral(binary)

            t, f = solver.evolve_to_merger()

            energy = EnergyFlux(binary, f)

            E = energy.radiated_energy(t)

            memory = Memory(E, distance=400)

            writer.writerow([
                M,
                q,
                binary.m1,
                binary.m2,
                binary.eta,
                binary.isco_frequency,
                t[-1],
                memory.strain()[-1],
                E[-1]
            ])

print("\n✓ All simulations completed.")
print("✓ Results saved as total_mass_results.csv")