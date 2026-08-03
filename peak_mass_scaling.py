import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.plotstyle import set_style

set_style()

# -------------------------------------------------------
# Data from detector_cutoff_study.py
# -------------------------------------------------------

f0 = np.array([10, 15, 20, 25, 30, 35, 40], dtype=float)

Mpeak = np.array([200, 135, 100, 80, 65, 60, 50], dtype=float)

# -------------------------------------------------------
# Fit M = A/f
# -------------------------------------------------------

invf = 1.0 / f0

A = np.sum(invf * Mpeak) / np.sum(invf**2)

Mfit = A / f0

# -------------------------------------------------------
# R²
# -------------------------------------------------------

ss_res = np.sum((Mpeak - Mfit)**2)
ss_tot = np.sum((Mpeak - np.mean(Mpeak))**2)

R2 = 1 - ss_res / ss_tot

print("="*55)
print("Peak Mass Scaling")
print("="*55)
print(f"A  = {A:.2f}")
print(f"R² = {R2:.6f}")

# -------------------------------------------------------
# Plot
# -------------------------------------------------------

plt.figure(figsize=(7,5))

plt.scatter(
    f0,
    Mpeak,
    s=60,
    label="Simulation"
)

plt.plot(
    f0,
    Mfit,
    linewidth=2,
    label=rf"Fit: $M_{{peak}}={A:.0f}/f_0$"
)

plt.xlabel("Initial Frequency (Hz)")
plt.ylabel(r"Peak Total Mass ($M_\odot$)")

plt.title("Scaling of Optimal Mass with Detector Cutoff")

plt.legend()

plt.tight_layout()

plt.savefig(
    "results/peak_mass_scaling2.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()