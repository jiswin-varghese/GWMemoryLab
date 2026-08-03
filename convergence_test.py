import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

binary = BinarySystem(30, 30)

time_steps = [
    1e-3,
    5e-4,
    1e-4,
    5e-5,
]

results = []

print("=" * 70)
print(f"{'dt (s)':>12} {'Memory':>18} {'Time(s)':>12} {'Steps':>12}")
print("=" * 70)

for dt in time_steps:

    solver = Inspiral(binary, f0=20.0, dt=dt)

    t, f = solver.evolve_to_merger()

    flux = EnergyFlux(binary, f)

    energy = flux.radiated_energy(t)

    memory = Memory(energy)

    h = memory.strain()[-1]

    results.append(h)

    print(
        f"{dt:12.1e}"
        f"{h:18.6e}"
        f"{t[-1]:12.4f}"
        f"{len(t):12d}"
    )

print("=" * 70)

reference = results[-1]

print("\nRelative Errors")

for dt, h in zip(time_steps, results):

    error = abs(h - reference) / reference

    print(
        f"dt = {dt:8.1e}    "
        f"Relative Error = {error:.3e}"
    )