"""
memory.py
=========

Leading-order (0PN) nonlinear (Christodoulou) gravitational-wave memory.

This module computes the nonlinear gravitational-wave memory accumulated
during the inspiral of a non-spinning, quasi-circular compact binary
from the cumulative radiated gravitational-wave energy Delta E.

Theoretical formulation
-----------------------
From the leading-order quadrupole energy flux and orbital evolution
(Peters & Mathews 1963; Blanchet & Damour 1992; Favata 2009, 2010), the
in-band radiated energy is

    Delta E(t) = (1/2) * eta * M * c^2 * [x(t) - x_0],

where x = (pi * G * M * f / c^3)^(2/3). In the quadrupole/multipolar
memory formulation, the dominant l = 2, m = +-2 contribution to the
plus polarization scales as

    h_+^mem(t, Theta) = [1 / (192 * pi)] * sin^2(Theta) * (17 + cos^2(Theta))
                       * (G * Delta E(t)) / (c^4 * D).

Averaging over an isotropic distribution of inclinations (cos(Theta) in [-1, 1])
gives <sin^2(Theta) * (17 + cos^2(Theta))> = 172 / 15, yielding the
inclination-averaged memory amplitude:

    <h_+^mem(t)> = (43 / (720 * pi)) * (G * Delta E(t)) / (c^4 * D).

Assumptions
-----------
- Quasi-circular orbit
- Non-spinning binary
- Leading-order (0PN) quadrupole / memory scaling
- Detector-frame quantities with luminosity distance D

References
----------
Christodoulou, D. (1991), Phys. Rev. Lett. 67, 1486
Blanchet, L. & Damour, T. (1992), Phys. Rev. D 46, 4304
Favata, M. (2009), Astrophys. J. Lett. 696, L159; Phys. Rev. D 80, 024002
Favata, M. (2010), Class. Quantum Grav. 27, 084036
"""

from __future__ import annotations

import numpy as np

from .constants import C, G

# 1 Megaparsec in metres (IAU definition: 3.0856775814913673e22 m)
MPC = 3.0856775814913673e22

# Exact isotropic inclination average: (1/2) * int_{-1}^{1} (1 - mu^2)(17 + mu^2) d(mu) = 172/15
# Divided by 192*pi -> (172 / 15) / (192 * pi) = 43 / (720 * pi)
INCLINATION_AVERAGE_FACTOR = 43.0 / (720.0 * np.pi)
EDGE_ON_FACTOR = 17.0 / (192.0 * np.pi)


def angular_factor(inclination_rad: float | None = None) -> float:
    """
    Return the memory angular coefficient multiplying (G * Delta_E) / (c^4 * D).

    Parameters
    ----------
    inclination_rad : float or None, optional
        Inclination angle Theta in radians between orbital angular momentum and
        line of sight. If None, returns the inclination-averaged prefactor
        43 / (720 * pi).

    Returns
    -------
    float
        Dimensionless angular prefactor.
    """
    if inclination_rad is None:
        return INCLINATION_AVERAGE_FACTOR

    sin_t = np.sin(inclination_rad)
    cos_t = np.cos(inclination_rad)
    return float((sin_t**2) * (17.0 + cos_t**2) / (192.0 * np.pi))


class Memory:
    """
    Compute the leading-order nonlinear (Christodoulou) gravitational-wave
    memory strain from cumulative radiated gravitational-wave energy.

    Parameters
    ----------
    energy : array_like
        Cumulative radiated gravitational-wave energy Delta E (J).
    distance : float, optional
        Source luminosity distance D in Mpc (default: 400.0).
    inclination_rad : float or None, optional
        Binary inclination angle Theta in radians. If None, uses the
        inclination-averaged formula <h_+^mem> = (43 / 720*pi) * G*E / (c^4*D).
    """

    def __init__(
        self,
        energy: np.ndarray,
        distance: float = 400.0,
        inclination_rad: float | None = None,
    ) -> None:
        if distance <= 0:
            raise ValueError("Distance must be positive.")

        energy_arr = np.asarray(energy, dtype=float)
        if energy_arr.size == 0:
            raise ValueError("Energy array cannot be empty.")

        self.energy = energy_arr
        self.distance_mpc = float(distance)
        self.distance = self.distance_mpc * MPC
        self.inclination_rad = inclination_rad
        self.prefactor = angular_factor(inclination_rad)

    def strain(self) -> np.ndarray:
        """
        Compute the nonlinear memory strain time/frequency series h_mem.

        Returns
        -------
        ndarray
            Dimensionless memory strain array.
        """
        return self.prefactor * G * self.energy / ((C**4) * self.distance)

    def final_strain(self) -> float:
        """Return the final accumulated memory strain at the end of the array."""
        return float(self.strain()[-1])

    def characteristic_strain(
        self, f_isco: float, freq: np.ndarray | float | None = None
    ) -> np.ndarray | float:
        """
        Approximate characteristic memory strain h_c(f) = 2 * f * |h_tilde(f)|
        for a step-like memory rise smoothed over timescale ~ (2*pi*f_isco)^(-1).

        Parameters
        ----------
        f_isco : float
            ISCO gravitational-wave frequency (Hz).
        freq : ndarray, float, or None, optional
            Evaluation frequency or frequencies (Hz). If None, returns the
            low-frequency plateau h_mem / pi.
        """
        if f_isco <= 0:
            raise ValueError("f_isco must be positive.")

        h_final = self.final_strain()
        plateau = h_final / np.pi
        if freq is None:
            return plateau

        f_arr = np.asarray(freq, dtype=float)
        if np.any(f_arr <= 0):
            raise ValueError("Frequencies must be positive.")

        hc = plateau / np.sqrt(1.0 + (f_arr / f_isco) ** 2)
        return float(hc) if np.ndim(freq) == 0 else hc
