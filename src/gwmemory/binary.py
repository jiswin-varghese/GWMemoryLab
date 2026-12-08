"""
binary.py
=========

Representation of a compact binary system.

All user inputs are specified in solar masses and converted internally to SI units.
"""

from __future__ import annotations

from dataclasses import dataclass

from .constants import C, G, M_SUN, PI


@dataclass
class BinarySystem:
    """
    Representation of a non-spinning, quasi-circular compact binary system.

    Parameters
    ----------
    m1 : float
        Primary mass in solar masses.
    m2 : float
        Secondary mass in solar masses.
    """

    m1: float
    m2: float

    def __post_init__(self) -> None:
        if self.m1 <= 0:
            raise ValueError("m1 must be positive.")
        if self.m2 <= 0:
            raise ValueError("m2 must be positive.")

    @property
    def total_mass(self) -> float:
        """Total binary mass M = m1 + m2 (solar masses)."""
        return float(self.m1 + self.m2)

    @property
    def mass_ratio(self) -> float:
        """Asymmetric mass ratio q = min(m1, m2) / max(m1, m2) in (0, 1]."""
        return float(min(self.m1, self.m2) / max(self.m1, self.m2))

    @property
    def chirp_mass(self) -> float:
        """Chirp mass Mc = (m1 * m2)^(3/5) / (m1 + m2)^(1/5) (solar masses)."""
        return float(((self.m1 * self.m2) ** (3.0 / 5.0)) / ((self.m1 + self.m2) ** (1.0 / 5.0)))

    @property
    def eta(self) -> float:
        """Symmetric mass ratio eta = m1 * m2 / M^2 in (0, 0.25]."""
        return float((self.m1 * self.m2) / (self.total_mass**2))

    @property
    def m1_si(self) -> float:
        return float(self.m1 * M_SUN)

    @property
    def m2_si(self) -> float:
        return float(self.m2 * M_SUN)

    @property
    def total_mass_si(self) -> float:
        return float(self.total_mass * M_SUN)

    @property
    def chirp_mass_si(self) -> float:
        return float(self.chirp_mass * M_SUN)

    @property
    def reduced_mass(self) -> float:
        return float((self.m1 * self.m2) / self.total_mass)

    @property
    def reduced_mass_si(self) -> float:
        return float((self.m1_si * self.m2_si) / self.total_mass_si)

    @property
    def isco_frequency(self) -> float:
        """Schwarzschild ISCO gravitational-wave frequency f_ISCO (Hz)."""
        return float((C**3) / (PI * (6.0**1.5) * G * self.total_mass_si))

    @property
    def f_isco(self) -> float:
        """Alias for ``isco_frequency`` (Hz)."""
        return self.isco_frequency

    @staticmethod
    def analytical_peak_mass(f0: float) -> float:
        """
        Exact 0PN total mass M_peak (in solar masses) that maximizes in-band
        inspiral radiated energy and memory for a lower cutoff frequency f0 (Hz):

            M_peak(f0) = c^3 / (10^(3/2) * pi * G * f0 * M_SUN).
        """
        if f0 <= 0:
            raise ValueError("f0 must be strictly positive.")
        m_peak_si = (C**3) / ((10.0**1.5) * PI * G * float(f0))
        return float(m_peak_si / M_SUN)
