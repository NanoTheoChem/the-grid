---
title: Hybrid functionals
tags:
  - dft
  - method
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

Admix a fraction of exact (Hartree–Fock) exchange into a semilocal functional to partially cancel
self-interaction. **PBE0** uses a fixed 25% global fraction; **HSE06** range-separates the
exchange, keeping exact exchange short-range and PBE long-range with screening parameter
$\omega\approx0.2\ \text{Å}^{-1}$ — cheaper for solids and avoiding the slow convergence of the
bare HF exchange in metals/small-gap systems. Both improve band gaps and moment localization over
PBE, but remain *functional*-error prone and the mixing fraction is system-dependent.

A cost note that matters for my stack: in a Gaussian local-orbital code (CRYSTAL23) exact
exchange is comparatively cheap, so hybrids are routine; in plane-wave codes the exchange integrals
dominate and HSE's screening is what makes it tractable.

> [!abstract] Prerequisites
> Exchange–correlation functionals · [[methods/hartree-fock|Hartree–Fock exchange]]

**Builds toward:** [[physics/exchange-tensors-from-dft|exchange tensors from DFT]] · [[materials/flat-band-kekule|flat-band SIE]] · [[methods/density-driven-error|DC-DFT]]
