import os
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.pn import Inspiral

binary = BinarySystem(30, 30)
solver = Inspiral(binary)

t, f = solver.evolve_to_merger()
energy = EnergyFlux(binary, f)
E = energy.radiated_energy(t)

print("Initial energy :", E[0])
print("Final energy   :", E[-1])
print("Analytical E   :", energy.analytical_radiated_energy(f[0], f[-1]))

assert E[-1] > E[0]
print("Radiated energy increases.")

os.makedirs("docs/figures", exist_ok=True)
plt.figure(figsize=(8, 5))
plt.plot(t, E)
plt.xlabel("Time (s)")
plt.ylabel("Radiated Energy (J)")
plt.title("Cumulative Radiated Energy")
plt.grid(True)
plt.tight_layout()
plt.savefig("docs/figures/radiated_energy.png", dpi=300)
print("Graph saved as docs/figures/radiated_energy.png")
