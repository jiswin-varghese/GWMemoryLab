"""
convergence_test.py
===================

Validate RK4 numerical integration against exact closed-form 0PN analytical
solutions for inspiral duration and inclination-averaged nonlinear memory.
"""

import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.constants import C, G, PI
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import INCLINATION_AVERAGE_FACTOR, MPC, Memory
from src.gwmemory.pn import Inspiral


def analytical_0pn_memory(binary: BinarySystem, f0: float, distance_mpc: float = 400.0) -> float:
    """Exact closed-form inclination-averaged 0PN in-band memory strain."""
    x0 = (PI * G * binary.total_mass_si * f0 / (C**3)) ** (2.0 / 3.0)
    x_isco = 1.0 / 6.0
    delta_e = 0.5 * binary.eta * binary.total_mass_si * (C**2) * (x_isco - x0)
    return float(INCLINATION_AVERAGE_FACTOR * G * delta_e / ((C**4) * (distance_mpc * MPC)))


def main() -> None:
    binary = BinarySystem(30.0, 30.0)
    f0 = 20.0
    distance_mpc = 400.0

    ref_solver = Inspiral(binary, f0=f0, dt=1e-4)
    t_exact = ref_solver.analytical_merger_time()
    h_exact = analytical_0pn_memory(binary, f0=f0, distance_mpc=distance_mpc)

    time_steps = [1e-3, 5e-4, 1e-4, 5e-5]

    print("=" * 94)
    print(f"Exact Analytical Benchmarks (30 + 30 M_sun, f0 = {f0} Hz, D = {distance_mpc} Mpc):")
    print(f"  Exact Merger Time Delta_t = {t_exact:.8f} s")
    print(f"  Exact Memory <h_+^mem>    = {h_exact:.8e}")
    print("=" * 94)
    print(
        f"{'dt (s)':>10} {'h_mem (RK4)':>16} {'RelErr(h)':>13} "
        f"{'t_merg (RK4)':>14} {'RelErr(t)':>13} {'Steps':>10}"
    )
    print("-" * 94)

    for dt in time_steps:
        solver = Inspiral(binary, f0=f0, dt=dt)
        t, f = solver.evolve_to_merger()

        flux = EnergyFlux(binary, f)
        energy = flux.radiated_energy(t)
        memory = Memory(energy, distance=distance_mpc)

        h_num = memory.final_strain()
        t_num = float(t[-1])

        err_h = abs(h_num - h_exact) / h_exact
        err_t = abs(t_num - t_exact) / t_exact

        print(
            f"{dt:10.1e} {h_num:16.8e} {err_h:13.3e} "
            f"{t_num:14.6f} {err_t:13.3e} {len(t):10d}"
        )

    print("=" * 94)


if __name__ == "__main__":
    main()
