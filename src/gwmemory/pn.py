"""
pn.py
=====

Leading-order (0PN) Post-Newtonian inspiral evolution for compact binary systems.

This module implements the Newtonian/quadrupole (0PN) gravitational-wave
frequency evolution for non-spinning, quasi-circular binaries, terminating
at the Schwarzschild innermost stable circular orbit (ISCO).

Implemented equations
---------------------
df/dt = (96/5) * pi^(8/3) * (G * Mc / c^3)^(5/3) * f^(11/3)

where Mc is the chirp mass.

Assumptions
-----------
- Quasi-circular orbit
- Non-spinning compact binary
- Leading-order (0PN) quadrupole approximation
- Inspiral only (terminated at Schwarzschild ISCO)

References
----------
Peters & Mathews (1963), Phys. Rev. 131, 435
Maggiore, M. (2007), Gravitational Waves, Vol. 1
Blanchet, L. (2014), Living Rev. Relativ. 17, 2
"""

from __future__ import annotations

import numpy as np

from .constants import C, G, PI

MAX_STEPS = 10_000_000


class Inspiral:
    """
    Numerical and analytical 0PN inspiral solver for a compact binary system.

    Parameters
    ----------
    binary : BinarySystem
        Binary system object providing ``chirp_mass_si`` and ``isco_frequency``.
    f0 : float, optional
        Initial gravitational-wave frequency (Hz, default: 20.0).
    dt : float, optional
        Integration time step (s, default: 1e-4).
    """

    def __init__(self, binary, f0: float = 20.0, dt: float = 1e-4) -> None:
        if f0 <= 0:
            raise ValueError("Initial frequency must be positive.")
        if dt <= 0:
            raise ValueError("Time step must be positive.")

        self.binary = binary
        self.f0 = float(f0)
        self.dt = float(dt)

    def _chirp_coefficient(self) -> float:
        """Return K = (96/5) * pi^(8/3) * (G * Mc / c^3)^(5/3)."""
        mc_factor = (G * self.binary.chirp_mass_si / (C**3)) ** (5.0 / 3.0)
        return (96.0 / 5.0) * (PI ** (8.0 / 3.0)) * mc_factor

    def dfdt(self, f: float | np.ndarray) -> float | np.ndarray:
        """
        Compute the 0PN frequency derivative df/dt (Hz/s):

            df/dt = K * f^(11/3).
        """
        coeff = self._chirp_coefficient()
        val = coeff * (np.asarray(f, dtype=float) ** (11.0 / 3.0))
        return float(val) if np.ndim(f) == 0 else val

    @property
    def merger_time(self) -> float:
        """Numerical inspiral duration to f_ISCO via RK4 (s)."""
        t, _ = self.evolve_to_merger()
        return float(t[-1])

    def analytical_merger_time(self) -> float:
        """
        Exact closed-form 0PN inspiral time from f0 to f_ISCO (s):

            Delta t = [3 / (8 * K)] * (f0^(-8/3) - f_isco^(-8/3)).
        """
        k_coeff = self._chirp_coefficient()
        f_isco = float(self.binary.isco_frequency)
        return (3.0 / (8.0 * k_coeff)) * (self.f0 ** (-8.0 / 3.0) - f_isco ** (-8.0 / 3.0))

    def evolve(self, duration: float) -> tuple[np.ndarray, np.ndarray]:
        """First-order Euler evolution over a fixed duration (s)."""
        nsteps = int(duration / self.dt)
        if nsteps < 2:
            raise ValueError("duration must be at least 2 * dt.")

        time = np.arange(nsteps, dtype=float) * self.dt
        frequency = np.zeros(nsteps, dtype=float)
        frequency[0] = self.f0

        for i in range(nsteps - 1):
            frequency[i + 1] = frequency[i] + float(self.dfdt(frequency[i])) * self.dt

        return time, frequency

    def evolve_rk4(self, duration: float) -> tuple[np.ndarray, np.ndarray]:
        """Fourth-order Runge-Kutta (RK4) evolution over a fixed duration (s)."""
        nsteps = int(duration / self.dt)
        if nsteps < 2:
            raise ValueError("duration must be at least 2 * dt.")

        time = np.arange(nsteps, dtype=float) * self.dt
        frequency = np.zeros(nsteps, dtype=float)
        frequency[0] = self.f0

        for i in range(nsteps - 1):
            f = frequency[i]
            k1 = float(self.dfdt(f))
            k2 = float(self.dfdt(f + 0.5 * self.dt * k1))
            k3 = float(self.dfdt(f + 0.5 * self.dt * k2))
            k4 = float(self.dfdt(f + self.dt * k3))
            frequency[i + 1] = f + (self.dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)

        return time, frequency

    def evolve_to_merger(self) -> tuple[np.ndarray, np.ndarray]:
        """RK4 evolution from f0 until reaching the binary's ISCO frequency."""
        f_isco = float(self.binary.isco_frequency)
        if self.f0 >= f_isco:
            raise ValueError("Initial frequency f0 must be less than f_isco.")

        time = [0.0]
        frequency = [self.f0]
        step_count = 0

        while frequency[-1] < f_isco:
            step_count += 1
            if step_count % 100000 == 0:
                print(
                    f"step={step_count}, "
                    f"t={time[-1]:.2f}s, "
                    f"f={frequency[-1]:.2f} Hz, "
                    f"ISCO={f_isco:.2f} Hz"
                )
            if step_count > MAX_STEPS:
                raise RuntimeError("Maximum number of integration steps exceeded.")

            t = time[-1]
            f = frequency[-1]

            k1 = float(self.dfdt(f))
            k2 = float(self.dfdt(f + 0.5 * self.dt * k1))
            k3 = float(self.dfdt(f + 0.5 * self.dt * k2))
            k4 = float(self.dfdt(f + self.dt * k3))

            f_new = f + (self.dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
            time.append(t + self.dt)
            frequency.append(f_new)

        return np.asarray(time, dtype=float), np.asarray(frequency, dtype=float)

    def analytical_frequency(self, time: np.ndarray | float) -> np.ndarray | float:
        """
        Exact closed-form 0PN frequency f(t) at elapsed time(s) ``time`` (s):

            f(t) = [f0^(-8/3) - (8/3) * K * t]^(-3/8).
        """
        k_coeff = self._chirp_coefficient()
        t_arr = np.asarray(time, dtype=float)
        base = self.f0 ** (-8.0 / 3.0) - (8.0 / 3.0) * k_coeff * t_arr
        if np.any(base <= 0.0):
            raise ValueError("Requested time reaches or exceeds the 0PN coalescence singularity.")
        f_exact = base ** (-3.0 / 8.0)
        return float(f_exact) if np.ndim(time) == 0 else f_exact
