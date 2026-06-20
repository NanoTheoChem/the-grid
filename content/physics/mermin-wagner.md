---
title: Mermin–Wagner
tags:
  - magnetism
  - statistical-mechanics
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

No spontaneous breaking of a **continuous** symmetry in $d\le 2$ at any $T>0$ for short-range
interactions: the long-wavelength Goldstone modes (here, magnons with $\omega\sim k^2$ for a
ferromagnet) proliferate enough to destroy long-range order, because the fluctuation integral
$\int d^dk\,/\,\omega(k)$ diverges in the infrared. An isotropic 2D Heisenberg magnet therefore
cannot order at finite $T$.

The escape hatch is exactly why 2D magnetism exists experimentally: **anisotropy opens a gap** in
the magnon spectrum, cutting off the infrared divergence and permitting finite-$T_c$ order — the
story of [[materials/cri3-crsbr-magnets|CrI₃]]. This is the physical reason the upstream DFT must
capture anisotropy and DMI quantitatively, not just the isotropic $J$.

> [!abstract] Prerequisites
> Goldstone modes · spin-wave dispersion

**Builds toward:** [[physics/linear-spin-wave-theory|LSWT]] · [[materials/cri3-crsbr-magnets|2D magnets]]
