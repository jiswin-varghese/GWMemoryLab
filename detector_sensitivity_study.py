"""
detector_sensitivity_study.py
=============================

Compare 0PN and 3PN inspiral Christodoulou memory characteristic strain h_c(f)
against analytical design noise curves h_n(f) = sqrt(f * S_n(f)) for Advanced
LIGO, Einstein Telescope (ET), Cosmic Explorer (CE), and LISA, and evaluate
matched-filter memory signal-to-noise ratios (SNRs).

References
----------
Moore, C. J., Cole, R. H., & Berry, C. P. L. (2015), Class. Quantum Grav. 32, 015014
Favata, M. (2009), Phys. Rev. D 80, 024002
Robson, T., Cornish, N. J., & Liu, C. (2019), Class. Quantum Grav. 36, 105011
"""

from __future__ import annotations

import os
import numpy as np
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.plotstyle import set_style
from src.gwmemory.pn_higher import HigherOrderMemory


# ---------------------------------------------------------------------------
# Standard analytical detector PSD approximations S_n(f) [Hz^-1]
# ---------------------------------------------------------------------------

def psd_aligo_design(f: np.ndarray) -> np.ndarray:
    """Analytical fit to Advanced LIGO design PSD (Ajith 2011 / Moore et al. 2015)."""
    f0 = 215.0
    x = f / f0
    s0 = 1.0e-49
    psd = s0 * (
        (x ** (-4.14))
        - 5.0 * (x ** (-2.0))
        + 111.0 * ((1.0 - x**2 + 0.5 * (x**4)) / (1.0 + 0.5 * (x**2)))
    )
    return np.where((f >= 10.0) & (f <= 5000.0), psd, np.inf)


def psd_einstein_telescope(f: np.ndarray) -> np.ndarray:
    """Analytical fit to Einstein Telescope (ET-B/D xylophone) PSD."""
    f0 = 100.0
    x = f / f0
    s0 = 1.449e-52
    psd = s0 * (
        8.8 * (x ** (-30.0))
        + 2.32 * (x ** (-2.0))
        + 0.4 * (1.0 + (x**2))
    )
    return np.where((f >= 2.0) & (f <= 5000.0), psd, np.inf)


def psd_cosmic_explorer(f: np.ndarray) -> np.ndarray:
    """Analytical fit to Cosmic Explorer (40 km) design PSD."""
    f0 = 100.0
    x = f / f0
    s0 = 1.6e-53
    psd = s0 * (
        1.2e-3 * (x ** (-16.0))
        + 1.8 * (x ** (-2.2))
        + 0.45 * (1.0 + 0.65 * (x**2))
    )
    return np.where((f >= 5.0) & (f <= 5000.0), psd, np.inf)


def psd_lisa(f: np.ndarray) -> np.ndarray:
    """Sky-averaged LISA sensitivity curve (Robson, Cornish & Liu 2019, Eq. 13)."""
    L = 2.5e9
    f_star = 19.09e-3
    p_oms = (1.5e-11**2) * (1.0 + (2.0e-3 / f) ** 4)
    p_acc = (3.0e-15**2) * (1.0 + (0.4e-3 / f) ** 2) * (1.0 + (f / 8.0e-3) ** 4)
    psd = (10.0 / (3.0 * (L**2))) * (
        p_oms + 2.0 * (1.0 + np.cos(f / f_star) ** 2) * p_acc / ((2.0 * np.pi * f) ** 4)
    ) * (1.0 + 0.6 * ((f / f_star) ** 2))
    return np.where((f >= 1e-4) & (f <= 1.0), psd, np.inf)


# ---------------------------------------------------------------------------
# Characteristic memory strain and matched-filter SNR
# ---------------------------------------------------------------------------

def memory_characteristic_strain(
    f: np.ndarray, h_mem_final: float, f_isco: float
) -> np.ndarray:
    """
    Characteristic strain h_c(f) = 2 * f * |h_tilde(f)| for a step-like
    memory offset rising on timescale ~ (2 * pi * f_isco)^(-1).
    """
    return (h_mem_final / np.pi) / np.sqrt(1.0 + (f / f_isco) ** 2)


def compute_memory_snr(
    f_grid: np.ndarray, h_c: np.ndarray, psd: np.ndarray
) -> float:
    """
    Compute sky/polarization-averaged matched-filter SNR:
        SNR^2 = int [h_c(f) / sqrt(f * S_n(f))]^2 d(ln f).
    """
    valid = np.isfinite(psd) & (psd > 0.0) & (f_grid > 0.0)
    if np.count_nonzero(valid) < 2:
        return 0.0
    fv = f_grid[valid]
    hcv = h_c[valid]
    hnv = np.sqrt(fv * psd[valid])
    integrand = (hcv / hnv) ** 2
    snr_sq = np.trapezoid(integrand, np.log(fv))
    return float(np.sqrt(max(snr_sq, 0.0)))


