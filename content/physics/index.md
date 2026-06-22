---
title: Physics
tags:
  - index
---

Condensed-matter physics and many-body methods. Organized by sub-area below; the depth of
each note is in its `level/*` tag, and [[atlas|The Atlas]] shows the whole ladder.

## Foundations
- [[physics/born-oppenheimer-pes|Born–Oppenheimer PES]] `L0` 🌳 — the full molecular Hamiltonian, adiabatic separation by mass ratio, and the PES as the root of the phonon branch

## Magnetism & spin dynamics
- [[physics/linear-spin-wave-theory|Linear spin-wave theory]] `L2` 🌳 — Holstein–Primakoff, the bosonic Hamiltonian, Colpa diagonalization
- [[physics/dzyaloshinskii-moriya|Dzyaloshinskii–Moriya & exchange anisotropy]] `L1` 🌳 — the antisymmetric $\mathbf D_{ij}\cdot(\mathbf S_i\times\mathbf S_j)$; Moriya's SOC mechanism & symmetry rules; canting/spiral/skyrmion stabilization
- [[physics/exchange-tensors-from-dft|Exchange tensors from broken-symmetry DFT]] `L2` 🌳 — decomposing $\mathbf J_{ij}$ into isotropic $J$ / DMI $\mathbf D$ / anisotropic $\boldsymbol\Gamma$; LKAG (TB2J) vs. four-state energy mapping; the SOC/+U caveats
- [[physics/mermin-wagner|Mermin–Wagner]] `L1` 🌳 — no continuous-symmetry order at $T>0$ in $d\le2$; the magnon IR divergence; anisotropy & dipolar loopholes; Ising/BKT contrasts

## Lattice dynamics
- [[physics/dynamical-matrix-asr|The dynamical matrix & the acoustic sum rule]] `L1` 🌳 — $D_{\alpha\beta}^{\kappa\kappa'}(\mathbf q)$, the $\omega^2$ eigenproblem, the translational ASR, the LO–TO non-analytic term
- [[physics/anharmonic-phonons-sscha|Anharmonic phonons — QHA, SCHA & the SSCHA]] `L2` 🌳 — cubic/quartic FCs, QHA vs SSCHA renormalization, the free-energy Hessian, finite-$T$ soft-mode stabilization
- [[physics/electron-phonon-coupling|Electron–phonon coupling]] `L2` 🌳 — $g_{mn\nu}(\mathbf k,\mathbf q)$, $\alpha^2F$ & $\lambda$, Allen–Heine–Cardona gap renormalization, phonon-limited mobility, Fröhlich + Wannier/EPW
- [[physics/chiral-phonons-te|Chiral phonons in tellurium]] `L3` 🌿 — phonon angular momentum, pseudo-angular-momentum selection rules, chiral space groups $P3_121$/$P3_221$
- [[methods/imaginary-modes|Imaginary modes: artifact vs. instability]] `L2` 🌳 — *(filed under methods; it's a workflow diagnostic)*

## Berry phase & topology
- [[physics/berry-phase-polarization|Berry phase & the modern theory of polarization]] `L2` 🌳 — Berry connection/curvature, KS–Vanderbilt polarization, the polarization quantum, $Z^*$ as a Berry-phase derivative, gateway to the Chern number

## Electronic structure / methods
- See [[methods/index|Methods]] for DC-DFT, +U, hybrids, and the self-interaction picture.
