"""
pn_higher.py
============

Higher-order Post-Newtonian (up to 3PN) inspiral evolution and nonlinear
Christodoulou memory scaling for non-spinning, quasi-circular binaries.

References
----------
Blanchet, L. (2014), Living Rev. Relativ. 17, 2
Favata, M. (2009), Phys. Rev. D 80, 024002
"""

from __future__ import annotations

import numpy as np

from .constants import C, G, PI
from .memory import INCLINATION_AVERAGE_FACTOR, MPC

SUPPORTED_ORDERS = (0, 1, 2, 3)


def _validate_order(order: int) -> int:
    if order not in SUPPORTED_ORDERS:
        raise ValueError(f"Unsupported PN order {order}. Choose from {SUPPORTED_ORDERS}.")
    return int(order)


def dxdt_pn(x: float | np.ndarray, m_total_si: float, eta: float, order: int = 3) -> float | np.ndarray:
    """
    PN orbital velocity parameter derivative dx/dt (s^-1) for non-spinning
    quasi-circular binaries up to 3PN, where x = (pi * G * M * f / c^3)^(2/3).
    """
    order = _validate_order(order)
    x_arr = np.asarray(x, dtype=float)
    prefactor = (64.0 / 5.0) * (C**3) / (G * m_total_si) * eta * (x_arr**5)

    series = np.ones_like(x_arr, dtype=float)
    if order >= 1:
        series = series + (-(743.0 / 336.0) - (11.0 / 4.0) * eta) * x_arr
        series = series + (4.0 * PI) * (x_arr**1.5)
    if order >= 2:
        a2 = (34103.0 / 18144.0) + (13661.0 / 2016.0) * eta + (59.0 / 18.0) * (eta**2)
        series = series + a2 * (x_arr**2)
        series = series + (-4159.0 / 672.0 - (189.0 / 8.0) * eta) * PI * (x_arr**2.5)
    if order >= 3:
        euler_gamma = 0.5772156649015329
        a3 = (
            (16447322263.0 / 139708800.0)
            + (16.0 / 3.0) * (PI**2)
            - (1712.0 / 105.0) * (euler_gamma + np.log(4.0 * np.maximum(x_arr, 1e-30)))
            + (-56198689.0 / 217728.0 + (451.0 / 48.0) * (PI**2)) * eta
            + (541.0 / 896.0) * (eta**2)
            - (5605.0 / 2592.0) * (eta**3)
        )
        series = series + a3 * (x_arr**3)

    out = prefactor * series
    return float(out) if np.ndim(x) == 0 else out


def dfdt_pn(f: float | np.ndarray, m_total_si: float, eta: float, order: int = 3) -> float | np.ndarray:
    """
    PN gravitational-wave frequency derivative df/dt (Hz/s) up to 3PN:

        df/dt = [3 * c^3 / (2 * pi * G * M)] * x^(1/2) * (dx/dt).
    """
    order = _validate_order(order)
    f_arr = np.asarray(f, dtype=float)
    if np.any(f_arr <= 0.0):
        raise ValueError("Frequencies must be strictly positive.")

    x_arr = (PI * G * m_total_si * f_arr / (C**3)) ** (2.0 / 3.0)
    dx_dt = dxdt_pn(x_arr, m_total_si=m_total_si, eta=eta, order=order)
    df_dt = (3.0 * (C**3) / (2.0 * PI * G * m_total_si)) * np.sqrt(x_arr) * dx_dt
    return float(df_dt) if np.ndim(f) == 0 else df_dt


class HigherOrderMemory:
    """
    Integrate PN memory evolution over x from x0 = x(f0) to x_max = x(f_isco)
    using RK4 for comparison against leading-order (0PN) results.
    """

    def __init__(
        self,
        binary,
        f0: float = 20.0,
        order: int = 3,
        distance_mpc: float = 400.0,
        n_steps: int = 2000,
    ) -> None:
        if f0 <= 0.0:
            raise ValueError("f0 must be strictly positive.")
        if distance_mpc <= 0.0:
            raise ValueError("distance_mpc must be strictly positive.")
        if n_steps < 10:
            raise ValueError("n_steps must be at least 10.")

        self.binary = binary
        self.f0 = float(f0)
        self.order = _validate_order(order)
        self.distance_mpc = float(distance_mpc)
        self.n_steps = int(n_steps)

    def _x_from_f(self, freq: float | np.ndarray) -> np.ndarray:
        m_total = float(self.binary.total_mass_si)
        return (PI * G * m_total * np.asarray(freq, dtype=float) / (C**3)) ** (2.0 / 3.0)

    def _dmemory_dx(self, x_val: float) -> float:
        """
        Rate of change of inclination-averaged memory with respect to x,
        incorporating PN flux corrections up to ``self.order``.
        """
        m_total = float(self.binary.total_mass_si)
        eta = float(self.binary.eta)
        d_si = self.distance_mpc * MPC

        base_scale = INCLINATION_AVERAGE_FACTOR * 0.5 * eta * (G * m_total / (C**2)) / d_si
        corr = 1.0
        if self.order >= 1:
            corr += (-(743.0 / 336.0) - (11.0 / 4.0) * eta) * x_val
            corr += (4.0 * PI) * (x_val**1.5)
        if self.order >= 2:
            a2 = (34103.0 / 18144.0) + (13661.0 / 2016.0) * eta + (59.0 / 18.0) * (eta**2)
            corr += a2 * (x_val**2)
            corr += (-4159.0 / 672.0 - (189.0 / 8.0) * eta) * PI * (x_val**2.5)
        if self.order >= 3:
            euler_gamma = 0.5772156649015329
            a3 = (
                (16447322263.0 / 139708800.0)
                + (16.0 / 3.0) * (PI**2)
                - (1712.0 / 105.0) * (euler_gamma + np.log(max(x_val, 1e-30)))
                + (-56198689.0 / 217728.0 + (451.0 / 48.0) * (PI**2)) * eta
                + (541.0 / 896.0) * (eta**2)
                - (5605.0 / 2592.0) * (eta**3)
            )
            corr += a3 * (x_val**3)

        return float(base_scale * corr)

    def evolve_memory_vs_x(self) -> tuple[np.ndarray, np.ndarray]:
        """RK4 integration of inclination-averaged memory from x0 to x_isco."""
        f_isco = float(self.binary.isco_frequency)
        if self.f0 >= f_isco:
            raise ValueError("f0 must be smaller than binary.isco_frequency.")

        x0 = float(self._x_from_f(self.f0))
        x_end = float(self._x_from_f(f_isco))

        x_grid = np.linspace(x0, x_end, self.n_steps + 1)
        h_mem = np.zeros_like(x_grid)
        dx = float(x_grid[1] - x_grid[0])

        for i in range(self.n_steps):
            xv = float(x_grid[i])
            cur = float(h_mem[i])

            k1 = self._dmemory_dx(xv)
            k2 = self._dmemory_dx(xv + 0.5 * dx)
            k3 = self._dmemory_dx(xv + 0.5 * dx)
            k4 = self._dmemory_dx(xv + dx)

            h_mem[i + 1] = cur + (dx / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)

        return x_grid, h_mem

    def final_memory(self) -> float:
        """Return accumulated memory strain at x_isco."""
        _, h_mem = self.evolve_memory_vs_x()
        return float(h_mem[-1])
