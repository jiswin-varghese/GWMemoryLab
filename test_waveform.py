import os
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.waveform import Waveform

binary = BinarySystem(30, 30)
solver = Inspiral(binary)

t, f = solver.evolve_to_merger()
wave = Waveform(t, f)
h = wave.strain()

os.makedirs("docs/figures", exist_ok=True)
plt.figure(figsize=(10, 4))
plt.plot(t, h)
plt.xlabel("Time (s)")
plt.ylabel("Normalized Strain")
plt.title("Leading-Order Gravitational-Wave Chirp")
plt.grid(True)
plt.tight_layout()
plt.savefig("docs/figures/chirp_waveform.png", dpi=300)
print("Graph saved at docs/figures/chirp_waveform.png")
