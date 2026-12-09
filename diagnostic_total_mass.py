import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.pn import Inspiral

q = 1.0
f0 = 20.0
distance = 400.0
total_masses = np.arange(20, 201, 10)

print("=" * 106)
print(
    f"{'Mass':>6} {'ISCO(Hz)':>10} {'t_num(s)':>10} {'t_ana(s)':>10} "
    f"{'Energy(J)':>15} {'Memory':>15}"
)
print("=" * 106)

for m_tot in total_masses:
    m1 = m_tot / (1.0 + q)
    m2 = m_tot - m1
    binary = BinarySystem(m1, m2)
    if f0 >= binary.isco_frequency:
        print(f"{m_tot:6.1f} {binary.isco_frequency:10.2f} {'f0 >= f_ISCO':>54}")
        continue

    solver = Inspiral(binary, f0=f0, dt=1e-4)
    t, f = solver.evolve_to_merger()
    flux = EnergyFlux(binary, f)
    energy = flux.radiated_energy(t)
    memory = Memory(energy, distance=distance)

    print(
        f"{m_tot:6.1f} {binary.isco_frequency:10.2f} {t[-1]:10.4f} "
        f"{solver.analytical_merger_time():10.4f} {energy[-1]:15.6e} {memory.final_strain():15.6e}"
    )

print("=" * 106)
