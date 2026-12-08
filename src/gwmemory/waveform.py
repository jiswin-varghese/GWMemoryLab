"""
waveform.py
===========

Leading-order (0PN) oscillatory gravitational-wave waveform generation.
"""

from __future__ import annotations

import numpy as np

from .constants import PI


class Waveform:
    """
    Construct the leading-order oscillatory inspiral waveform h(t) = A(t) cos(phi(t)).
    """

    def __init__(self, time: np.ndarray, frequency: np.ndarray) -> None:
        time_arr = np.asarray(time, dtype=float)
        freq_arr = np.asarray(frequency, dtype=float)

        if time_arr.ndim != 1 or freq_arr.ndim != 1 or time_arr.size != freq_arr.size:
            raise ValueError("time and frequency must be 1D arrays of the same length.")
        if time_arr.size < 2:
            raise ValueError("At least two time samples are required.")

        self.time = time_arr
        self.frequency = freq_arr

    def phase(self) -> np.ndarray:
        """Accumulated GW phase phi(t) = 2*pi * int f(t') dt' via trapezoidal integration."""
        phi = np.zeros_like(self.time, dtype=float)
        dt = np.diff(self.time)
        phi[1:] = np.cumsum(PI * (self.frequency[1:] + self.frequency[:-1]) * dt)
        return phi

    def amplitude(self, normalize: bool = True) -> np.ndarray:
        """Leading-order oscillatory strain amplitude scaling A(f) propto f^(2/3)."""
        amp = (self.frequency / self.frequency[0]) ** (2.0 / 3.0)
        if normalize:
            return amp / np.max(amp)
        return amp

    def strain(self, normalize: bool = True) -> np.ndarray:
        """Oscillatory inspiral strain h(t) = A(t) * cos(phi(t))."""
        return self.amplitude(normalize=normalize) * np.cos(self.phase())
