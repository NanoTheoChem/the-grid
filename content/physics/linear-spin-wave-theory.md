---
title: Linear spin-wave theory
tags:
  - magnetism
  - spin-waves
  - method
  - level/2-advanced
level: 2
status: evergreen
date: 2026-01-20
---

> [!abstract] Prerequisites
> [[mathematics/bogoliubov-de-gennes|BdG & para-Hermitian diagonalization]] · [[physics/dzyaloshinskii-moriya|DMI & exchange anisotropy]] · [[physics/mermin-wagner|Mermin–Wagner]]

How to get from a classical magnetic ground state and a set of exchange tensors to a
**magnon dispersion** $\omega_\nu(\mathbf{k})$, at the harmonic (linear) level. This is the
back end of the pipeline I'm building: CRYSTAL23 hybrid+SOC → exchange tensors → LSWT.

## 1. The spin Hamiltonian

Start from a general bilinear spin model on a lattice,

$$
\mathcal{H} = \frac{1}{2}\sum_{i\neq j}\, \mathbf{S}_i^{\!\top}\, \mathbf{J}_{ij}\, \mathbf{S}_j
\;+\; \sum_i \mathbf{S}_i^{\!\top}\,\mathbf{A}_i\,\mathbf{S}_i ,
$$

where $\mathbf{J}_{ij}$ is a $3\times3$ exchange tensor whose symmetric traceless part is the
anisotropic (Kitaev/$\Gamma$) exchange, whose antisymmetric part encodes the
**Dzyaloshinskii–Moriya** interaction $\mathbf{D}_{ij}$ via
$\tfrac{1}{2}(J_{ij}^{\alpha\beta}-J_{ij}^{\beta\alpha}) = \epsilon^{\alpha\beta\gamma}D_{ij}^{\gamma}$,
and $\mathbf{A}_i$ is single-ion anisotropy. These are exactly the tensors a
broken-symmetry hybrid+SOC calculation gives you — see [[physics/exchange-tensors-from-dft|exchange tensors from DFT]].

## 2. Local frames and Holstein–Primakoff

Let the classical ground state assign each spin a direction $\hat{\mathbf{n}}_i$ (collinear or
not). Rotate into a **local frame** $R_i$ such that the new $\hat z_i'$ points along
$\hat{\mathbf{n}}_i$, then apply the Holstein–Primakoff transformation to large $S$:

