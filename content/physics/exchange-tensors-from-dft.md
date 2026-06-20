---
title: Exchange tensors from broken-symmetry DFT
tags:
  - magnetism
  - dft
  - method
  - level/2-advanced
level: 2
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

The front end of the magnon pipeline: how to turn a spin-polarized electronic-structure
calculation into the tensors $\mathbf{J}_{ij}$, $\mathbf{D}_{ij}$, and single-ion $\mathbf{A}_i$
that the spin Hamiltonian needs. Two families: **energy mapping** (total energies of several
broken-symmetry / non-collinear configurations fit to the bilinear model — e.g. the four-state
method for each tensor component) and **Green's-function / LKAG** perturbation theory
(exchange from infinitesimal rotations of converged moments, as implemented in TB2J), covered in
[[mathematics/greens-functions|Green's functions & LKAG]].

The systematics are the whole game: the result inherits the functional's error in moment
localization and hybridization, so $U$ (if any), the exact-exchange fraction, and SOC are not
free choices. With a local-orbital code like CRYSTAL23 the energy-mapping route is natural; the
adapter that emits a SpinW/UppASD-ready tensor set is the deliverable.

> [!abstract] Prerequisites
> [[methods/dft-plus-u|DFT+U]] · [[methods/hybrid-functionals|hybrid functionals]] · [[mathematics/greens-functions|Green's functions & LKAG]] · broken-symmetry / non-collinear SCF

**Builds toward:** [[physics/linear-spin-wave-theory|LSWT]] · [[physics/dzyaloshinskii-moriya|DMI]]
