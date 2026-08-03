import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style

set_style()

# Equal-mass 60 Msun binary
binary = BinarySystem(30, 30)

frequencies = np.arange(10, 71, 5)

memory_final = []

print("=" * 55)
print(" Initial Frequency Study")
print("=" * 55)

for f0 in frequencies:

    inspiral = Inspiral(binary, f0=f0)

    time, frequency = inspiral.evolve_to_merger()

    energy = EnergyFlux(binary, frequency).radiated_energy(time)

    memory = Memory(energy).strain()

    memory_final.append(memory[-1])

    print(
        f"f0 = {f0:2d} Hz   "
        f"Memory = {memory[-1]:.6e}"
    )

plt.figure(figsize=(8,5))

plt.plot(
    frequencies,
    memory_final,
    "o-",
    linewidth=2,
    markersize=6,
    label="Simulation"
)

plt.xlabel("Initial Frequency (Hz)")
plt.ylabel("Final Memory Strain")
plt.title("Christodoulou Memory vs Initial Frequency")

plt.grid(True)
plt.legend()

plt.tight_layout()

plt.savefig(
    "figures/memory_vs_initial_frequency.png",
    dpi=300
)

plt.show()