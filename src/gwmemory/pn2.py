"""
pn2.py

Extended Post-Newtonian inspiral solver.

This module is an analysis-oriented version of pn.py.
The physical equations are identical to pn.py, but the
interface is simplified for parameter studies.

Assumptions
-----------
- Circular orbit
- Non-spinning compact binary
- Leading-order (0PN)
- Inspiral only
- Schwarzschild ISCO
"""

import numpy as np

from .constants import G, C, PI

MAX_STEPS = 10000000


class Inspiral:

    def __init__(self, binary, f0=20.0, dt=1e-4):

        self.binary = binary
        self.f0 = f0
        self.dt = dt

        if f0 <= 0:
            raise ValueError(
                "Initial frequency must be positive."
            )

        if dt <= 0:
            raise ValueError(
                "Time step must be positive."
            )

    # -------------------------------------------------
    # PN frequency evolution
    # -------------------------------------------------

    def dfdt(self, f):

        coefficient = (
            (96 / 5)
            * PI**(8/3)
            * (
                G * self.binary.chirp_mass_si
                / C**3
            )**(5/3)
        )

        return coefficient * f**(11/3)

    # -------------------------------------------------
    # Euler evolution for fixed duration
    # -------------------------------------------------

    def evolve_fixed(self, duration):

        nsteps = int(duration / self.dt)

        time = np.zeros(nsteps)
        frequency = np.zeros(nsteps)

        frequency[0] = self.f0

        for i in range(nsteps - 1):

            time[i + 1] = time[i] + self.dt

            frequency[i + 1] = (
                frequency[i]
                + self.dfdt(frequency[i]) * self.dt
            )

        return time, frequency
    
    # -------------------------------------------------
    # RK4 evolution to ISCO
    # -------------------------------------------------
    
    def evolve(self):
        """
        Evolve until the ISCO frequency.

        Returns
        -------
        time : ndarray
        frequency : ndarray
        """

        time = [0.0]
        frequency = [self.f0]

        steps = 0

        while frequency[-1] < self.binary.isco_frequency:

            steps += 1

            if steps > MAX_STEPS:

                raise RuntimeError(
                    "Maximum number of integration "
                    "steps exceeded."
                )

            t = time[-1]
            f = frequency[-1]

            k1 = self.dfdt(f)
            k2 = self.dfdt(
                f + 0.5 * self.dt * k1
            )
            k3 = self.dfdt(
                f + 0.5 * self.dt * k2
            )
            k4 = self.dfdt(
                f + self.dt * k3
            )

            f_new = (
                f
                + (self.dt / 6.0)
                * (
                    k1
                    + 2 * k2
                    + 2 * k3
                    + k4
                )
            )

            time.append(t + self.dt)
            frequency.append(f_new)

        return (
            np.array(time),
            np.array(frequency)
        )

    # -------------------------------------------------
    # Merger time
    # -------------------------------------------------

    @property
    def merger_time(self):

        t, _ = self.evolve()

        return t[-1]

    # -------------------------------------------------
    # Analytical solution
    # -------------------------------------------------

    def analytical_frequency(self, time):

        K = (
            (96 / 5)
            * PI**(8/3)
            * (
                G * self.binary.chirp_mass_si
                / C**3
            )**(5/3)
        )

        return (
            self.f0**(-8/3)
            - (8 / 3) * K * time
        )**(-3/8)