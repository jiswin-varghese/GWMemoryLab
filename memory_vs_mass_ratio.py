import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style

set_style()

q_values = np.linspace(0.1, 1.0, 100)

memory_final = []

TOTAL_MASS = 60.0  # Solar masses

for q in q_values:

    m1 = TOTAL_MASS / (1 + q)
    m2 = q * m1

    binary = BinarySystem(m1, m2)

    inspiral = Inspiral(binary)

    time, frequency = inspiral.evolve_to_merger()

    energy = EnergyFlux(binary, frequency).radiated_energy(time)

    memory = Memory(energy).strain()

    memory_final.append(memory[-1])

plt.figure(figsize=(8,5))

plt.plot(
    q_values,
    memory_final,
    "o-",
    linewidth=2,
    markersize=6,
    label="Simulation"
)

plt.xlabel("Mass Ratio (q)")
plt.ylabel("Final Memory Strain")
plt.title("Christodoulou Memory vs Mass Ratio")

plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    "figures/memory_vs_mass_ratio.png",
    dpi=300
)

plt.show()