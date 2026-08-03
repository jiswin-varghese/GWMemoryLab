import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style

set_style()

masses = np.arange(20, 201, 10)
memory_final = []

for M in masses:

    binary = BinarySystem(M/2, M/2)

    inspiral = Inspiral(binary)

    time, frequency = inspiral.evolve_to_merger()

    energy = EnergyFlux(binary, frequency).radiated_energy(time)

    memory = Memory(energy).strain()

    memory_final.append(memory[-1])

plt.figure(figsize=(8,5))

plt.plot(
    masses,
    memory_final,
    "o-",
    linewidth=2,
    markersize=6,
    label="Simulation"
)

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Final Memory Strain")
plt.title("Christodoulou Memory vs Total Binary Mass")

plt.grid(True)

plt.legend()

plt.tight_layout()

plt.savefig(
    "figures/memory_vs_total_mass.png",
    dpi=300
)

plt.show()