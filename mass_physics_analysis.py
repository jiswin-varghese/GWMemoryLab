"""
mass_physics_analysis.py

Physical origin of the mass dependence of
Christodoulou gravitational-wave memory.
"""

import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style

set_style()

# -------------------------------------------------------
# Parameters
# -------------------------------------------------------

distance = 400      # Mpc
f0 = 20.0           # Hz

masses = np.arange(20, 201, 10)

isco = []
times = []
energies = []
memories = []

print("="*75)
print("Mass Physics Analysis")
print("="*75)

for M in masses:

    binary = BinarySystem(M/2, M/2)

    inspiral = Inspiral(binary, f0=f0)

    time, frequency = inspiral.evolve_to_merger()

    energy = EnergyFlux(binary, frequency).radiated_energy(time)

    memory = Memory(energy, distance).strain()

    isco.append(binary.isco_frequency)
    times.append(time[-1])
    energies.append(energy[-1])
    memories.append(memory[-1])

    print(
        f"M={M:3d}  "
        f"ISCO={binary.isco_frequency:7.2f} Hz  "
        f"Time={time[-1]:7.4f} s  "
        f"Energy={energy[-1]:.3e} J  "
        f"Memory={memory[-1]:.3e}"
    )

# =======================================================
# Plot
# =======================================================

fig, ax = plt.subplots(2, 2, figsize=(12, 9))

# -------------------------------------------------------
# (a)
# -------------------------------------------------------

ax[0,0].plot(masses, isco, "o-", linewidth=2)

ax[0,0].set_title("(a) ISCO Frequency")
ax[0,0].set_xlabel(r"Total Mass ($M_\odot$)")
ax[0,0].set_ylabel("ISCO Frequency (Hz)")
ax[0,0].grid(True)

# -------------------------------------------------------
# (b)
# -------------------------------------------------------

ax[0,1].plot(masses, times, "s-", linewidth=2)

ax[0,1].set_title("(b) Inspiral Duration")
ax[0,1].set_xlabel(r"Total Mass ($M_\odot$)")
ax[0,1].set_ylabel("Time (s)")
ax[0,1].grid(True)

# -------------------------------------------------------
# (c)
# -------------------------------------------------------

ax[1,0].plot(masses, energies, "^-", linewidth=2)

ax[1,0].set_title("(c) Radiated Energy")
ax[1,0].set_xlabel(r"Total Mass ($M_\odot$)")
ax[1,0].set_ylabel("Energy (J)")
ax[1,0].grid(True)

# -------------------------------------------------------
# (d)
# -------------------------------------------------------

ax[1,1].plot(masses, memories, "D-", linewidth=2)

ax[1,1].set_title("(d) Christodoulou Memory")
ax[1,1].set_xlabel(r"Total Mass ($M_\odot$)")
ax[1,1].set_ylabel("Memory Strain")
ax[1,1].grid(True)

plt.tight_layout()

plt.savefig(
    "figures/mass_physics_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nFigure saved as:")
print("results/mass_physics_analysis.png")