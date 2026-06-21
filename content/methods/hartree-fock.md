---
title: Hartree–Fock theory
tags:
  - electronic-structure
  - method
  - mean-field
  - exact-exchange
  - level/1-core
level: 1
status: evergreen
date: 2026-06-21
---

The variational mean-field theory of the interacting electron problem: the best single
**Slater determinant**. It is the wavefunction-side companion to [[methods/kohn-sham-dft|Kohn–Sham
DFT]] — both are self-consistent one-particle theories — but where KS-DFT folds exchange and
correlation into an approximate density functional, Hartree–Fock treats exchange **exactly** and
correlation **not at all**. That trade is the whole character of the method, and it makes HF the one
mean-field theory that is rigorously free of one-electron self-interaction.

## The single-determinant ansatz

Restrict the trial wavefunction of $N$ electrons to a single antisymmetrized product of orthonormal
spin-orbitals $\{\phi_i\}$,
$$
\Psi_\mathrm{HF}(\mathbf x_1,\dots,\mathbf x_N)
= \frac{1}{\sqrt{N!}}\,
\det\big[\phi_i(\mathbf x_j)\big]
= \frac{1}{\sqrt{N!}}\,
\begin{vmatrix}
\phi_1(\mathbf x_1) & \cdots & \phi_N(\mathbf x_1)\\
\vdots & \ddots & \vdots\\
\phi_1(\mathbf x_N) & \cdots & \phi_N(\mathbf x_N)
\end{vmatrix},
$$
with $\mathbf x = (\mathbf r,\sigma)$ a combined space–spin coordinate. The determinant enforces
fermionic antisymmetry by construction (it is the second-quantized state
$|\Phi\rangle = \hat a^\dagger_1\cdots\hat a^\dagger_N|0\rangle$; see
[[mathematics/second-quantization|second quantization]]). Minimizing the electronic Hamiltonian
$$
\hat H = \sum_i \hat h(i) + \tfrac12 \sum_{i\neq j} \frac{1}{|\mathbf r_i - \mathbf r_j|},
\qquad
\hat h = -\tfrac12 \nabla^2 + v_\mathrm{ext},
$$
over the orbitals — the external potential $v_\mathrm{ext}$ being the clamped-nuclei field of the
[[physics/born-oppenheimer-pes|Born–Oppenheimer PES]] — gives the Hartree–Fock energy
$$
E_\mathrm{HF} = \sum_i \langle i|\hat h|i\rangle
+ \tfrac12 \sum_{ij} \big( \langle ij|ij\rangle - \langle ij|ji\rangle \big),
$$
where $\langle ij|kl\rangle = \iint \phi_i^*(\mathbf x)\phi_j^*(\mathbf x')\,
|\mathbf r-\mathbf r'|^{-1}\,\phi_k(\mathbf x)\phi_l(\mathbf x')\,d\mathbf x\,d\mathbf x'$. The first
two-electron term is the **direct (Coulomb)** energy $J_{ij}=\langle ij|ij\rangle$; the second, the
**exchange** energy $K_{ij}=\langle ij|ji\rangle$, is a pure consequence of antisymmetry with no
classical analogue, and is nonzero only between like-spin orbitals.

## The Fock operator and the self-consistent field

