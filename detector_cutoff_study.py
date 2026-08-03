import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn2 import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style

set_style()

# ----------------------------------------------------
# Parameters
# ----------------------------------------------------

mass_values = np.arange(20, 401, 10)

#f0_values = [10, 15, 20, 25, 30, 35, 40]

f0_values = [10, 12, 15, 18, 20, 22, 25, 28, 30, 32, 35, 38, 40]

colors = ["C0", "C1", "C2", "C3","C4","C5","C6","C7","C8","C9","C10","C11","C12","C13"]

plt.figure(figsize=(8,6))

# ----------------------------------------------------
# Loop over detector cutoffs
# ----------------------------------------------------

for f0, color in zip(f0_values,colors):

    memories = []

    for M in mass_values:

        binary = BinarySystem(
            m1=M/2,
            m2=M/2
        )
        if f0 >= binary.isco_frequency:
            memories.append(np.nan)
            continue
        inspiral = Inspiral(binary, f0=f0)

        t, freq = inspiral.evolve()
        
        energy = EnergyFlux(binary, freq)

        Egw = energy.radiated_energy(t)

        mem = Memory(Egw)

        memories.append(mem.strain()[-1])


    plt.plot(
        mass_values,
        memories,
        "-o",
        linewidth=2,
        markersize=5,
        color=color,
        label=f"$f_0={f0}$ Hz"
    )
    peak_index = np.nanargmax(memories)
    print(
    f"f0 = {f0:2d} Hz : "
    f"Peak Memory = {memories[peak_index]:.3e} "
    f"at M = {mass_values[peak_index]} Msun")
# ----------------------------------------------------

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Final Memory Strain")

plt.title("Effect of Detector Low-Frequency Cutoff")

plt.legend()

plt.tight_layout()

plt.savefig(
    "figures/detector_cutoff_effect2long.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


