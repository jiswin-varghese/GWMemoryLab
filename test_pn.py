import os
import matplotlib.pyplot as plt

from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral

binary = BinarySystem(30, 30)
solver = Inspiral(binary)

t, f = solver.evolve(0.2)

print("Initial frequency:", f[0])
print("Final frequency:", f[-1])

os.makedirs("docs/figures", exist_ok=True)
plt.figure(figsize=(8, 5))
plt.plot(t, f)
plt.xlabel("Time (s)")
plt.ylabel("Frequency (Hz)")
plt.title("Leading-order PN Inspiral")
plt.grid(True)
plt.tight_layout()
plt.savefig("docs/figures/pn_inspiral.png", dpi=300)
print("Figure saved as docs/figures/pn_inspiral.png")
