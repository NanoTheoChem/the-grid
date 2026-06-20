---
title: Dzyaloshinskii–Moriya & exchange anisotropy
tags:
  - magnetism
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

The **antisymmetric** part of the $3\times3$ exchange tensor $\mathbf{J}_{ij}$, contributing
$\mathbf{D}_{ij}\cdot(\mathbf{S}_i\times\mathbf{S}_j)$ to the energy. It exists only when
inversion symmetry is broken on the $i$–$j$ bond and is first-order in spin–orbit coupling;
Moriya's rules fix the allowed direction of $\mathbf{D}_{ij}$ from the bond's local symmetry.
Physically it cants collinear order, twists ground states into spin spirals, and — competing
with symmetric exchange and an external field — stabilizes skyrmion lattices.

In the broken-symmetry DFT mapping, $\mathbf{D}_{ij}$ is extracted alongside the symmetric
anisotropy from the off-diagonal, antisymmetric components of the computed tensor; getting it
right is why the upstream calculation needs SOC and a functional that localizes the moments.
The micromagnetic counterpart is the DMI energy density $w_\mathrm{DM}=D\,\mathbf{m}\cdot(\nabla\times\mathbf{m})$
(bulk) or the interfacial Lifshitz-invariant form.

> [!abstract] Prerequisites
> Symmetric Heisenberg exchange and super-exchange · spin–orbit coupling

**Builds toward:** [[physics/linear-spin-wave-theory|LSWT]] (DMI gaps the magnon spectrum) · [[physics/exchange-tensors-from-dft|exchange tensors from DFT]] · [[materials/cri3-crsbr-magnets|2D magnets]]
