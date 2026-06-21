---
title: The dynamical matrix & the acoustic sum rule
tags:
  - phonons
  - lattice-dynamics
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

The harmonic phonon problem reduces to the eigenproblem
$\sum_{j\beta} D_{\alpha\beta}(\mathbf q)\, e_{j\beta} = \omega^2(\mathbf q)\, e_{i\alpha}$,
with the dynamical matrix the mass-weighted Fourier transform of the interatomic force constants
$\Phi_{i\alpha,j\beta}$. **Translational invariance** forces three acoustic branches to
$\omega\to0$ as $\mathbf q\to 0$; numerically this only holds if the force constants satisfy the
**acoustic sum rule** $\sum_j \Phi_{i\alpha,j\beta}=0$, which finite-difference forces violate at
the few-cm$^{-1}$ level and must be re-imposed (phonopy's `FC_SYMMETRY` / sum-rule enforcement).

For polar crystals the matrix is non-analytic at $\Gamma$: the long-range dipole field splits LO
from TO modes, restored by the non-analytic correction built from Born effective charges and the
electronic dielectric tensor — supplied by [[methods/dfpt-linear-response|DFPT linear response]] or,
equivalently, the [[physics/berry-phase-polarization|Berry-phase modern theory of polarization]].
Skipping it gives a spurious degeneracy at $\Gamma$.

> [!abstract] Prerequisites
> [[physics/born-oppenheimer-pes|Born–Oppenheimer PES]] · Harmonic approximation · [[mathematics/crystal-symmetry-groups|crystal symmetry]]

**Builds toward:** [[methods/phonons-finite-displacement|phonons by finite displacement]] · [[methods/imaginary-modes|imaginary modes]]
