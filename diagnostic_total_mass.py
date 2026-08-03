import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

q = 1.0
f0 = 20.0
distance = 400

total_masses = np.arange(20, 201, 10)

print("=" * 95)
print(
    f"{'Mass':>6} "
    f"{'ISCO(Hz)':>10} "
    f"{'Time(s)':>10} "
    f"{'Energy(J)':>15} "
    f"{'Memory':>15}"
)
print("=" * 95)

for M in total_masses:

    m1 = M / (1 + q)
    m2 = M - m1

    binary = BinarySystem(m1, m2)

    solver = Inspiral(binary, f0=f0)

    t, f = solver.evolve_to_merger()

    flux = EnergyFlux(binary, f)

    energy = flux.radiated_energy(t)

    memory = Memory(energy, distance)

    print(
        f"{M:6.1f} "
        f"{binary.isco_frequency:10.2f} "
        f"{t[-1]:10.4f} "
        f"{energy[-1]:15.6e} "
        f"{memory.strain()[-1]:15.6e}"
    )

print("=" * 95)