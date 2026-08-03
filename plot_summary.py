import csv
import matplotlib.pyplot as plt

q = []
eta = []
duration = []
memory = []
energy = []

with open("mass_ratio_results.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        q.append(float(row["q"]))
        eta.append(float(row["eta"]))
        duration.append(float(row["Duration_s"]))
        memory.append(float(row["Memory"]))
        energy.append(float(row["Radiated_Energy_J"]))


plt.rcParams.update({
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "legend.fontsize": 10
})

fig, ax = plt.subplots(2, 2, figsize=(12, 9))

# --------------------------------
# (a) Duration
# --------------------------------

ax[0,0].plot(q, duration, lw=2)

ax[0,0].set_title("(a) Inspiral Duration")

ax[0,0].set_xlabel("Mass Ratio (q)")

ax[0,0].set_ylabel("Duration (s)")

ax[0,0].grid(True)

# --------------------------------
# (b) Energy
# --------------------------------

ax[0,1].plot(q, energy, lw=2)

ax[0,1].set_title("(b) Radiated Energy")

ax[0,1].set_xlabel("Mass Ratio (q)")

ax[0,1].set_ylabel("Energy (J)")

ax[0,1].grid(True)

# --------------------------------
# (c) Memory
# --------------------------------

ax[1,0].plot(q, memory, lw=2)

ax[1,0].set_title("(c) GW Memory")

ax[1,0].set_xlabel("Mass Ratio (q)")

ax[1,0].set_ylabel("Memory Strain")

ax[1,0].grid(True)

# --------------------------------
# (d) Eta
# --------------------------------

ax[1,1].plot(q, eta, lw=2)

ax[1,1].set_title("(d) Symmetric Mass Ratio")

ax[1,1].set_xlabel("Mass Ratio (q)")

ax[1,1].set_ylabel(r"$\eta$")

ax[1,1].grid(True)

plt.tight_layout()

plt.savefig(
    "docs/figures/summary_figure.png",
    dpi=600,
    bbox_inches="tight"
)

plt.savefig(
    "docs/figures/summary_figure.pdf",
    bbox_inches="tight"
)

print("✓ Summary figure saved.")
print(" you can find the graph at docs/figures/summary_figure.png")