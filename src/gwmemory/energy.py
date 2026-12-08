"""
energy.py
=========

Leading-order (0PN) gravitational-wave energy flux and cumulative radiated energy.
"""

from __future__ import annotations

import numpy as np

from .constants import C, G, PI


class EnergyFlux:
    """
    Evaluate the leading-order quadrupole gravitational-wave luminosity and
    cumulative radiated energy for a compact binary system.

    Parameters
    ----------
    binary : BinarySystem
        Compact binary system providing ``eta``, ``total_mass_si``, and ``f_isco``.
    frequency : array_like
        Gravitational-wave frequency array (Hz).
    """

    def __init__(self, binary, frequency: np.ndarray) -> None:
        freq_arr = np.asarray(frequency, dtype=float)
        if freq_arr.ndim != 1 or freq_arr.size < 2:
            raise ValueError("frequency must be a 1D array with at least two samples.")
        if np.any(freq_arr <= 0):
            raise ValueError("frequency values must be strictly positive.")

        self.binary = binary
        self.frequency = freq_arr

    def pn_parameter_x(self, frequency: np.ndarray | float | None = None) -> np.ndarray | float:
        """Dimensionless leading-order PN parameter x = (pi * G * M * f / c^3)^(2/3)."""
        freq = self.frequency if frequency is None else frequency
        m_total = self.binary.total_mass_si
        x_val = (PI * G * m_total * np.asarray(freq, dtype=float) / (C**3)) ** (2.0 / 3.0)
        return float(x_val) if np.ndim(freq) == 0 else x_val

    def flux(self) -> np.ndarray:
        """
        Compute instantaneous 0PN quadrupole GW luminosity dE/dt (in W = J/s):

            dE/dt = (32 / 5) * (c^5 / G) * eta^2 * x^5.
        """
        eta = float(self.binary.eta)
        x = self.pn_parameter_x(self.frequency)
        return (32.0 / 5.0) * ((C**5) / G) * (eta**2) * (x**5)

    def radiated_energy(self, time: np.ndarray) -> np.ndarray:
        """
        Compute cumulative radiated energy Delta E(t) (in J) via trapezoidal
        integration of the instantaneous luminosity dE/dt over time.
        """
        time_arr = np.asarray(time, dtype=float)
        if time_arr.ndim != 1 or time_arr.size != self.frequency.size:
            raise ValueError("time and frequency must be 1D arrays of the same length.")

        luminosity = self.flux()
        energy = np.zeros_like(time_arr, dtype=float)
        dt = np.diff(time_arr)
        if np.any(dt < 0):
            raise ValueError("time must be non-decreasing.")

        energy[1:] = np.cumsum(0.5 * (luminosity[1:] + luminosity[:-1]) * dt)
        return energy

    def analytical_radiated_energy(
        self, f_start: float, f_end: float | None = None
    ) -> float:
        """
        Exact closed-form 0PN radiated energy between ``f_start`` and ``f_end``
        (defaults to ``binary.f_isco``):

            Delta E = (1 / 2) * eta * M * c^2 * (x_end - x_start).
        """
        if f_start <= 0:
            raise ValueError("f_start must be strictly positive.")
        upper_f = float(self.binary.f_isco) if f_end is None else float(f_end)
        if upper_f <= 0:
            raise ValueError("f_end must be strictly positive.")

        eta = float(self.binary.eta)
        m_total = float(self.binary.total_mass_si)
        x_start = float(self.pn_parameter_x(f_start))
        x_end = float(self.pn_parameter_x(upper_f))
        return 0.5 * eta * m_total * (C**2) * (x_end - x_start)
