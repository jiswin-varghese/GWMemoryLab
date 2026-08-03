import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.waveform import Waveform
from src.gwmemory.plotstyle import set_style

# Apply GWMemoryLab plotting style
set_style()

# Binary system
binary = BinarySystem(30, 30)

# Inspiral evolution
solver = Inspiral(binary, f0=20.0)

t, f = solver.evolve_to_merger()

# Waveform
wave = Waveform(t, f)

h = wave.strain()

# Plot
plt.figure()

plt.plot(
    t,
    h,
    label="GW Strain"
)

plt.xlabel("Time (s)")
plt.ylabel("Normalized Strain")
plt.title("Gravitational-Wave Chirp Waveform")

plt.xlim(left=0)

plt.legend()

plt.tight_layout()

plt.savefig("figures/figure2_waveform.png")
plt.savefig("figures/figure2_waveform.pdf")

plt.show()

print("Figure 2 saved.")