---
title: The Atlas
tags:
  - index
---

> [!abstract] What this is
> The whole GRID as one tree, ordered by **depth** instead of topic. Within each area,
> notes climb from foundations to the research frontier; "←" marks a prerequisite edge.
> This is the view the graph can't give you — link topology isn't the same as a learning order.

## Legend

**Levels** — `L0` foundations · `L1` core working knowledge · `L2` advanced / what I actually
use · `L3` open frontier. Defined in [[conventions]].
**Maturity** — 🌱 seedling (sparse, maybe wrong) · 🌿 growing · 🌳 evergreen (reasonably complete).

---

## Physics — [[physics/index|index]]

**L1 — core**
- 🌱 [[physics/dynamical-matrix-asr|Dynamical matrix & the acoustic sum rule]] — $D_{\alpha\beta}(\mathbf q)$, the eigenproblem for $\omega^2$, and where translational invariance lives
- 🌱 [[physics/dzyaloshinskii-moriya|Dzyaloshinskii–Moriya & exchange anisotropy]] — the antisymmetric part of $\mathbf J_{ij}$, canting, spiral/skyrmion stabilization
- 🌱 [[physics/mermin-wagner|Mermin–Wagner]] — why 2D magnetism needs a gap, and how anisotropy supplies it

**L2 — advanced**
- 🌳 [[physics/linear-spin-wave-theory|Linear spin-wave theory]] — Holstein–Primakoff → BdG → Colpa  ← [[physics/dzyaloshinskii-moriya|DMI]], [[mathematics/bogoliubov-de-gennes|BdG algebra]], [[physics/mermin-wagner|Mermin–Wagner]]
- 🌱 [[physics/exchange-tensors-from-dft|Exchange tensors from broken-symmetry DFT]] — the front end that feeds LSWT  ← [[methods/dft-plus-u|+U]], [[methods/hybrid-functionals|hybrids]], [[mathematics/greens-functions|LKAG/Green's functions]]

## Methods — [[methods/index|index]]

**L1 — core**
- 🌱 [[methods/dft-plus-u|DFT+U]] — Dudarev vs. Liechtenstein, double counting, choosing $U$
- 🌱 [[methods/hybrid-functionals|Hybrid functionals]] — PBE0 / HSE06, exact-exchange admixture, cost in LCAO vs. PW
- 🌱 [[methods/phonons-finite-displacement|Phonons by finite displacement]] — phonopy + CRYSTAL23, symmetry-reduced displacements, ASR/`FC_SYMMETRY`  ← [[physics/dynamical-matrix-asr|dynamical matrix]]

**L2 — advanced**
- 🌱 [[methods/density-driven-error|Density-driven error (DC-DFT)]] — splitting functional from density error; HF densities; the forces/MLIP angle
- 🌱 [[methods/imaginary-modes|Imaginary modes: artifact vs. instability]] — soft-mode double wells vs. under-convergence / basis incompleteness  ← [[methods/phonons-finite-displacement|finite displacement]]

## Mathematics — [[mathematics/index|index]]

**L0 — foundations**
- 🌱 [[mathematics/crystal-symmetry-groups|Crystal symmetry & space groups]] — little group of $\mathbf k$, irreps, symmetry-adapted modes

**L1 — core**
- 🌱 [[mathematics/bogoliubov-de-gennes|BdG & para-Hermitian diagonalization]] — the metric $g$, why naive diag fails, Colpa's route
- 🌱 [[mathematics/greens-functions|Green's functions & LKAG]] — spectral function, self-energy, exchange from infinitesimal rotations

## Materials & systems — [[materials/index|index]]

**L2 — advanced**
- 🌱 [[materials/snse2-wse2-heterostructure|SnSe₂/WSe₂ heterostructure]] — the phonon campaign, and the W-basis cautionary tale
- 🌱 [[materials/cri3-crsbr-magnets|CrI₃ and CrSBr]] — 2D FM vs. A-type AFM; a documented DFT-failure target

**L3 — frontier**
- 🌱 [[materials/flat-band-kekule|Flat-band & Kekulé models]] — α–T₃, flat-band self-interaction error as *the* systematic
