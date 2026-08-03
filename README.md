# GWMemoryLab

*A Python framework for modeling gravitational-wave inspiral, waveform generation, energy emission, and nonlinear gravitational-wave memory from compact binary mergers.*

---

## Author

**Jiswin Varghese**

---

## Overview

GWMemoryLab is an open-source research framework for studying gravitational-wave memory from compact binary mergers using physically motivated semi-analytic models.

The package implements the leading-order post-Newtonian (PN) inspiral evolution of non-spinning compact binaries, generates the corresponding gravitational-wave waveform, computes the radiated gravitational-wave energy, and estimates the nonlinear (Christodoulou) gravitational-wave memory.

The project is intended for research, education, and rapid prototyping in gravitational-wave astrophysics.

---

## Features

- Binary system representation
- Physical constants in SI units
- Chirp mass and symmetric mass ratio
- Leading-order (0PN) inspiral evolution
- Euler and fourth-order Runge-Kutta (RK4) integrators
- Analytical PN solution for validation
- Time-domain gravitational-wave waveform generation
- Leading-order gravitational-wave energy flux
- Cumulative radiated energy
- Leading-order nonlinear (Christodoulou) gravitational-wave memory
- Mass-ratio and frequency parameter studies
- Validation and test suite

---

## Physics Implemented

| Module | Description |
|---------|-------------|
| `constants.py` | Physical constants (SI units) |
| `binary.py` | Binary system parameters |
| `pn.py` | Leading-order post-Newtonian inspiral |
| `waveform.py` | Inspiral waveform generation |
| `energy.py` | Gravitational-wave energy flux |
| `memory.py` | Leading-order gravitational-wave memory |

---

## Physical Assumptions

The current implementation assumes:

- Circular binary orbit
- Non-spinning compact objects
- Leading-order (Newtonian, 0PN) approximation
- Quadrupole radiation
- Inspiral phase only
- Schwarzschild ISCO termination
- Leading-order nonlinear memory approximation

---

## Current Status

### Phase I – Physical Engine

- [x] Physical constants
- [x] Binary parameters
- [x] PN inspiral evolution
- [x] Euler integrator
- [x] RK4 integrator
- [x] Analytical PN solution
- [x] Oscillatory waveform
- [x] Energy flux
- [x] Radiated energy
- [x] Gravitational-wave memory
- [x] Validation tests
- [x] Documentation

---

## Validation

The current implementation has been validated through:

- Analytical comparison with the Newtonian PN solution
- Numerical verification of the RK4 integrator
- Verification of the Schwarzschild ISCO frequency
- Waveform consistency checks
- Energy conservation tests
- Gravitational-wave memory scaling studies
- Mass-ratio parameter studies
- Initial-frequency parameter studies

---

## Future Development

Planned extensions include:

- Higher-order PN corrections
- Spin effects
- Eccentric binaries
- Merger and ringdown waveform
- Detector response functions
- Polarization modes
- Cosmological distance calculations
- LIGO/Virgo/KAGRA data interfaces

---

## References

- Peters, P. C. & Mathews, J. (1963)
- Peters, P. C. (1964)
- Maggiore, M., *Gravitational Waves, Volume 1*
- Blanchet, L. (2014), *Living Reviews in Relativity*
- Christodoulou, D. (1991)
- Favata, M. (2009)

---

## License

This project is released under the MIT License.