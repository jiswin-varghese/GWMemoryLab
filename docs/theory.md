# Theory

## Introduction

GWMemoryLab implements a leading-order analytical and numerical model for the inspiral of compact binary systems and the associated gravitational-wave memory. The package is intended for research, teaching, and validation studies, providing a transparent implementation of the fundamental equations governing gravitational-wave emission.

The current version models the inspiral phase of non-spinning compact binaries using the Newtonian (0PN) post-Newtonian approximation and computes the oscillatory gravitational waveform, radiated energy, and nonlinear (Christodoulou) gravitational-wave memory.

---

# Physical Assumptions

The current implementation assumes:

- Circular binary orbits
- Non-spinning compact objects
- Point-mass approximation
- Leading-order (Newtonian, 0PN) post-Newtonian dynamics
- Quadrupole gravitational-wave emission
- Inspiral phase only
- Schwarzschild spacetime
- Termination at the Innermost Stable Circular Orbit (ISCO)

These assumptions make the model computationally efficient while preserving the dominant physical behaviour during the inspiral.

---

# Binary System

For component masses

\[
m_1,\qquad m_2,
\]

the total mass is

\[
M=m_1+m_2.
\]

The reduced mass is

\[
\mu=\frac{m_1m_2}{M}.
\]

The symmetric mass ratio is

\[
\eta=\frac{m_1m_2}{M^2}.
\]

The chirp mass is

\[
\mathcal M=\frac{(m_1m_2)^{3/5}}{(m_1+m_2)^{1/5}}.
\]

The chirp mass governs the inspiral rate and is the most accurately measured mass combination in gravitational-wave observations.

---

# Innermost Stable Circular Orbit (ISCO)

The inspiral evolution terminates at the Schwarzschild ISCO.

The corresponding gravitational-wave frequency is

\[
f_{\rm ISCO}
=
\frac{c^3}
{\pi6^{3/2}GM}.
\]

This frequency defines the end of validity of the inspiral model implemented in GWMemoryLab.

---

# Post-Newtonian Inspiral

The orbital evolution follows the leading-order post-Newtonian equation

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

GWMemoryLab provides

- Euler integration
- Fourth-order Runge-Kutta integration
- Analytical Newtonian solution

for validation.

---

# Waveform Generation

The gravitational-wave phase satisfies

\[
\frac{d\phi}{dt}=2\pi f.
\]

The waveform amplitude follows

\[
A\propto f^{2/3}.
\]

The time-domain strain is

\[
h(t)=A(t)\cos\phi(t).
\]

For visualization, the amplitude is normalized to unity.

---

# Energy Flux

The leading-order gravitational-wave luminosity is

\[
\frac{dE}{dt}
=
\frac{32}{5}
\frac{c^5}{G}
\eta^2x^5,
\]

where

\[
x=
\left(
\frac{\pi GMf}{c^3}
\right)^{2/3}.
\]

The cumulative radiated energy is obtained through numerical integration using the trapezoidal rule.

---

# Gravitational-Wave Memory

The leading-order nonlinear (Christodoulou) memory is approximated by

\[
h_{\rm mem}
=
\frac{4G\Delta E}
{c^4D},
\]

where

- \(\Delta E\) is the cumulative radiated gravitational-wave energy,
- \(D\) is the luminosity distance.

This provides the dominant scaling of the memory signal during inspiral.

---

# Numerical Methods

GWMemoryLab implements

- Explicit Euler method
- Fourth-order Runge-Kutta method
- Trapezoidal integration

The RK4 integrator was validated against the analytical Newtonian solution, showing excellent agreement.

---

# Limitations

The current implementation does not include

- Higher-order PN corrections
- Spins
- Orbital eccentricity
- Merger
- Ringdown
- Detector antenna response
- Polarization decomposition
- Cosmological effects

These features are planned for future releases.

---

# References

1. Peters, P. C., & Mathews, J. (1963). Physical Review.
2. Peters, P. C. (1964). Physical Review.
3. Blanchet, L. (2014). Living Reviews in Relativity.
4. Maggiore, M. *Gravitational Waves, Volume 1*.
5. Christodoulou, D. (1991). Physical Review Letters.
6. Favata, M. (2009). Classical and Quantum Gravity.