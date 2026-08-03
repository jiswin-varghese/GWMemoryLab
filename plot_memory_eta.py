import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ----------------------------
# Read simulation data
# ----------------------------

df = pd.read_csv("mass_ratio_results.csv")

eta = df["eta"]
memory = df["Memory"]

# ----------------------------
# Linear Fit
# ----------------------------

coeff = np.polyfit(eta, memory, 1)

fit = np.poly1d(coeff)

print("\nLinear Fit")
print("------------------------")
print(f"Slope     = {coeff[0]:.4e}")
print(f"Intercept = {coeff[1]:.4e}")

# ---------------------------------
# Power-law fit
# h = A * eta^alpha
# ---------------------------------

log_eta = np.log(eta)
log_mem = np.log(memory)

alpha, logA = np.polyfit(log_eta, log_mem, 1)

A = np.exp(logA)

print("\nPower-law Fit")

pred = fit(eta)

ss_res = np.sum((memory - pred)**2)
ss_tot = np.sum((memory - np.mean(memory))**2)

r2 = 1 - ss_res/ss_tot

print(f"R² = {r2:.8f}")
print("----------------------------")
print(f"A      = {A:.4e}")
print(f"alpha  = {alpha:.6f}")
# ----------------------------
# Plot
# ----------------------------

plt.figure(figsize=(7,6))

plt.scatter(
    eta,
    memory,
    color="royalblue",
    s=35,
    label="Simulation"
)

plt.plot(
    eta,
    fit(eta),
    "r--",
    linewidth=2,
    label="Linear Fit"
)

plt.xlabel(r"Symmetric Mass Ratio ($\eta$)")
plt.ylabel("Final Memory Strain")

plt.title("GW Memory vs Symmetric Mass Ratio")

plt.grid(alpha=0.3)

plt.legend()

plt.tight_layout()
plt.savefig("docs/figures/eta_vs_q.png", dpi=300)

plt.savefig(
    "memory_vs_eta.png",
    dpi=600,
    bbox_inches="tight"
)

plt.show()