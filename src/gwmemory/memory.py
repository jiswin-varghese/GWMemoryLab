"""
memory.py
=========

Leading-order gravitational-wave memory.

This module computes the nonlinear (Christodoulou) gravitational-wave
memory produced during the inspiral of a compact binary. The memory
strain is estimated from the cumulative radiated gravitational-wave
energy.

Implemented equation
--------------------
h_mem = 4 G ΔE / (c^4 D)

where

ΔE : cumulative radiated gravitational-wave energy
D  : luminosity distance to the source.

This implementation provides the leading-order estimate of the memory
signal and is intended for theoretical investigations and educational
purposes.

Assumptions
-----------
- Circular orbit
- Non-spinning binary
- Leading-order memory approximation
- Isotropic emission approximation
- No detector response or angular dependence

References
----------
Christodoulou, D. (1991)
Favata, M. (2009), Classical and Quantum Gravity
Maggiore, M. Gravitational Waves, Vol. 1
"""

import numpy as np

from .constants import G, C

# 1 Megaparsec in metres
MPC = 3.085677581e22

"""
Compute the leading-order gravitational-wave memory.

This class estimates the nonlinear (Christodoulou)
gravitational-wave memory from the cumulative radiated energy.

Parameters
----------
energy : ndarray
    Cumulative radiated gravitational-wave energy (J).

distance : float, optional
    Source luminosity distance (Mpc).

Notes
-----
The implemented approximation is

    h_mem = 4GΔE/(c⁴D),

which provides the leading-order estimate of the memory strain.
"""
class Memory:


    def __init__(self, energy, distance=400):
        if distance <= 0:
            raise ValueError("Distance must be positive.")
            
        if len(energy) == 0:
            raise ValueError("Energy array cannot be empty.")
        self.energy = energy
        self.distance = distance * MPC

    def strain(self) -> np.ndarray:
      return (
            4 * G * self.energy
            / (C**4 * self.distance)
        )
"""
          Compute the leading-order nonlinear
          (Christodoulou) gravitational-wave memory.

          Uses

              h_mem = 4 G ΔE / (c^4 D)

        where ΔE is the cumulative radiated
        gravitational-wave energy.
"""

#def __init__(self, energy, distance=400):
"""
        Parameters
        ----------
        energy : ndarray
            Cumulative radiated energy (J)

        distance : float
            Source distance in Mpc
"""
        