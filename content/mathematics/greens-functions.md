---
title: Green's functions & LKAG
tags:
  - green-functions
  - many-body
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

The single-particle Green's function $G(\omega)=(\omega - H_0 - \Sigma(\omega))^{-1}$, its spectral
function $A(\omega)=-\tfrac1\pi\,\mathrm{Im}\,G$, and the self-energy $\Sigma$ as the container for
all interaction effects (Dyson equation). This is the language in which the **DMFT** context and
the magnetic-exchange extraction both live.

The **LKAG / magnetic force theorem** maps converged electronic structure onto Heisenberg exchange
by treating infinitesimal spin rotations as a perturbation: $J_{ij}$ comes out as an energy integral
over occupied states of products of intersite Green's functions and the on-site exchange splitting.
This is the machinery behind TB2J and the Green's-function branch of
[[physics/exchange-tensors-from-dft|exchange tensors from DFT]].

> [!abstract] Prerequisites
> Second quantization · perturbation theory

**Builds toward:** [[physics/exchange-tensors-from-dft|exchange tensors from DFT]]
