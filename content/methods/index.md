---
title: Methods
tags:
  - index
---

Practical DFT and beyond — the machinery behind the physics. What I run, why, and where it lies
to you. Depth is in each `level/*` tag; [[atlas|The Atlas]] has the full ladder.

## Functionals & corrections
- [[methods/dft-plus-u|DFT+U]] `L1` 🌱 — Hubbard correction, double counting, choosing $U$
- [[methods/hybrid-functionals|Hybrid functionals]] `L1` 🌱 — PBE0 / HSE06, exact exchange, cost in LCAO vs. PW
- [[methods/density-driven-error|Density-driven error (DC-DFT)]] `L2` 🌱 — separating functional error from density error

## Beyond-DFT & correlation
- [[methods/self-interaction-error|Self-interaction & delocalization error]] `L1` 🌳 — one- vs many-electron SIE; convexity / flat-plane condition
- [[methods/beyond-dft-ladder|The beyond-DFT ladder]] `L1` 🌳 — which error each rung fixes; +U vs hybrids vs GW vs DMFT vs DC-DFT
- [[methods/gw-quasiparticle|GW & quasiparticles]] `L2` 🌳 — $\Sigma = iGW$, $G_0W_0$ vs QSGW, quasiparticle gaps & the derivative discontinuity

## Lattice dynamics workflows
- [[methods/phonons-finite-displacement|Phonons by finite displacement]] `L1` 🌱 — phonopy + CRYSTAL23, supercells, ASR
- [[methods/imaginary-modes|Imaginary modes: artifact vs. instability]] `L2` 🌱 — the diagnostic flowchart
- [[methods/dfpt-linear-response|DFPT & linear response]] `L2` 🌳 — Sternheimer, 2n+1, $Z^*$ & $\varepsilon_\infty$ for LO–TO; vs finite displacement

## Machine-learned potentials
- [[methods/machine-learned-potentials|Machine-learned interatomic potentials]] `L2` 🌳 — MACE/NequIP vs GAP/ACE, force/stress training, active learning, extrapolation failure
- [[methods/mlip-phonons|Phonons & anharmonicity from MLIPs]] `L2` 🌿 — force constants + anharmonic sampling from MLIPs; the DC-DFT caveat
