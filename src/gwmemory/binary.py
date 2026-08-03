"""
binary.py
=========

Representation of a compact binary system.

This module defines the BinarySystem class, which stores the physical
properties of a compact binary consisting of two non-spinning compact
objects (e.g., black holes or neutron stars). It provides convenient
properties for commonly used mass combinations in gravitational-wave
physics.

Implemented quantities
----------------------
- Total mass
- Reduced mass
- Symmetric mass ratio
- Chirp mass
- Schwarzschild ISCO frequency

All user inputs are specified in solar masses and are internally
converted to SI units when required.

Assumptions
-----------
- Point masses
- Non-spinning compact objects
- Circular orbit
- Schwarzschild spacetime

References
----------
Peters, P. C. (1964)
Maggiore, M. Gravitational Waves, Vol. 1
Blanchet, L. (2014), Living Reviews in Relativity
"""

from dataclasses import dataclass

from .constants import G, C, PI, M_SUN


@dataclass
class BinarySystem:
    # User inputs (solar masses)
    m1: float
    m2: float
    def __post_init__(self):

        if self.m1 <= 0:
           raise ValueError("m1 must be positive.")

        if self.m2 <= 0:
           raise ValueError("m2 must be positive.")

    @property
    def total_mass(self):
        return self.m1 + self.m2

    @property
    def chirp_mass(self):
        return ((self.m1 * self.m2) ** (3/5)) / ((self.m1 + self.m2) ** (1/5))

    @property
    def eta(self):
        return (self.m1 * self.m2) / (self.total_mass ** 2)

    @property
    def m1_si(self):
        return self.m1 * M_SUN

    @property
    def m2_si(self):
        return self.m2 * M_SUN

    @property
    def total_mass_si(self)-> float:
        return self.total_mass * M_SUN

    @property
    def chirp_mass_si(self):
        return self.chirp_mass * M_SUN

    @property
    def reduced_mass_si(self) -> float:
      """ reduced mass """
      return (self.m1_si * self.m2_si) / self.total_mass_si
    @property
    def reduced_mass(self):
      return (self.m1 * self.m2) / self.total_mass

    @property
    def isco_frequency(self):
        return (
            C**3 /
            (PI * (6**1.5) * G * self.total_mass_si)
        )

    """
    Representation of a compact binary system.

    Parameters
    ----------
    m1 : float
        Primary mass in solar masses.

    m2 : float
        Secondary mass in solar masses.

    Attributes
    ----------
    total_mass : float
        Total binary mass (solar masses).

    chirp_mass : float
        Chirp mass (solar masses).

    eta : float
        Symmetric mass ratio.

    m1_si : float
        Primary mass (kg).

    m2_si : float
        Secondary mass (kg).

    total_mass_si : float
        Total mass (kg).

    chirp_mass_si : float
        Chirp mass (kg).

    reduced_mass_si : float
        Reduced mass (kg).

    isco_frequency : float
        Gravitational-wave ISCO frequency (Hz).

    Notes
    -----
    All masses supplied by the user are assumed to be in solar masses.
    SI quantities are computed automatically through class properties.
    """