"""
energy.py

Gravitational-wave energy flux.
"""
"""
Compute the gravitational-wave energy flux.

This class evaluates the leading-order quadrupole energy flux and
computes the cumulative radiated gravitational-wave energy.

Parameters
----------
binary : BinarySystem
    Compact binary system.

frequency : ndarray
    Gravitational-wave frequency (Hz).

Notes
-----
The cumulative radiated energy is obtained by integrating the
instantaneous luminosity using the trapezoidal rule.
"""
import numpy as np

from .constants import G, C, PI


class EnergyFlux:


    def __init__(self, binary, frequency):

        self.binary = binary
        self.frequency = frequency
        if len(frequency) < 2:
            raise ValueError("frequency must contain at least two samples.")

    def flux(self) -> np.ndarray:

        eta = self.binary.eta
        M = self.binary.total_mass_si

        coefficient = (
            (32 / 5)
            * (C**5 / G)
            * eta**2
        )

        x = (
            PI * G * M * self.frequency / C**3
        )**(10/3)

        return coefficient * x
    def radiated_energy(self, time: np.ndarray) -> np.ndarray:
        if len(time) != len(self.frequency):
            raise ValueError(
                "time and frequency must have the same length."
            )
        flux = self.flux()

        energy = np.zeros_like(time)

        for i in range(1, len(time)):

            dt = time[i] - time[i-1]

            energy[i] = (
                energy[i-1]
                + 0.5 * (flux[i] + flux[i-1]) * dt
            )
        return energy
        
#def flux(self) -> np.ndarray:
        """
        Leading-order GW energy flux.
        Uses the quadrupole formula

          dE/dt = (32/5)(c^5/G) η² x⁵

        where

        x = (πGMf/c³)^(2/3).
        """