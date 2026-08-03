import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.plotstyle import set_style

# Apply plotting style
set_style()

# Binary system
binary = BinarySystem(30, 30)

# Inspiral
solver = Inspiral(binary, f0=20.0)

t, f = solver.evolve_to_merger()

# Energy flux
flux = EnergyFlux(binary, f)

F = flux.flux()

# Plot
plt.figure()

plt.plot(
    t,
    F,
    label="GW Energy Flux"
)

plt.xlabel("Time (s)")
plt.ylabel("Energy Flux (W)")
plt.title("Gravitational-Wave Energy Flux")

plt.xlim(left=0)

plt.legend()

plt.tight_layout()

plt.savefig("figures/figure3_energy_flux.png")
plt.savefig("figures/figure3_energy_flux.pdr")

plt.show()

print("Figure 3 saved.")