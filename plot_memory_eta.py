import os
import matplotlib.pyplot as plt
import numpy as np

from src.gwmemory.binary import BinarySystem
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory
from src.gwmemory.plotstyle import set_style
from src.gwmemory.pn import Inspiral

set_style()
os.makedirs("figures", exist_ok=True)
os.makedirs("docs/figures", exist_ok=True)

m_total = 60.0
f0 = 20.0
distance_mpc = 400.0
q_values = np.linspace(0.05, 1.0, 40)

eta_list = []
mem_list = []

for q in q_values:
    m1 = m_total / (1.0 + q)
    m2 = m_total - m1
    binary = BinarySystem(m1, m2)
    solver = Inspiral(binary, f0=f0, dt=1e-4)
    t, f = solver.evolve_to_merger()
    egw = EnergyFlux(binary, f).radiated_energy(t)
    h_final = Memory(egw, distance=distance_mpc).final_strain()
    eta_list.append(binary.eta)
    mem_list.append(h_final)

eta = np.asarray(eta_list, dtype=float)
memory = np.asarray(mem_list, dtype=float)

# Linear fit: h_mem = slope * eta + intercept
coeff = np.polyfit(eta, memory, 1)
fit = np.poly1d(coeff)
pred = fit(eta)

ss_res = np.sum((memory - pred) ** 2)
ss_tot = np.sum((memory - np.mean(memory)) ** 2)
r2 = 1.0 - ss_res / ss_tot

# Power-law fit: h_mem = A * eta^alpha
alpha, log_a = np.polyfit(np.log(eta), np.log(memory), 1)
a_coeff = np.exp(log_a)

print("\nLinear Fit")
print("-" * 36)
print(f"Slope     = {coeff[0]:.4e}")
print(f"Intercept = {coeff[1]:.4e}")
print(f"R^2       = {r2:.8f}")

print("\nPower-Law Fit")
print("-" * 36)
print(f"A         = {a_coeff:.4e}")
print(f"alpha     = {alpha:.6f}")

plt.figure(figsize=(7, 6))
plt.scatter(eta, memory, color="royalblue", s=35, label="Simulation (0PN)")
plt.plot(eta, pred, "r--", linewidth=2, label=rf"Linear Fit ($R^2 = {r2:.6f}$)")
plt.xlabel(r"Symmetric Mass Ratio ($\eta$)")
plt.ylabel(r"Final Memory Strain $\langle h_+^{\mathrm{mem}} \rangle_{\mathrm{ISCO}}$")
plt.title(r"Inspiral Memory vs. Symmetric Mass Ratio ($M = 60\,M_\odot$, $D = 400\,\mathrm{Mpc}$)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("docs/figures/eta_vs_q.png", dpi=300, bbox_inches="tight")
plt.savefig("figures/memory_vs_eta.png", dpi=300, bbox_inches="tight")
plt.show()
