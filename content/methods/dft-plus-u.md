---
title: DFT+U
tags:
  - dft
  - method
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

A mean-field Hubbard correction to localized ($d$/$f$) subspaces, penalizing fractional
occupations to counter self-interaction-driven over-delocalization. Two common forms: the
**Liechtenstein** $U$ and $J$ on the full rotationally invariant interaction, and the simplified
**Dudarev** $U_\mathrm{eff}=U-J$ acting on $\mathrm{Tr}[\,n - n^2]$. The **double-counting** term
(FLL vs. AMF) is a genuine ambiguity, not a detail — it shifts where the correction bites.

Pitfalls I keep relearning: $U$ is not transferable across oxidation states or codes; the energy
landscape gains metastable orbital-occupation minima (occupation-matrix control helps); and $U$
can spuriously break symmetry. First-principles $U$ (linear response / cRPA) is the honest route
when the empirical value matters to the physics.

> [!abstract] Prerequisites
> [[methods/kohn-sham-dft|Kohn–Sham DFT]] · self-interaction error

**Builds toward:** [[physics/exchange-tensors-from-dft|exchange tensors from DFT]] · [[materials/cri3-crsbr-magnets|CrI₃/CrSBr]] · [[methods/density-driven-error|DC-DFT]]
