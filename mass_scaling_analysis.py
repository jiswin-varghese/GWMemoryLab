"""
mass_scaling_analysis.py

Mass scaling analysis for Christodoulou gravitational-wave memory.
"""

import numpy as np
import pandas as pd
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

distance = 400        # Mpc
f0 = 20.0             # Hz

masses = np.arange(20, 201, 10)

memory_values = []
energy_values = []
time_values = []

print("=" * 65)
print("Mass Scaling Analysis")
print("=" * 65)

for M in masses:

    binary = BinarySystem(M/2, M/2)

    inspiral = Inspiral(binary, f0=f0)

    time, frequency = inspiral.evolve_to_merger()

    flux = EnergyFlux(binary, frequency)

    energy = flux.radiated_energy(time)

    memory = Memory(energy, distance)

    final_memory = memory.strain()[-1]

    merger_time = time[-1]

    final_energy = energy[-1]

    memory_values.append(final_memory)
    energy_values.append(final_energy)
    time_values.append(merger_time)

    print(
        f"M = {M:3d} Msun   "
        f"Memory = {final_memory:.6e}   "
        f"Energy = {final_energy:.6e}   "
        f"Time = {merger_time:.4f} s"
    )

# -------------------------------------------------------
# Save CSV
# -------------------------------------------------------

df = pd.DataFrame({
    "Mass_Msun": masses,
    "Merger_Time_s": time_values,
    "Radiated_Energy_J": energy_values,
    "Memory_Strain": memory_values
})

df.to_csv("figures/mass_scaling_analysis.csv", index=False)

# -------------------------------------------------------
# Figure 8a
# Memory vs Mass
# -------------------------------------------------------

plt.figure(figsize=(7,5))

plt.plot(
    masses,
    memory_values,
    "o-",
    linewidth=2,
    markersize=7,
    label="Simulation"
)

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Final Memory Strain")
plt.title("Christodoulou Memory vs Total Mass")
plt.legend()

plt.tight_layout()
plt.savefig("figures/memory_vs_total_mass.png", dpi=300)

# -------------------------------------------------------
# Figure 8b
# Energy vs Mass
# -------------------------------------------------------

plt.figure(figsize=(7,5))

plt.plot(
    masses,
    energy_values,
    "s-",
    linewidth=2,
    markersize=6,
    label="Radiated Energy"
)

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Radiated Energy (J)")
plt.title("Radiated Energy vs Total Mass")
plt.legend()

plt.tight_layout()
plt.savefig("figures/energy_vs_total_mass.png", dpi=300)

# -------------------------------------------------------
# Figure 8c
# Merger Time vs Mass
# -------------------------------------------------------

plt.figure(figsize=(7,5))

plt.plot(
    masses,
    time_values,
    "^-",
    linewidth=2,
    markersize=6,
    label="Merger Time"
)

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Merger Time (s)")
plt.title("Merger Time vs Total Mass")
plt.legend()

plt.tight_layout()
plt.savefig("Figures/merger_time_vs_total_mass.png", dpi=300)

plt.show()

print("\nFinished.")
print("CSV saved to results/mass_scaling_analysis.csv")
print("Figures saved in results/")