Stationarity of $E_\mathrm{HF}$ under orthonormality-constrained variations
$\delta\phi_i$ yields the canonical **Hartree–Fock equations**, a set of one-electron eigenvalue
problems
$$
\hat f\,\phi_i = \varepsilon_i\,\phi_i,
\qquad
\hat f = \hat h + \sum_j \big( \hat J_j - \hat K_j \big),
$$
with the orbital energies $\varepsilon_i$ the Lagrange multipliers of the constraints. The **Fock
operator** $\hat f$ is an effective one-electron Hamiltonian: every electron moves in the average
(**mean**) field of all the others. The Coulomb operator is multiplicative,
$$
\hat J_j(\mathbf r)\,\phi_i(\mathbf r)
= \Big[ \int \frac{|\phi_j(\mathbf r')|^2}{|\mathbf r-\mathbf r'|}\,d\mathbf r' \Big]\,\phi_i(\mathbf r),
$$
the electrostatic potential of the charge density of orbital $j$; the **exchange operator** is
*non-local* (integral, state-dependent),
$$
\hat K_j(\mathbf r)\,\phi_i(\mathbf r)
= \Big[ \int \frac{\phi_j^*(\mathbf r')\,\phi_i(\mathbf r')}{|\mathbf r-\mathbf r'|}\,d\mathbf r' \Big]\,
\phi_j(\mathbf r).
$$
Because $\hat f$ depends on its own eigenfunctions through $\hat J$ and $\hat K$, the equations are
solved by iteration to **self-consistency** — the original self-consistent-field (SCF) procedure.
The non-locality of $\hat K$ is exactly what KS-DFT trades away for a multiplicative
$v_\mathrm{xc}(\mathbf r)$, and is the structural reason the HF self-energy
$\Sigma_\mathrm{HF}(\mathbf r,\mathbf r')$ is spatially non-local but frequency-*in*dependent.

## Exact cancellation of the Hartree self-interaction

The diagonal terms tell the decisive story. In the Coulomb sum the $i=j$ term is present —
$J_{ii}$ is the spurious electrostatic interaction of orbital $i$ with **itself**. But the exchange
sum contains the *same* diagonal term $K_{ii}=\langle ii|ii\rangle = J_{ii}$, and it enters with the
opposite sign. The self-Coulomb and self-exchange contributions cancel **identically**, term by term,
$$
J_{ii} - K_{ii} = 0 \qquad \text{for every } i,
$$
so no electron interacts with its own charge density. Hartree–Fock is therefore **rigorously
one-electron self-interaction-free**: it satisfies exactly the condition
$E_\mathrm{H}[n_i]+E_\mathrm{X}^\mathrm{exact}[n_i]=0$ — for a one-electron density $n_i$ — that approximate semilocal functionals violate.
This is precisely why HF supplies the reference against which the
[[methods/self-interaction-error|self-interaction error]] of density functionals is *defined*, and
why admixing a fraction of HF (exact) exchange is the mechanism by which
[[methods/hybrid-functionals|hybrid functionals]] partially undo it. The flip side, also part of the
SIE story: HF errs in the *opposite* direction on the many-electron problem — its $E(N)$ curve is
concave (over-localizing), the mirror of the convex semilocal error.

## Koopmans' theorem

If one assumes the orbitals of the $N$- and $(N\!-\!1)$-electron systems are identical — the
**frozen-orbital** approximation, neglecting relaxation — then removing an electron from occupied
orbital $i$ costs exactly $-\varepsilon_i$. Hence **Koopmans' theorem**:
$$
\varepsilon_i \approx -\,\mathrm{IP}_i, \qquad
\varepsilon_a \approx -\,\mathrm{EA}_a,
$$
the occupied orbital energy approximates the (negative) ionization potential and the virtual orbital
energy the (negative) electron affinity. The approximation benefits from a **cancellation of errors**:
orbital relaxation upon ionization *lowers* the true IP relative to $-\varepsilon_i$, while the
correlation energy that HF omits is larger in the $N$-electron system and *raises* it, the two
partially offsetting. This is unrelated to the Kohn–Sham "Koopmans / linearity" condition of the
[[methods/self-interaction-error|delocalization-error]] note, which is an exact condition on
$\partial E/\partial N$ rather than a frozen-orbital estimate.

## Correlation, defined by what HF misses

Because the determinant is the *exact* ground state only of a non-interacting (or mean-field)
Hamiltonian, $E_\mathrm{HF}$ is an upper bound to the true energy. Löwdin **defines** the
**correlation energy** as the remainder,
$$
E_\mathrm{corr} \equiv E_\mathrm{exact} - E_\mathrm{HF} \;<\; 0,
$$
i.e. everything beyond the best single determinant within a given one-particle basis. It is small in
magnitude (a percent or so of the total energy) but, as always, dominates the chemically relevant
energy *differences*. Recovering it is the business of post-HF methods (MP2, configuration
interaction, coupled cluster) and, by a different route, of the correlation functional in KS-DFT.
Note the terminology clash: "correlation" here is the Löwdin (single-determinant) definition; the
KS-DFT $E_\mathrm{c}$ is referenced to the *Kohn–Sham* determinant and additionally absorbs the
difference in kinetic energy, so the two are not numerically the same quantity.

## Roothaan–Hall: the practical SCF

Expanding the spatial orbitals in a finite atom-centred basis $\{\chi_\mu\}$,
$\phi_i = \sum_\mu C_{\mu i}\chi_\mu$ (LCAO), turns the integro-differential HF equations into the
**Roothaan–Hall** generalized matrix eigenvalue problem
$$
\mathbf F\,\mathbf C = \mathbf S\,\mathbf C\,\boldsymbol\varepsilon,
$$
with $\mathbf F$ the Fock matrix in the basis, $\mathbf C$ the MO coefficients, and $\mathbf S$ the
(non-orthogonal) overlap matrix $S_{\mu\nu}=\langle\chi_\mu|\chi_\nu\rangle$. Because $\mathbf F$
depends on $\mathbf C$ through the two-electron integrals, this is iterated to self-consistency. Two
spin treatments: **restricted HF (RHF)** forces $\alpha$ and $\beta$ electrons to share the same
spatial orbitals (correct for closed shells); **unrestricted HF (UHF)** gives the two spins separate
spatial orbitals, lowering the energy for open shells and bond dissociation at the cost of spin
contamination ($\langle \hat S^2\rangle$ no longer exact). The matrix structure here is the same that
the [[methods/kohn-sham-dft|Kohn–Sham]] SCF inherits with $\mathbf F$ replaced by the KS matrix — the
basis-mobility of $\{\chi_\mu\}$ is also what generates the Pulay force of
[[methods/hellmann-feynman-forces|Hellmann–Feynman forces]].

> [!abstract] Prerequisites
> [[physics/born-oppenheimer-pes|Born–Oppenheimer PES]] · [[mathematics/second-quantization|second quantization & Slater determinants]]

**Builds toward:** [[methods/kohn-sham-dft|Kohn–Sham DFT]] (the density-functional companion) · [[methods/hybrid-functionals|hybrid functionals]] (admixed exact exchange) · [[methods/gw-quasiparticle|GW]] ($\Sigma_\mathrm{HF}=iGv$ as the unscreened, no-$W$ limit) · [[methods/self-interaction-error|self-interaction error]]

> [!cite] Key references
> - **The self-consistent field** — D. R. Hartree, *Proc. Camb. Phil. Soc.* **24**, 89 (1928); V. Fock, *Z. Phys.* **61**, 126 (1930).
> - **The determinantal (antisymmetric) ansatz** — J. C. Slater, *Phys. Rev.* **35**, 210 (1930).
> - **Orbital energies as ionization potentials** — T. Koopmans, *Physica* **1**, 104 (1934).
> - **LCAO matrix SCF** — C. C. J. Roothaan, *Rev. Mod. Phys.* **23**, 69 (1951).
> - **Definition of correlation energy** — P.-O. Löwdin, *Adv. Chem. Phys.* **2**, 207 (1959).
