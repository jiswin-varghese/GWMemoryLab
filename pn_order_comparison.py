"""
pn_order_comparison.py
======================

Compare 0PN, 1PN, 2PN, and 3PN accumulated inspiral memory and optimal
total mass across low-frequency cutoffs.
"""

import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn_higher import HigherOrderMemory


def main() -> None:
    binary = BinarySystem(30.0, 30.0)
    f0 = 20.0
    distance_mpc = 400.0

    print("=" * 68)
    print(f"PN Order Comparison (30 + 30 M_sun, f0 = {f0} Hz, D = {distance_mpc} Mpc)")
    print("=" * 68)
    print(f"{'Order':>8} {'h_mem (final)':>18} {'Ratio to 0PN':>16}")
    print("-" * 68)

    h0 = None
    for order in (0, 1, 2, 3):
        model = HigherOrderMemory(binary, f0=f0, order=order, distance_mpc=distance_mpc)
        h_val = model.final_memory()
        if h0 is None:
            h0 = h_val
        print(f"{f'{order}PN':>8} {h_val:18.8e} {h_val / h0:16.4f}")

    print("=" * 68)

    # Check how peak mass shifts at f0 = 20 Hz across total masses M in [20, 200] M_sun
    m_totals = np.linspace(20.0, 200.0, 181)
    for order in (0, 1, 2, 3):
        vals = []
        for m_tot in m_totals:
            b = BinarySystem(0.5 * m_tot, 0.5 * m_tot)
            if f0 >= b.isco_frequency:
                vals.append(0.0)
            else:
                vals.append(HigherOrderMemory(b, f0=f0, order=order, distance_mpc=distance_mpc, n_steps=400).final_memory())
        m_best = m_totals[int(np.argmax(vals))]
        print(f"Peak M at f0 = {f0:.0f} Hz ({order}PN): {m_best:.1f} M_sun")


if __name__ == "__main__":
    main()