$$
\begin{aligned}
S_i^{z'} &= S - a_i^\dagger a_i, \\
S_i^{+'} &= \sqrt{2S}\,\Big(1 - \tfrac{a_i^\dagger a_i}{2S}\Big)^{1/2} a_i \;\approx\; \sqrt{2S}\,a_i, \\
S_i^{-'} &= \sqrt{2S}\,a_i^\dagger \Big(1 - \tfrac{a_i^\dagger a_i}{2S}\Big)^{1/2} \;\approx\; \sqrt{2S}\,a_i^\dagger,
\end{aligned}
$$

with $[a_i,a_j^\dagger]=\delta_{ij}$. **Linear** spin-wave theory keeps terms up to quadratic in
the bosons; the $1/S$ expansion parameter makes this controlled for large $S$. Substituting and
keeping $\mathcal{O}(S)$ (classical energy), $\mathcal{O}(S^{1/2})$ (must vanish — it does iff
$\hat{\mathbf{n}}_i$ is a stationary point), and $\mathcal{O}(S^0)$ (the magnons):

$$
\mathcal{H} \approx E_{\text{cl}} + \tfrac{1}{2}\sum_{ij}\Big[
A_{ij}\,a_i^\dagger a_j + A_{ij}^\ast\, a_i a_j^\dagger
+ B_{ij}\, a_i^\dagger a_j^\dagger + B_{ij}^\ast\, a_i a_j \Big].
$$

The **anomalous** $B_{ij}$ terms are nonzero for antiferromagnets, frustrated, or non-collinear
orders — that is what forces the Bogoliubov machinery below.

## 3. Fourier transform → BdG form

With $N$ magnetic sublattices, Fourier transforming gives a quadratic boson Hamiltonian in
Bogoliubov–de Gennes (particle–hole doubled) form,

$$
\mathcal{H} = E_0 + \frac{1}{2}\sum_{\mathbf{k}} \boldsymbol{\Psi}_{\mathbf{k}}^{\dagger}\,
\mathcal{H}(\mathbf{k})\, \boldsymbol{\Psi}_{\mathbf{k}},
\qquad
\boldsymbol{\Psi}_{\mathbf{k}} =
\begin{pmatrix} a_{1\mathbf{k}} \\ \vdots \\ a_{N\mathbf{k}} \\ a_{1,-\mathbf{k}}^{\dagger} \\ \vdots \\ a_{N,-\mathbf{k}}^{\dagger}\end{pmatrix},
\quad
\mathcal{H}(\mathbf{k}) = \begin{pmatrix} \mathbf{A}(\mathbf{k}) & \mathbf{B}(\mathbf{k}) \\ \mathbf{B}^{\dagger}(\mathbf{k}) & \mathbf{A}^{\top}(-\mathbf{k}) \end{pmatrix},
$$

a $2N\times2N$ para-Hermitian "grand dynamical matrix."

## 4. Colpa diagonalization (do it right)

You cannot just diagonalize $\mathcal{H}(\mathbf{k})$ — the transformation must preserve bosonic
commutation, i.e. be **para-unitary** with respect to
$g=\mathrm{diag}(\mathbf{1}_N,-\mathbf{1}_N)$. The linear algebra is in
[[mathematics/bogoliubov-de-gennes|BdG & para-Hermitian diagonalization]]; the recipe
([Colpa's method](https://doi.org/10.1016/0378-4371(78)90160-7)):

1. Check $\mathcal{H}(\mathbf{k})\succ 0$ (positive definite). If not, your assumed ground state is unstable — a real, useful diagnostic.
2. Cholesky factorize $\mathcal{H}(\mathbf{k}) = \mathbf{K}^{\dagger}\mathbf{K}$.
3. Diagonalize the **Hermitian** matrix $\mathbf{K} g \mathbf{K}^{\dagger} = \mathbf{U}\,\mathrm{diag}(\boldsymbol{\lambda})\,\mathbf{U}^{\dagger}$.
4. The magnon energies are $\omega_{\nu}(\mathbf{k}) = (g\boldsymbol{\lambda})_{\nu}$ for the $N$ positive eigenvalues; the paraunitary $\mathbf{T}$ satisfying $\mathbf{T}^{\dagger}\mathcal{H}\mathbf{T}=\mathrm{diag}(\boldsymbol{\omega},\boldsymbol{\omega})$ and $\mathbf{T}^{\dagger} g\,\mathbf{T}=g$ is $\mathbf{T}=\mathbf{K}^{-1}\mathbf{U}\,(g\,\mathrm{diag}(\boldsymbol{\lambda}))^{1/2}$.

## 5. Why this matters for DFT

For a Heisenberg ferromagnet this all collapses to the familiar
$\omega(\mathbf{k}) = \tfrac{2}{\hbar}\big[J(0)-J(\mathbf{k})\big]S$. The point of the full
tensorial LSWT is that **anisotropy and DMI enter the dispersion**, gap the Goldstone mode (and
[[physics/mermin-wagner|sidestep Mermin–Wagner]] in 2D), and are precisely the quantities semilocal DFT
and DFT+U get wrong. Feeding hybrid+SOC exchange tensors into this engine is the whole bet.

---
**See also:** [[physics/index|Physics index]] · [[physics/exchange-tensors-from-dft|exchange tensors from broken-symmetry DFT]]

> [!cite] Key references
> - Toth & Lake, *J. Phys.: Condens. Matter* **27**, 166002 (2015) — SpinW.
> - Colpa, *Physica A* **93**, 327 (1978) — paraunitary diagonalization.
