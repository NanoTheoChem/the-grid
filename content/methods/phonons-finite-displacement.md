---
title: Phonons by finite displacement
tags:
  - phonons
  - workflow
  - phonopy
  - crystal
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

The supercell / frozen-phonon route (phonopy): displace symmetry-inequivalent atoms by a small
$\delta$, compute Hellmann–Feynman forces in a commensurate supercell, and assemble the force
constants by finite difference — the alternative to DFPT, and the one available when the code lacks
analytic perturbation theory (my CRYSTAL23 + phonopy setup). Symmetry reduces the displacement set;
the supercell must be large enough that the force constants decay inside it, which trades directly
against memory.

Correctness checklist I run every time: forces converged tightly enough that the FC noise floor is
below the acoustic-mode scale, `FC_SYMMETRY` / ASR re-imposed (see
[[physics/dynamical-matrix-asr|dynamical matrix & ASR]]), non-analytic LO–TO correction supplied for
polar systems, and a mesh-convergence check on the DOS/free energy. If a soft mode survives all of
that, it's plausibly real — go to [[methods/imaginary-modes|imaginary modes]].

> [!abstract] Prerequisites
> [[physics/dynamical-matrix-asr|dynamical matrix & ASR]] · [[methods/hellmann-feynman-forces|Hellmann–Feynman forces]] · [[mathematics/crystal-symmetry-groups|crystal symmetry]]

**Builds toward:** [[methods/imaginary-modes|imaginary modes]] · [[materials/snse2-wse2-heterostructure|SnSe₂/WSe₂]]
