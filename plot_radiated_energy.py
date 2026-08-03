from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux

import matplotlib.pyplot as plt

# Binary system
binary = BinarySystem(30, 30)

# Inspiral evolution
solver = Inspiral(binary)

time, frequency = solver.evolve_to_merger()

# Energy
energy = EnergyFlux(binary, frequency)
radiated = energy.radiated_energy(time)

# Plot
plt.figure(figsize=(8,5))

plt.plot(
    time,
    radiated,
    linewidth=2,
    label="Radiated Energy"
)

plt.xlabel("Time (s)")
plt.ylabel("Radiated Energy (J)")
plt.title("Cumulative Radiated Energy")

plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig(
    "figures/radiated_energy.png",
    dpi=300
)

plt.show()

print(f"Initial Energy : {radiated[0]:.6e} J")
print(f"Final Energy   : {radiated[-1]:.6e} J")