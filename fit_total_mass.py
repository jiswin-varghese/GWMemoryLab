import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("total_mass_results.csv")

masses = sorted(df["TotalMass"].unique())

A_values = []

print("\nMemory vs Eta Fits")
print("------------------------------------------")

for M in masses:

    subset = df[df["TotalMass"] == M]

    eta = subset["eta"].values
    memory = subset["Memory"].values

    coeff = np.polyfit(eta, memory, 1)

    slope = coeff[0]
    intercept = coeff[1]

    fit = np.poly1d(coeff)

    pred = fit(eta)

    ss_res = np.sum((memory-pred)**2)
    ss_tot = np.sum((memory-memory.mean())**2)

    r2 = 1 - ss_res/ss_tot

    A_values.append(slope)

    print(f"M = {M:3.0f}  "
          f"A = {slope:.4e}   "
          f"Intercept = {intercept:.2e}   "
          f"R² = {r2:.8f}")

# -------------------------
# Fit A(M)
# -------------------------

logM = np.log(masses)
logA = np.log(A_values)

beta, logk = np.polyfit(logM, logA, 1)

k = np.exp(logk)

print("\nMass Scaling")
print("--------------------------")
print(f"k     = {k:.4e}")
print(f"beta  = {beta:.6f}")

plt.figure(figsize=(7,6))

plt.scatter(masses,A_values,s=60,label="Simulation")

Mfit=np.linspace(min(masses),max(masses),200)

plt.plot(
    Mfit,
    k*Mfit**beta,
    'r--',
    lw=2,
    label=rf"$A={k:.2e}M^{{{beta:.3f}}}$"
)

plt.xlabel(r"Total Mass ($M_\odot$)")
plt.ylabel("Slope A")

plt.grid(alpha=0.3)

plt.legend()

plt.tight_layout()

plt.savefig("A_vs_mass.png",dpi=600)

plt.show()