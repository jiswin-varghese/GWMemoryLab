import os
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style
from src.gwmemory.pn import Inspiral

set_style()
os.makedirs("figures", exist_ok=True)

binary = BinarySystem(30.0, 30.0)
solver = Inspiral(binary, f0=20.0, dt=1e-4)
time, frequency = solver.evolve_to_merger()

energy = EnergyFlux(binary, frequency)
radiated_energy = energy.radiated_energy(time)

memory = Memory(radiated_energy, distance=400.0)
h_mem = memory.strain()

plt.figure(figsize=(8, 5))
plt.plot(time, h_mem, linewidth=2, label=r"Inclination-Averaged Memory $\langle h_+^{\mathrm{mem}} \rangle$")
plt.xlabel("Time (s)")
plt.ylabel(r"Memory Strain $\langle h_+^{\mathrm{mem}} \rangle$")
plt.title(r"Inspiral Memory Buildup ($30+30\,M_\odot$, $D=400\,\mathrm{Mpc}$, $f_0=20\,\mathrm{Hz}$)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("figures/memory_growth.png", dpi=300, bbox_inches="tight")
plt.show()

print(f"Final Memory = {h_mem[-1]:.6e}")
