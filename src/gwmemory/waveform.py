"""
waveform.py
===========

Leading-order gravitational-wave waveform generation.

This module constructs the time-domain gravitational-wave strain from
the post-Newtonian frequency evolution. The gravitational-wave phase is
obtained by numerical integration of the instantaneous frequency, while
the waveform amplitude follows the leading-order inspiral scaling

    h ∝ f^(2/3).

The waveform produced by this module is normalized and intended for
visualization and validation of the inspiral dynamics rather than for
direct comparison with detector data.

Assumptions
-----------
- Circular orbit
- Non-spinning binary
- Quadrupole approximation
- Inspiral only
- Normalized waveform amplitude
- Single polarization

References
----------
Maggiore, M. Gravitational Waves, Vol. 1
Blanchet, L. (2014), Living Reviews in Relativity
"""

import numpy as np

from .constants import PI


class Waveform:
    def __init__(self, time, frequency):

        self.time = time
        self.frequency = frequency

        if len(time) != len(frequency):
            raise ValueError("time and frequency must have the same length.")

        if len(time) < 2:
            raise ValueError("At least two time samples are required.")

    def phase(self) -> np.ndarray:

        phi = np.zeros_like(self.time)

        dt = self.time[1] - self.time[0]

        for i in range(len(self.time)-1):

            phi[i+1] = (
                phi[i]
                + 2*PI*self.frequency[i]*dt
            )

        return phi
        
        
    def amplitude(self, normalize: bool = True) -> np.ndarray:

          amp = (self.frequency / self.frequency[0])**(2/3)

          return amp / np.max(amp)
          
          
    def strain(self, normalize: bool = True) -> np.ndarray:
          amp = self.amplitude()

          phi = self.phase()

          return amp * np.cos(phi)
          
          
#class Waveform:
"""
Generate the leading-order gravitational-wave waveform.

The waveform phase is obtained by numerically integrating the
instantaneous gravitational-wave frequency, while the amplitude
follows the Newtonian inspiral scaling

    h ∝ f^(2/3).

Parameters
----------
time : ndarray
    Time array (s).

frequency : ndarray
    Gravitational-wave frequency (Hz).

Notes
-----
The waveform amplitude is normalized by default and is intended
for visualization and validation rather than detector analysis.
"""

#def amplitude(self, normalize: bool = True) -> np.ndarray:
"""
          Compute the inspiral amplitude.

          Uses the leading-order Newtonian scaling

          h ∝ f^(2/3)

          Parameters
          ----------
          normalize : bool
          If True, normalize the maximum amplitude to unity.

          Returns
          -------
          numpy.ndarray
          Waveform amplitude.
          """