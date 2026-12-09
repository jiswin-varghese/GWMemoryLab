"""
pn_order_comparison.py
======================

Compare 0PN, 1PN, 2PN, and 3PN accumulated inspiral memory and optimal
total mass across low-frequency cutoffs.
"""

import os
import matplotlib.pyplot as plt
import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.plotstyle import set_style
from src.gwmemory.pn_higher import HigherOrderMemory


def main() -> None:
    set_style()
    os.makedirs("results", exist_ok=True)

    binary = BinarySystem(30.0, 30.0)
    f0 = 20.0
    distance_mpc = 400.0

    print("=" * 68)
    print(f"PN Order Comparison (30 + 30 M_sun, f0 = {f0} Hz, D = {distance_mpc} Mpc)")
    print("=" * 68)
    print(f"{'Order':>8} {'h_mem (final)':>18} {'Ratio to 0PN':>16}")
    print("-" * 68)

    h0 = None
    h_by_order = {}
    for order in (0, 1, 2, 3):
        model = HigherOrderMemory(binary, f0=f0, order=order, distance_mpc=distance_mpc)
        h_val = model.final_memory()
        h_by_order[order] = h_val
        if h0 is None:
            h0 = h_val
        print(f"{f'{order}PN':>8} {h_val:18.8e} {h_val / h0:16.4f}")

    print("=" * 68)

    m_totals = np.linspace(20.0, 200.0, 181)
    curves_vs_m = {}
    peak_masses = {}

    for order in (0, 1, 2, 3):
        vals = []
        for m_tot in m_totals:
            b = BinarySystem(0.5 * m_tot, 0.5 * m_tot)
            if f0 >= b.isco_frequency:
                vals.append(np.nan)
            else:
                vals.append(
                    HigherOrderMemory(
                        b, f0=f0, order=order, distance_mpc=distance_mpc, n_steps=400
                    ).final_memory()
                )
        vals_arr = np.asarray(vals, dtype=float)
        curves_vs_m[order] = vals_arr
        m_best = m_totals[int(np.nanargmax(vals_arr))]
        peak_masses[order] = m_best
        print(f"Peak M at f0 = {f0:.0f} Hz ({order}PN): {m_best:.1f} M_sun")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.8))

    for order in (0, 1, 2, 3):
        ax1.plot(
            m_totals,
            curves_vs_m[order],
            linewidth=2.0,
            label=rf"{order}PN ($M_{{\mathrm{{peak}}}} = {peak_masses[order]:.0f}\,M_\odot$)",
        )
    ax1.set_xlabel(r"Total Binary Mass $M$ ($M_\odot$)")
    ax1.set_ylabel(r"Final Memory Strain $\langle h_+^{\mathrm{mem}} \rangle_{\mathrm{ISCO}}$")
    ax1.set_title(rf"Memory vs. Mass Across PN Orders ($f_0 = {f0:.0f}\,\mathrm{{Hz}}$)")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8.5)

    orders_list = [0, 1, 2, 3]
    ratios = [h_by_order[o] / h_by_order[0] for o in orders_list]
    ax2.bar([f"{o}PN" for o in orders_list], ratios, width=0.5)
    ax2.axhline(1.0, linestyle="--", linewidth=1.2)
    ax2.set_ylabel(r"Memory Strain Ratio $\langle h_+^{\mathrm{mem}} \rangle / \langle h_+^{\mathrm{mem}} \rangle_{\mathrm{0PN}}$")
    ax2.set_title(r"30 + 30 $M_\odot$ Amplitude Enhancement")
    ax2.grid(True, axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig("results/pn_order_comparison.png", dpi=300, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
