from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

import matplotlib.pyplot as plt

# Binary
binary = BinarySystem(30, 30)

# Inspiral
solver = Inspiral(binary)

time, frequency = solver.evolve_to_merger()

# Energy
energy = EnergyFlux(binary, frequency)
radiated_energy = energy.radiated_energy(time)

# Memory
memory = Memory(radiated_energy)

h_mem = memory.strain()

# Plot
plt.figure(figsize=(8,5))

plt.plot(
    time,
    h_mem,
    linewidth=2,
    label="GW Memory"
)

plt.xlabel("Time (s)")
plt.ylabel("Memory Strain")

plt.title("Growth of Christodoulou Gravitational-Wave Memory")

plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig(
    "figures/memory_growth.png",
    dpi=300
)

plt.show()

print("Final Memory =", h_mem[-1])