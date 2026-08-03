"""
memory_parameter_space.py

Parameter-space map of Christodoulou GW memory.
"""

import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style

set_style()

# ----------------------------------------------------
# Parameter grid
# ----------------------------------------------------

masses = np.arange(20, 201, 10)
q_values = np.linspace(0.1, 1.0, 20)

memory_grid = np.zeros((len(q_values), len(masses)))

print("=" * 60)
print("Generating Memory Parameter Space")
print("=" * 60)

for i, q in enumerate(q_values):

    for j, M in enumerate(masses):

        m1 = M / (1 + q)
        m2 = q * m1

        binary = BinarySystem(m1, m2)

        inspiral = Inspiral(binary)

        t, f = inspiral.evolve_to_merger()

        energy = EnergyFlux(binary, f).radiated_energy(t)

        h_mem = Memory(energy).strain()

        memory_grid[i, j] = h_mem[-1]

# ----------------------------------------------------
# Plot
# ----------------------------------------------------

plt.figure(figsize=(9,6))

pcm = plt.pcolormesh(
    masses,
    q_values,
    memory_grid,
    shading="auto"
)

cbar = plt.colorbar(pcm)
cbar.set_label("Final Memory Strain")

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Mass Ratio (q)")
plt.title("Parameter Space of Christodoulou GW Memory")

plt.tight_layout()

plt.savefig(
    "figures/memory_parameter_space.png",
    dpi=300
)

plt.show()

print("Figure saved to figures/memory_parameter_space.png")
plt.figure(figsize=(9,6))

contour = plt.contourf(
    masses,
    q_values,
    memory_grid,
    levels=25,
    cmap="viridis"
)
cbar.set_label("Final Memory Strain")

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Mass Ratio (q)")
plt.title("Parameter Space of Christodoulou GW Memory")
plt.colorbar(contour, label="Final Memory Strain")
print("figure 2")
plt.savefig("figures/memory_parameter_space2.png", dpi=300)