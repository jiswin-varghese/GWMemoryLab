"""
====================================================
GWMemoryLab : Physical Constants
====================================================

This module contains the physical constants used
throughout GWMemoryLab.

Constants
---------
G : float
    Newtonian gravitational constant (m^3 kg^-1 s^-2)

C : float
    Speed of light in vacuum (m s^-1)

M_SUN : float
    Solar mass (kg)

MPC : float
    One megaparsec (m)

PI : float
    Mathematical constant π.

Notes
-----
All calculations within GWMemoryLab are performed internally
using SI units. User inputs (e.g., masses in solar masses or
distances in megaparsecs) are converted to SI units before
being used in the numerical calculations.

References:
    CODATA 2018 Recommended Values
"""

import math
import numpy as np

# ==================================================
# Fundamental Constants (SI)
# ==================================================

#: Speed of light in vacuum (m/s)
C = 299792458.0         # m s^-1

#: Gravitational constant (m^3 kg^-1 s^-2)
G = 6.67430e-11         #m^3 kg^-1 s^-2

#: Solar mass (kg)
M_SUN = 1.98847e30      # kg

#: Parsec (m)
PC = 3.085677581491367e16

#: Megaparsec (m)
MPC = 3.085677581e22    #m

#: Pi
PI = math.pi