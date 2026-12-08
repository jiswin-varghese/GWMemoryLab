"""
peak_mass_scaling.py
====================

Compare numerically determined peak memory total mass M_peak(f0) against the
exact closed-form 0PN analytical prediction M_peak = c^3 / (10^(3/2) * pi * G * f0).
"""

import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.constants import C, G, M_SUN, PI
from src.gwmemory.plotstyle import set_style

set_style()

# Detector low-frequency cutoffs (Hz)
f0 = np.array([10.0, 15.0, 20.0, 25.0, 30.0, 35.0, 40.0], dtype=float)

# Fine-grid numerical maximization of exact/simulated in-band memory over M in [5, 300] M_sun
m_grid = np.linspace(5.0, 300.0, 2951)  # 0.1 M_sun resolution
m_peak_num = np.zeros_like(f0)

for idx, f_low in enumerate(f0):
    x0 = (PI * G * (m_grid * M_SUN) * f_low / (C**3)) ** (2.0 / 3.0)
    # In-band energy proportional to M * (1/6 - x0) for f_low < f_ISCO
    in_band_factor = np.where(x0 < 1.0 / 6.0, m_grid * (1.0 / 6.0 - x0), 0.0)
    m_peak_num[idx] = m_grid[np.argmax(in_band_factor)]

# Exact closed-form analytical curve
f_dense = np.linspace(9.0, 42.0, 300)
m_peak_exact_dense = np.array([BinarySystem.analytical_peak_mass(freq) for freq in f_dense])
m_peak_exact_pts = np.array([BinarySystem.analytical_peak_mass(freq) for freq in f0])

# Power-law fit M_peak = A / f0
inv_f = 1.0 / f0
A_fit = float(np.sum(inv_f * m_peak_num) / np.sum(inv_f**2))
A_exact = float((C**3) / ((10.0**1.5) * PI * G * M_SUN))

ss_res = float(np.sum((m_peak_num - A_fit / f0) ** 2))
ss_tot = float(np.sum((m_peak_num - np.mean(m_peak_num)) ** 2))
r2 = 1.0 - ss_res / ss_tot

print("=" * 64)
print("Peak Total Mass Scaling: Numerical Grid vs. Analytical 0PN")
print("=" * 64)
print(f"Fitted Coefficient A_fit   = {A_fit:.2f} M_sun * Hz (R^2 = {r2:.6f})")
print(f"Exact Analytical A_exact   = {A_exact:.2f} M_sun * Hz")
print("-" * 64)
print(f"{'f0 (Hz)':>10} {'M_peak (num)':>16} {'M_peak (exact)':>16} {'Diff (M_sun)':>14}")
for freq, m_num, m_ex in zip(f0, m_peak_num, m_peak_exact_pts):
    print(f"{freq:10.1f} {m_num:16.2f} {m_ex:16.2f} {abs(m_num - m_ex):14.3f}")
print("=" * 64)

plt.figure(figsize=(7, 5))
plt.scatter(f0, m_peak_num, s=65, zorder=3, label="Numerical Grid Peak")
plt.plot(
    f_dense,
    m_peak_exact_dense,
    linewidth=2,
    label=rf"Analytical 0PN: $M_{{\mathrm{{peak}}}} = {A_exact:.1f}/f_0$",
)
plt.xlabel(r"Low-Frequency Cutoff $f_0$ (Hz)")
plt.ylabel(r"Optimal Total Mass $M_{\mathrm{peak}}$ ($M_\odot$)")
plt.title("Optimal Binary Total Mass vs. Detector Low-Frequency Cutoff")
plt.legend()
plt.tight_layout()
plt.savefig("results/peak_mass_scaling2.png", dpi=300, bbox_inches="tight")
