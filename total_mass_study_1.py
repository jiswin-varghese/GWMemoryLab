import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#from scipy.optimize import curve_fit

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

# -------------------------------------------------
# Simulation settings
# -------------------------------------------------

q = 1.0
f0 = 20.0
distance = 400.0      # Mpc

total_masses = np.arange(20, 201, 10)

memory_values = []

print("\nRunning Total Mass Study...\n")

# -------------------------------------------------
# Main loop
# -------------------------------------------------

for M in total_masses:

    m1 = M / (1 + q)
    m2 = M - m1

    binary = BinarySystem(m1, m2)

    solver = Inspiral(binary, f0=f0)

    t, f = solver.evolve_to_merger()

    flux = EnergyFlux(binary, f)

    energy = flux.radiated_energy(t)

    memory = Memory(energy, distance=distance)

    h = memory.strain()

    memory_values.append(h[-1])

    print(
        f"M = {M:5.1f} Msun   "
        f"Memory = {h[-1]:.6e}"
    )

# -------------------------------------------------
# Convert to arrays
# -------------------------------------------------

total_masses = np.array(total_masses)
memory_values = np.array(memory_values)

# -------------------------------------------------
# Power-law fit
# -------------------------------------------------

# -------------------------------------------------
# Power-law fit using NumPy
# -------------------------------------------------

logM = np.log(total_masses)
logH = np.log(memory_values)

beta, logA = np.polyfit(logM, logH, 1)

A = np.exp(logA)

fit = A * total_masses**beta

ss_res = np.sum((memory_values - fit)**2)
ss_tot = np.sum((memory_values - np.mean(memory_values))**2)

r2 = 1 - ss_res / ss_tot

print("\n-----------------------------------")
print("Power-law Fit")
print("-----------------------------------")
print(f"A     = {A:.6e}")
print(f"beta  = {beta:.6f}")
print(f"R²    = {r2:.8f}")
# -------------------------------------------------
# Save CSV
# -------------------------------------------------

summary = pd.DataFrame({
    "Total Mass (Msun)": total_masses,
    "Memory": memory_values
})

summary.to_csv(
    "results/total_mass_dependence_1.csv",
    index=False
)

# -------------------------------------------------
# Save fit report
# -------------------------------------------------

with open("results/total_mass_fit_1.txt", "w") as f:

    f.write("Memory vs Total Mass\n\n")

    f.write(f"A     = {A:.10e}\n")
    f.write(f"beta  = {beta:.10f}\n")
    f.write(f"R2    = {r2:.10f}\n")

# -------------------------------------------------
# Plot
# -------------------------------------------------

plt.figure(figsize=(7,5))

plt.plot(
    total_masses,
    memory_values,
    "o",
    label="Simulation"
)

plt.plot(
    total_masses,
    fit,
    linewidth=2,
    label=f"Fit: M^{beta:.3f}"
)

plt.xlabel("Total Mass ($M_\\odot$)")
plt.ylabel("Final Memory Strain")

plt.title("Memory vs Total Mass")

plt.grid(True)

plt.legend()

plt.tight_layout()

plt.savefig(
    "results/total_mass_plot.png",
    dpi=300
)

plt.savefig(
    "results/total_mass_plot.pdf"
)

plt.show()

print("\nResults saved in results/")