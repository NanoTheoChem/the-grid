---
title: Crystal symmetry & space groups
tags:
  - group-theory
  - symmetry
  - level/0-foundations
level: 0
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

The 230 space groups, their point-group quotients, and — the object that does the work in band and
phonon theory — the **little group** of a wavevector $\mathbf k$ (the subgroup leaving $\mathbf k$
invariant mod a reciprocal lattice vector). Its irreducible representations label degeneracies and
fix which band/mode contacts are symmetry-enforced vs. accidental, and supply the symmetry-adapted
basis that reduces a phonon or tight-binding problem to block-diagonal form.

This is why the [[physics/dynamical-matrix-asr|dynamical matrix]] has the degeneracies it does at
high-symmetry points, and why phonopy can get away with displacing only symmetry-inequivalent atoms.

**Builds toward:** [[physics/dynamical-matrix-asr|dynamical matrix]] · [[methods/phonons-finite-displacement|finite-displacement phonons]] · band degeneracy / topology
