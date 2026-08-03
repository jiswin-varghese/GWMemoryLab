# Validation

## Overview

The numerical algorithms and physical equations implemented in GWMemoryLab have been verified against standard results from gravitational-wave theory. Validation has been performed analytically, numerically, and through dedicated test programs.

The purpose of these tests is to ensure that the implementation accurately reproduces the expected leading-order behaviour of compact binary inspirals and the associated gravitational-wave memory.

---

# Binary System Validation

The BinarySystem module was verified by comparing the computed quantities with their analytical definitions.

Verified quantities include:

- Component masses
- Total mass
- Reduced mass
- Symmetric mass ratio
- Chirp mass
- ISCO frequency

All quantities agree with the standard analytical expressions.

---

# Post-Newtonian Inspiral Validation

The PN solver implements the leading-order inspiral equation

\[
\frac{df}{dt}
=
\frac{96}{5}
\pi^{8/3}
\left(
\frac{G\mathcal M}{c^3}
\right)^{5/3}
f^{11/3}.
\]

Validation consisted of

- Comparison with the analytical Newtonian solution
- Comparison between Euler and RK4 integration
- Verification that the frequency increases monotonically
- Verification that the evolution terminates at the Schwarzschild ISCO

The RK4 solver reproduces the analytical solution to machine precision.

---

# Numerical Integration

Two numerical integrators are implemented.

## Euler Method

The explicit Euler method is included primarily for comparison and educational purposes.

## Fourth-Order Runge-Kutta (RK4)

The RK4 solver is the default numerical integrator.

Validation against the analytical solution produced

- Maximum frequency error

```
2.039258 × 10⁻¹¹ Hz
```

- Mean frequency error

```
7.908341 × 10⁻¹² Hz
```

These errors are negligible for the intended applications of the package.

---

# Waveform Validation

The waveform module was validated by confirming

- continuous phase evolution
- increasing oscillation frequency (chirp)
- amplitude evolution proportional to

\[
A\propto f^{2/3}
\]

The generated waveform exhibits the expected inspiral chirp behaviour.

---

# Energy Flux Validation

The implemented luminosity

\[
\frac{dE}{dt}
=
\frac{32}{5}
\frac{c^5}{G}
\eta^2x^5
\]

was verified against the standard quadrupole formula.

Additional checks confirmed

- positive energy flux
- monotonic increase of cumulative radiated energy
- correct physical units

---

# Gravitational-Wave Memory Validation

The memory module implements

\[
h_{\rm mem}
=
\frac{4G\Delta E}{c^4D}.
\]

Validation confirmed

- zero initial memory
- monotonic growth during inspiral
- linear dependence on cumulative radiated energy
- inverse dependence on source distance

The implementation reproduces the expected leading-order scaling.

---

# Parameter Studies

Two parameter studies were performed.

## Mass-Ratio Study

The binary mass ratio was varied while keeping the total mass fixed.

The study confirmed

- systematic variation of the memory amplitude
- expected dependence on the symmetric mass ratio
- smooth numerical behaviour over the full parameter range

---

## Initial Frequency Study

The initial gravitational-wave frequency was varied while keeping the binary masses fixed.

The study demonstrated

- stable numerical evolution
- correct inspiral duration
- consistent final memory values
- expected dependence on the starting frequency

---

# Code Verification

The source code was reviewed to verify

- analytical equations
- numerical implementation
- SI unit consistency
- array dimensions
- numerical stability
- error handling
- documentation

All implemented equations were checked against the referenced literature.

---

# Test Programs

The following validation programs are included with the project.

| Test | Purpose |
|------|---------|
| test_binary.py | Binary parameter verification |
| test_pn.py | PN evolution tests |
| test_pn2.py | RK4 vs analytical solution |
| test_waveform.py | Waveform generation |
| test_energy.py | Energy flux calculation |
| test_memory.py | Memory calculation |
| mass_ratio_study.py | Mass-ratio parameter study |
| frequency_study.py | Initial-frequency parameter study |
| plot_results.py | Publication-quality figures |

---

# Validation Summary

The current version of GWMemoryLab has successfully passed

- Binary parameter validation
- ISCO verification
- Analytical PN verification
- RK4 numerical verification
- Waveform verification
- Energy flux verification
- Radiated energy verification
- Memory verification
- Parameter studies
- Unit consistency checks

The package is therefore considered validated for the leading-order inspiral model implemented in Version 1.0.