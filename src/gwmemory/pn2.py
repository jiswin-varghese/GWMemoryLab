"""
pn2.py
======

Analysis-oriented 0PN Post-Newtonian inspiral solver.
"""

from __future__ import annotations

import numpy as np

from .constants import C, G, PI

MAX_STEPS = 10_000_000


class Inspiral:
    """
    Lightweight 0PN inspiral solver for parameter sweeps and analytical checks.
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
        mc_factor = (G * self.binary.chirp_mass_si / (C**3)) ** (5.0 / 3.0)
        return (96.0 / 5.0) * (PI ** (8.0 / 3.0)) * mc_factor

    def dfdt(self, f: float | np.ndarray) -> float | np.ndarray:
        """0PN frequency derivative df/dt (Hz/s)."""
        coeff = self._chirp_coefficient()
        val = coeff * (np.asarray(f, dtype=float) ** (11.0 / 3.0))
        return float(val) if np.ndim(f) == 0 else val

    def evolve_fixed(self, duration: float) -> tuple[np.ndarray, np.ndarray]:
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

    def evolve(self) -> tuple[np.ndarray, np.ndarray]:
        """RK4 evolution from f0 until reaching the binary's ISCO frequency."""
        f_isco = float(self.binary.isco_frequency)
        if self.f0 >= f_isco:
            raise ValueError("Initial frequency f0 must be less than f_isco.")

        time = [0.0]
        frequency = [self.f0]
        step_count = 0

        while frequency[-1] < f_isco:
            step_count += 1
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

    @property
    def merger_time(self) -> float:
        """Numerical inspiral duration to f_ISCO via RK4 (s)."""
        t, _ = self.evolve()
        return float(t[-1])

    def analytical_merger_time(self) -> float:
        """Exact closed-form 0PN inspiral time from f0 to f_ISCO (s)."""
        k_coeff = self._chirp_coefficient()
        f_isco = float(self.binary.isco_frequency)
        return (3.0 / (8.0 * k_coeff)) * (self.f0 ** (-8.0 / 3.0) - f_isco ** (-8.0 / 3.0))

    def analytical_frequency(self, time: np.ndarray | float) -> np.ndarray | float:
        """Exact closed-form 0PN frequency f(t) at elapsed time(s) ``time`` (s)."""
        k_coeff = self._chirp_coefficient()
        t_arr = np.asarray(time, dtype=float)
        base = self.f0 ** (-8.0 / 3.0) - (8.0 / 3.0) * k_coeff * t_arr
        if np.any(base <= 0.0):
            raise ValueError("Requested time reaches or exceeds the 0PN coalescence singularity.")
        f_exact = base ** (-3.0 / 8.0)
        return float(f_exact) if np.ndim(time) == 0 else f_exact