def main() -> None:
    set_style()
    os.makedirs("results", exist_ok=True)

    # Representative binaries across ground-based and space-based bands
    scenarios = [
        {
            "label": r"Stellar BBH ($30+30\,M_\odot$, $D=400\,\mathrm{Mpc}$)",
            "binary": BinarySystem(30.0, 30.0),
            "f0": 10.0,
            "distance_mpc": 400.0,
        },
        {
            "label": r"Heavy BBH ($60+60\,M_\odot$, $D=400\,\mathrm{Mpc}$)",
            "binary": BinarySystem(60.0, 60.0),
            "f0": 5.0,
            "distance_mpc": 400.0,
        },
        {
            "label": r"IMBH ($500+500\,M_\odot$, $D=1\,\mathrm{Gpc}$)",
            "binary": BinarySystem(500.0, 500.0),
            "f0": 1.0,
            "distance_mpc": 1000.0,
        },
        {
            "label": r"MBHB ($10^5+10^5\,M_\odot$, $D=3\,\mathrm{Gpc}$)",
            "binary": BinarySystem(1.0e5, 1.0e5),
            "f0": 1.0e-3,
            "distance_mpc": 3000.0,
        },
    ]

    detectors = {
        "aLIGO": psd_aligo_design,
        "ET": psd_einstein_telescope,
        "CE": psd_cosmic_explorer,
        "LISA": psd_lisa,
    }

    f_grid = np.logspace(-4, 3.5, 4000)

    print("=" * 96)
    print("Detector Characteristic Strain & Matched-Filter Inspiral Memory SNR (0PN vs. 3PN)")
    print("=" * 96)
    print(
        f"{'System':<42} {'h_mem(0PN)':>12} {'h_mem(3PN)':>12} "
        f"{'aLIGO':>7} {'ET':>7} {'CE':>7} {'LISA':>7}"
    )
    print("-" * 96)

    plt.figure(figsize=(8.5, 5.8))

    # Plot detector noise curves h_n(f) = sqrt(f * S_n(f))
    det_styles = {
        "aLIGO": ("-", "tab:gray"),
        "ET": ("--", "tab:blue"),
        "CE": ("-.", "tab:cyan"),
        "LISA": (":", "tab:purple"),
    }
    for det_name, psd_fn in detectors.items():
        psd_vals = psd_fn(f_grid)
        valid = np.isfinite(psd_vals)
        ls, col = det_styles[det_name]
        plt.loglog(
            f_grid[valid],
            np.sqrt(f_grid[valid] * psd_vals[valid]),
            linestyle=ls,
            color=col,
            linewidth=2.0,
            label=f"{det_name} Noise $\\sqrt{{f S_n(f)}}$",
        )

    # Compute 0PN & 3PN memory curves and SNRs
    src_colors = ["tab:red", "tab:orange", "tab:green", "tab:brown"]
    for idx, sc in enumerate(scenarios):
        b = sc["binary"]
        f0 = sc["f0"]
        dist = sc["distance_mpc"]

        h_0pn = HigherOrderMemory(b, f0=f0, order=0, distance_mpc=dist, n_steps=1000).final_memory()
        h_3pn = HigherOrderMemory(b, f0=f0, order=3, distance_mpc=dist, n_steps=1000).final_memory()

        hc_0pn = memory_characteristic_strain(f_grid, h_0pn, b.isco_frequency)
        hc_3pn = memory_characteristic_strain(f_grid, h_3pn, b.isco_frequency)

        snrs_3pn = {
            name: compute_memory_snr(f_grid, hc_3pn, psd_fn(f_grid))
            for name, psd_fn in detectors.items()
        }

        short_name = sc["label"].replace("$", "").replace("\\mathrm{", "").replace("}", "").replace("\\,", " ")
        print(
            f"{short_name:<42} {h_0pn:12.3e} {h_3pn:12.3e} "
            f"{snrs_3pn['aLIGO']:7.3f} {snrs_3pn['ET']:7.3f} "
            f"{snrs_3pn['CE']:7.3f} {snrs_3pn['LISA']:7.3f}"
        )

        # Plot characteristic strain across relevant band [0.5*f0, 3*f_isco]
        band = (f_grid >= 0.3 * f0) & (f_grid <= 4.0 * b.isco_frequency)
        col = src_colors[idx % len(src_colors)]
        plt.loglog(f_grid[band], hc_3pn[band], color=col, linewidth=2.0, label=f"{sc['label']} (3PN)")
        plt.loglog(f_grid[band], hc_0pn[band], color=col, linewidth=1.2, linestyle="--", alpha=0.75)

    print("=" * 96)
    print("Note: Values in detector columns report single-event inspiral-only 3PN memory SNR.")

    plt.xlim(1e-4, 3e3)
    plt.ylim(1e-26, 1e-16)
    plt.xlabel("Gravitational-Wave Frequency $f$ (Hz)")
    plt.ylabel(r"Characteristic Strain $h_c(f)$ and Noise $\sqrt{f S_n(f)}$")
    plt.title("Inspiral Christodoulou Memory Characteristic Strain vs. Detector Sensitivity")
    plt.legend(fontsize=8, loc="lower left", ncol=2)
    plt.tight_layout()
    plt.savefig("results/detector_sensitivity_comparison.png", dpi=300, bbox_inches="tight")
    plt.show()
    print("Saved figure to results/detector_sensitivity_comparison.png")


if __name__ == "__main__":
    main()
