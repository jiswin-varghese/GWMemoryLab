"""
scatter_matrix_memory.py

Scatter-matrix of the GW memory parameter space.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn2 import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style

set_style()

# -------------------------------------------------
# Parameter ranges
# -------------------------------------------------

masses = np.arange(20, 201, 20)
qs = np.arange(0.2, 1.01, 0.2)
frequencies = [10, 20, 30, 40]

rows = []

# -------------------------------------------------
# Generate data
# -------------------------------------------------

for f0 in frequencies:

    for M in masses:

        for q in qs:

            m1 = M / (1 + q)
            m2 = M - m1

            binary = BinarySystem(m1, m2)

            # Run inspiral
            inspiral = Inspiral(binary, f0=f0)
            t, freq = inspiral.evolve()

            if len(freq) < 2:
                continue

            # Energy
            energy = EnergyFlux(binary, freq)
            E = energy.radiated_energy(t)

            # Memory
            memory = Memory(E)
            hmem = memory.strain()

            final_memory = hmem[-1]
            rows.append({
                "Total Mass": M,
                "Mass Ratio": q,
                "Initial Frequency": f0,
                "Memory": memory.strain()
            })

# -------------------------------------------------
# DataFrame
# -------------------------------------------------

df = pd.DataFrame(rows)

# -------------------------------------------------
# Pair plot
# -------------------------------------------------

g = sns.pairplot(
    df,
    vars=[
        "Total Mass",
        "Mass Ratio",
        "Initial Frequency",
        "Memory"
    ],
    hue="Initial Frequency",
    diag_kind="hist",
    corner=True,
    plot_kws=dict(alpha=0.7, s=45),
)

g.fig.suptitle(
    "Parameter Correlations in Christodoulou GW Memory",
    fontsize=18,
    y=1.02
)

plt.savefig(
    "figures/parameter_pairplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()