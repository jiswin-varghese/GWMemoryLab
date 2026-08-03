# Changelog

All notable changes to this project will be documented in this file.

The format follows the principles of "Keep a Changelog" and semantic versioning.

---

## [1.0.0] - 2026-07

### Added

#### Core Physics
- Physical constants module
- Binary system representation
- Total mass, reduced mass, chirp mass and symmetric mass ratio
- Schwarzschild ISCO frequency

#### Inspiral Evolution
- Leading-order (0PN) Post-Newtonian inspiral solver
- Euler integrator
- Fourth-order Runge-Kutta (RK4) integrator
- Analytical Newtonian solution

#### Waveform
- Time-domain inspiral waveform generation
- Phase evolution
- Leading-order amplitude model

#### Energy
- Leading-order gravitational-wave energy flux
- Cumulative radiated energy

#### Memory
- Leading-order nonlinear (Christodoulou) gravitational-wave memory

#### Validation
- Binary parameter tests
- PN validation
- RK4 analytical comparison
- Waveform validation
- Energy validation
- Memory validation
- Mass-ratio study
- Initial-frequency study

#### Documentation
- Complete module documentation
- Class documentation
- Method documentation
- README
- Theory documentation
- Validation documentation

---

### Fixed

- Input validation for binary masses
- RK4 integration stability
- Waveform generation
- Numerical integration issues
- Documentation improvements

---

### Notes

This is the first public research version of GWMemoryLab implementing the leading-order inspiral and Christodoulou memory model.