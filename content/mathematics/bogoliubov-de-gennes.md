---
title: BdG & para-Hermitian diagonalization
tags:
  - linear-algebra
  - bogoliubov
  - level/1-core
level: 1
status: seedling
date: 2026-01-20
---

> [!warning] 🌱 Seedling — sparse and possibly wrong.

A quadratic bosonic Hamiltonian doubled into particle–hole space is **para-Hermitian**: its
spectrum is defined not by ordinary diagonalization but by a transformation that preserves the
commutation algebra, i.e. is unitary with respect to the indefinite metric
$g=\mathrm{diag}(\mathbf 1_N,-\mathbf 1_N)$. Naively diagonalizing $\mathcal H(\mathbf k)$ gives the
wrong eigenvalues because it ignores $g$.

**Colpa's route** is the numerically safe one: positive-definiteness of $\mathcal H(\mathbf k)$ is
itself the stability test (fail → the reference state is not a minimum); Cholesky-factor
$\mathcal H = \mathbf K^\dagger \mathbf K$; diagonalize the *Hermitian* $\mathbf K g \mathbf K^\dagger$;
the physical frequencies are $g$ times its eigenvalues. The same structure governs fermionic BdG
(superconductivity) with $g\to\mathbb 1$ and a charge-conjugation constraint instead.

> [!abstract] Prerequisites
> Bosonic second quantization · Hermitian eigenproblems · Cholesky factorization

**Builds toward:** [[physics/linear-spin-wave-theory|LSWT]] (this is its §3–4)
