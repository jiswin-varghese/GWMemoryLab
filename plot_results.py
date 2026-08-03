import csv
import matplotlib.pyplot as plt

q = []
memory = []
energy = []
duration = []
eta = []

with open("mass_ratio_results.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        q.append(float(row["q"]))
        eta.append(float(row["eta"]))
        duration.append(float(row["Duration_s"]))
        memory.append(float(row["Memory"]))
        energy.append(float(row["Radiated_Energy_J"]))

# -------------------------------
# Figure 1 : Memory vs Mass Ratio
# -------------------------------

plt.figure(figsize=(7,5))
plt.plot(q, memory, linewidth=2)
plt.xlabel("Mass Ratio (q)")
plt.ylabel("Memory Strain")
plt.title("Final Gravitational-Wave Memory vs Mass Ratio")
plt.grid()
plt.savefig("docs/figures/memory_vs_q.png", dpi=300)

# -------------------------------
# Figure 2 : Energy vs Mass Ratio
# -------------------------------

plt.figure(figsize=(7,5))
plt.plot(q, energy, linewidth=2)
plt.xlabel("Mass Ratio (q)")
plt.ylabel("Radiated Energy (J)")
plt.title("Radiated Energy vs Mass Ratio")
plt.grid()
plt.savefig("docs/figures/energy_vs_q.png", dpi=300)

# -------------------------------
# Figure 3 : Duration vs Mass Ratio
# -------------------------------

plt.figure(figsize=(7,5))
plt.plot(q, duration, linewidth=2)
plt.xlabel("Mass Ratio (q)")
plt.ylabel("Inspiral Duration (s)")
plt.title("Inspiral Duration vs Mass Ratio")
plt.grid()
plt.savefig("docs/figures/duration_vs_q.png", dpi=300)

# -------------------------------
# Figure 4 : Eta vs Mass Ratio
# -------------------------------

plt.figure(figsize=(7,5))
plt.plot(q, eta, linewidth=2)
plt.xlabel("Mass Ratio (q)")
plt.ylabel("Symmetric Mass Ratio (η)")
plt.title("Symmetric Mass Ratio vs Mass Ratio")
plt.grid()
plt.savefig("docs/figures/eta_vs_q.png", dpi=300)

print("✓ All figures generated successfully.")