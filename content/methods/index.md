---
title: Methods
tags:
  - index
---

Practical DFT and beyond — the machinery behind the physics. What I run, why, and where it lies
to you. Depth is in each `level/*` tag; [[atlas|The Atlas]] has the full ladder.

## Foundations
- [[methods/kohn-sham-dft|Kohn–Sham DFT]] `L0` 🌳 — HK theorems, the non-interacting mapping, $F=T_s+E_H+E_{xc}$; $E_{xc}$ small but decisive
- [[methods/hartree-fock|Hartree–Fock theory]] `L1` 🌳 — single determinant, Fock operator, exact-exchange SIE cancellation, Koopmans, Roothaan–Hall

## Functionals & corrections
- [[methods/xc-functionals-jacobs-ladder|XC functionals & Jacob's ladder]] `L1` 🌳 — LSDA/GGA/meta-GGA, exact constraints; the semilocal axis is orthogonal to the SIE axis
- [[methods/dft-plus-u|DFT+U]] `L1` 🌳 — Dudarev $U_{\mathrm{eff}}$ vs. Liechtenstein $U,J$; occupation matrix & projector ambiguity; FLL vs. AMF double counting; linear-response / cRPA $U$
- [[methods/hybrid-functionals|Hybrid functionals]] `L1` 🌳 — adiabatic connection; PBE0 ($\tfrac14$ EXX) vs. HSE range separation ($\omega$); gaps as partial SIE cancellation; Fock-exchange / $k$-mesh cost
- [[methods/density-driven-error|Density-driven error (DC-DFT)]] `L2` 🌱 — separating functional error from density error

## Beyond-DFT & correlation
- [[methods/self-interaction-error|Self-interaction & delocalization error]] `L1` 🌳 — one- vs many-electron SIE; convexity / flat-plane condition
- [[methods/beyond-dft-ladder|The beyond-DFT ladder]] `L1` 🌳 — which error each rung fixes; +U vs hybrids vs GW vs DMFT vs DC-DFT
- [[methods/gw-quasiparticle|GW & quasiparticles]] `L2` 🌳 — $\Sigma = iGW$, $G_0W_0$ vs QSGW, quasiparticle gaps & the derivative discontinuity

## Lattice dynamics workflows
- [[methods/hellmann-feynman-forces|Hellmann–Feynman forces & the Pulay term]] `L1` 🌳 — forces as the PES gradient; electrostatic force theorem; the Pulay caveat for atom-centred bases
- [[methods/phonons-finite-displacement|Phonons by finite displacement]] `L1` 🌳 — phonopy + CRYSTAL23 supercell route, symmetry-reduced displacements, the supercell-vs-range tradeoff, ASR/`FC_SYMMETRY`; vs DFPT
- [[methods/imaginary-modes|Imaginary modes: artifact vs. instability]] `L2` 🌳 — artifact vs. true instability: ASR/basis artifacts, plus the Born–Huang rotational & Huang vanishing-stress conditions for the 2D flexural (ZA) branch
- [[methods/dfpt-linear-response|DFPT & linear response]] `L2` 🌳 — Sternheimer, 2n+1, $Z^*$ & $\varepsilon_\infty$ for LO–TO; vs finite displacement

## Machine-learned potentials
- [[methods/machine-learned-potentials|Machine-learned interatomic potentials]] `L2` 🌳 — MACE/NequIP vs GAP/ACE, force/stress training, active learning, extrapolation failure
- [[methods/mlip-phonons|Phonons & anharmonicity from MLIPs]] `L2` 🌿 — force constants + anharmonic sampling from MLIPs; the DC-DFT caveat
