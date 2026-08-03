"""
pn.py
=====

Leading-order Post-Newtonian (PN) inspiral evolution for compact binary systems.

This module implements the Newtonian (0PN) gravitational-wave frequency
evolution using the quadrupole approximation. The inspiral is terminated
at the Schwarzschild innermost stable circular orbit (ISCO).

Implemented equations
---------------------
df/dt = (96/5) π^(8/3) (G Mc/c³)^(5/3) f^(11/3)

where Mc is the chirp mass.

Assumptions
-----------
- Circular orbit
- Non-spinning compact binary
- Leading-order (0PN) approximation
- Inspiral only
- Schwarzschild ISCO

References
----------
Peters & Mathews (1963)
Maggiore, Gravitational Waves, Vol. 1
Blanchet (2014), Living Reviews in Relativity
"""

import numpy as np

from .constants import G, C, M_SUN, PI
from .binary import BinarySystem

max_steps = 10000000
steps = 0
class Inspiral:


    def __init__(self, binary, f0=20.0, dt=1e-4):

        self.binary = binary
        self.f0 = f0
        self.dt = dt
        if f0 <= 0:
            raise ValueError("Initial frequency must be positive.")

        if dt <= 0:
            raise ValueError("Time step must be positive.")

        
    def dfdt(self, f: float) -> float:
        coefficient = (
            (96/5)
            * PI**(8/3)
            * (G * self.binary.chirp_mass_si / C**3)**(5/3)
        )

        return coefficient * f**(11/3)
        
    @property
    def merger_time(self) -> float:
          t, _ = self.evolve_to_merger()
          return t[-1]
        
        
    def evolve(self, duration):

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
        
    def evolve_rk4(self, duration):

        nsteps = int(duration / self.dt)

        time = np.zeros(nsteps)
        frequency = np.zeros(nsteps)

        frequency[0] = self.f0

        for i in range(nsteps - 1):

          time[i + 1] = time[i] + self.dt

          f = frequency[i]

          k1 = self.dfdt(f)
          k2 = self.dfdt(f + 0.5 * self.dt * k1)
          k3 = self.dfdt(f + 0.5 * self.dt * k2)
          k4 = self.dfdt(f + self.dt * k3)

          frequency[i + 1] = (
            f
            + (self.dt / 6.0)
            * (k1 + 2*k2 + 2*k3 + k4)
          )

        return time, frequency
        
    def evolve_to_merger(self):

          time = [0.0]
          frequency = [self.f0]
          steps =0

          while frequency[-1] < self.binary.isco_frequency:
                steps += 1
                if steps % 100000 == 0:
                    print(
                        f"step={steps}, "
                        f"t={time[-1]:.2f}s, "
                        f"f={frequency[-1]:.2f} Hz, "
                        f"ISCO={self.binary.isco_frequency:.2f} Hz"
                    )
                if steps > max_steps:
                  raise RuntimeError(
                      "Maximum number of integration steps exceeded."
                  )

                t = time[-1]
                f = frequency[-1]

                # RK4 integration
                k1 = self.dfdt(f)
                k2 = self.dfdt(f + 0.5 * self.dt * k1)
                k3 = self.dfdt(f + 0.5 * self.dt * k2)
                k4 = self.dfdt(f + self.dt * k3)

                f_new = f + (self.dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)

                time.append(t + self.dt)
                frequency.append(f_new)

          return np.array(time), np.array(frequency)
        
    
    def analytical_frequency(self, time):
        K = (
           (96/5) 
           * PI**(8/3) 
           * (G * self.binary.chirp_mass_si / C**3)**(5/3)
        )

        return (
          self.f0**(-8/3)
         - (8/3) * K * time
        )**(-3/8)
        
"""
    Numerical evolution of a compact binary inspiral.

    Parameters
    ----------
    binary : BinarySystem
        Binary system object.

    f0 : float
        Initial gravitational-wave frequency (Hz).

    dt : float
        Integration timestep (s).

    Notes
    -----
    Evolves the binary using the leading-order post-Newtonian frequency
    evolution equation until the ISCO frequency is reached.
"""

#def dfdt(self, f: float) -> float:
"""
        Compute the leading-order gravitational-wave frequency derivative.

        Parameters
        ----------
        f : float
          Gravitational-wave frequency (Hz).

        Returns
        -------
        float
            Frequency derivative df/dt (Hz/s).

        Notes
        -----
        Uses

            df/dt = (96/5) π^(8/3)
                (G Mc/c³)^(5/3)
                f^(11/3)

        valid for circular, non-spinning binaries at leading PN order.
"""