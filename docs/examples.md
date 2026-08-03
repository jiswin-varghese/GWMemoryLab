# Examples

This document demonstrates the basic workflow of GWMemoryLab.

---

# Example 1 — Create a Binary

```python
from src.gwmemory.binary import BinarySystem

binary = BinarySystem(30,30)

print(binary.total_mass)
print(binary.chirp_mass)
print(binary.isco_frequency)
```

---

# Example 2 — Inspiral Evolution

```python
from src.gwmemory.pn import Inspiral

solver = Inspiral(binary)

time, frequency = solver.evolve_to_merger()
```

---

# Example 3 — Generate a Waveform

```python
from src.gwmemory.waveform import Waveform

wave = Waveform(time, frequency)

strain = wave.strain()
```

---

# Example 4 — Compute Energy Flux

```python
from src.gwmemory.energy import EnergyFlux

flux = EnergyFlux(binary, frequency)

energy = flux.radiated_energy(time)
```

---

# Example 5 — Compute Gravitational-Wave Memory

```python
from src.gwmemory.memory import Memory

memory = Memory(energy)

h_memory = memory.strain()

print(h_memory[-1])
```

---

# Complete Workflow

```python
from src.gwmemory.binary import BinarySystem
from src.gwmemory.pn import Inspiral
from src.gwmemory.waveform import Waveform
from src.gwmemory.energy import EnergyFlux
from src.gwmemory.memory import Memory

binary = BinarySystem(30,30)

solver = Inspiral(binary)

time, frequency = solver.evolve_to_merger()

wave = Waveform(time, frequency)

strain = wave.strain()

flux = EnergyFlux(binary, frequency)

energy = flux.radiated_energy(time)

memory = Memory(energy)

print(memory.strain()[-1])
```

This sequence represents the complete GWMemoryLab workflow:

Binary Parameters

↓

Inspiral Evolution

↓

Waveform Generation

↓

Energy Flux

↓

Radiated Energy

↓

Gravitational-Wave Memory