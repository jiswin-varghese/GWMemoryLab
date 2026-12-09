import os
import matplotlib.pyplot as plt
import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style
from src.gwmemory.pn2 import Inspiral

set_style()
os.makedirs("figures", exist_ok=True)

mass_values = np.arange(20, 401, 10)
f0_values = [10, 12, 15, 18, 20, 22, 25, 28, 30, 32, 35, 38, 40]
cmap = plt.cm.viridis(np.linspace(0.12, 0.9, len(f0_values)))

plt.figure(figsize=(8, 6))

for f0, color in zip(f0_values, cmap):
    memories = []
    for m_tot in mass_values:
        binary = BinarySystem(m1=0.5 * m_tot, m2=0.5 * m_tot)
        if f0 >= binary.isco_frequency:
            memories.append(np.nan)
            continue

        inspiral = Inspiral(binary, f0=f0, dt=1e-4)
        t, freq = inspiral.evolve()
        egw = EnergyFlux(binary, freq).radiated_energy(t)
        mem = Memory(egw, distance=400.0)
        memories.append(mem.final_strain())

    memories_arr = np.asarray(memories, dtype=float)
    plt.plot(
        mass_values,
        memories_arr,
        "-o",
        linewidth=1.8,
        markersize=4,
        color=color,
        label=rf"$f_0={f0}\,\mathrm{{Hz}}$",
    )

    valid_idx = np.where(np.isfinite(memories_arr))[0]
    if valid_idx.size > 0:
        best_i = valid_idx[int(np.argmax(memories_arr[valid_idx]))]
        print(
            f"f0 = {f0:2d} Hz : "
            f"Peak Memory = {memories_arr[best_i]:.3e} "
            f"at M = {mass_values[best_i]} M_sun"
        )

plt.xlabel(r"Total Mass $M$ ($M_\odot$)")
plt.ylabel(r"Final Memory Strain $\langle h_+^{\mathrm{mem}} \rangle_{\mathrm{ISCO}}$")
plt.title(r"In-Band Memory vs. Total Mass Across Detector Cutoffs ($D = 400\,\mathrm{Mpc}$)")
plt.legend(fontsize=8, ncol=2)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("figures/detector_cutoff_effect2long.png", dpi=300, bbox_inches="tight")
plt.show()
