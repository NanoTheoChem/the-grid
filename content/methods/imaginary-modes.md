---
title: "Imaginary modes: artifact vs. instability"
tags:
  - phonons
  - diagnostics
  - level/2-advanced
level: 2
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

A negative $\omega^2$ (plotted as imaginary frequency) is either a **physical instability** — the
harmonic well is actually a double well, and the structure wants to distort along that eigenvector
toward a lower-symmetry phase — or a **numerical artifact**. The flowchart distinguishes them:
follow the eigenvector and see if a small distortion lowers the energy (real), or systematically
tighten the calculation and watch the mode (artifact).

Artifact sources, in rough order of how often they bite me: under-converged SCF or loose force
tolerances; a supercell too small for the force constants to decay; coarse $\mathbf q$/$\mathbf k$
mesh; ASR not enforced; and **basis-set incompleteness** — the lesson from monolayer 1T-SnSe₂,
where a spurious out-of-plane W mode near $-3$ THz traced to a minimal W basis missing
$f$-polarization and semicore $5s5p$, and vanished with a richer basis. The write-up of that case is
on the [blog](https://nanotheochem.github.io/blog/).

> [!abstract] Prerequisites
> [[methods/phonons-finite-displacement|finite displacement]] · [[physics/dynamical-matrix-asr|ASR]]

**Builds toward:** [[materials/snse2-wse2-heterostructure|SnSe₂/WSe₂]]
