import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.plotstyle import set_style

# Apply GWMemoryLab publication style
set_style()

# Binary system
binary = BinarySystem(30, 30)

# PN solver
solver = Inspiral(binary, f0=20.0)

# Inspiral evolution
t, f = solver.evolve_to_merger()

# Plot
plt.figure()

plt.plot(
    t,
    f,
    label="Leading-order PN",
)
plt.xlim(left=0)
plt.ylim(bottom=20)
plt.xlabel("Time (s)")
plt.ylabel("Gravitational-wave Frequency (Hz)")
plt.title("Post-Newtonian Inspiral Evolution")

plt.legend()

plt.tight_layout()

plt.savefig("figures/figure1_pn_inspiral.png")
plt.savefig("figures/figure1_pn_inspiral.pdf")
plt.show()

print("Figure 1 saved.")