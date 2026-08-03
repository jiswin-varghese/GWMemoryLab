from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral

import matplotlib.pyplot as plt
import numpy as np

# Binary system
binary = BinarySystem(30, 30)

# PN solver
solver = Inspiral(binary, f0=20.0, dt=1e-4)

# Numerical RK4 solution
time, frequency_rk4 = solver.evolve_rk4(0.2)

# Analytical solution
frequency_exact = solver.analytical_frequency(time)

# Errors
error = np.abs(frequency_rk4 - frequency_exact)

print("=" * 60)
print("RK4 VALIDATION")
print("=" * 60)
print(f"Maximum Error : {np.max(error):.6e} Hz")
print(f"Mean Error    : {np.mean(error):.6e} Hz")
print("=" * 60)

# Plot
plt.figure(figsize=(8,5))

plt.plot(
    time,
    frequency_exact,
    "k--",
    linewidth=2,
    label="Analytical"
)

plt.plot(
    time,
    frequency_rk4,
    "r",
    linewidth=1.8,
    label="RK4"
)

plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.title("RK4 Validation Against Analytical PN Solution")

plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig(
    "results/rk4_validation.png",
    dpi=300
)

plt.show()