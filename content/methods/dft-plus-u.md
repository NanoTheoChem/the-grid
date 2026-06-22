---
title: DFT+U
tags:
  - dft
  - method
  - level/1-core
level: 1
status: evergreen
date: 2026-06-21
---

A cheap, local correction that bends an approximate exchange–correlation functional back toward
the right answer on a *chosen* localized subspace — usually the open $d$ or $f$ shell of a transition-metal
or rare-earth ion. The whole construction is a targeted patch for one disease,
[[methods/self-interaction-error|self-interaction / delocalization error]], applied only where that
disease bites hardest and a full hybrid or many-body treatment would be unaffordable. It is the
workhorse of correlated-oxide DFT, and also the method whose single tunable number — $U$ — is most
routinely abused.

## Why localized electrons need it

Semilocal functionals are **convex in fractional electron number**: they spuriously lower the energy
of a non-integer occupation, so an electron prefers to *delocalize* and smear its fractional charge
rather than sit as an integer on one site (this is the delocalization-error half of
[[methods/self-interaction-error|SIE]]). For dispersive $sp$ bands the error is mild and the
self-interaction is partly screened by the kinetic-energy gain of delocalization. For the
near-atomic $d/f$ manifold it is severe: those states are spatially compact, so the un-cancelled
self-Hartree repulsion of an electron with itself is large, and the curvature of $E(N)$ on the
subspace is strongly convex. The visible symptoms are the textbook failures of plain LDA/GGA on
correlated insulators — gaps far too small or absent, magnetic moments quenched, and the
charge-transfer / Mott insulators NiO, MnO, FeO, and CoO coming out metallic or as tiny-gap
semiconductors. The fix has to *raise* the energy of the partially-occupied, delocalized solution
relative to the integer-occupied, localized one — i.e. add back the missing on-site Coulomb
discontinuity. That is exactly what a Hubbard-like penalty does.

## The occupation matrix and its projector ambiguity

Everything is built on the **on-site occupation matrix**, the density matrix of the Kohn–Sham state
projected onto a set of localized orbitals $\lvert \phi^I_m\rangle$ (angular index $m$) on atom $I$:
$$
n^{I\sigma}_{mm'} = \sum_{\mathbf k v} f^\sigma_{\mathbf k v}\,
\langle \phi^I_{m'} \,\vert\, \psi^\sigma_{\mathbf k v}\rangle\,
\langle \psi^\sigma_{\mathbf k v}\,\vert\, \phi^I_{m}\rangle ,
$$
with $f^\sigma_{\mathbf k v}$ the occupations of the KS states $\psi^\sigma_{\mathbf k v}$. The
eigenvalues of $\mathbf n^{I\sigma}$ are sub-shell occupations in $[0,1]$; its trace is the total
spin-$\sigma$ count in the correlated shell. A fully occupied or empty shell has $\mathbf n$
**idempotent** ($\mathbf n^2 = \mathbf n$, eigenvalues $0$ or $1$); fractional eigenvalues measure
exactly the hybridization-induced departure from integer occupation that the correction targets.

The catch, and the reason no two codes agree on a number, is that **$\mathbf n$ is not an observable**
— it depends entirely on the choice of projector $\lvert \phi^I_m\rangle$. Common choices:

- **Atomic / pseudo-atomic orbitals** — the free-ion or pseudized $3d$ radial function. Simple, but
  the result depends on the (somewhat arbitrary) radial cutoff and normalization.
- **PAW / LAPW projectors** — the partial-wave projectors inside the augmentation sphere; tied to the
  sphere radius and the pseudopotential's reference configuration.
- **Wannier functions** — maximally-localized Wannier functions spanning the correlated manifold. The
  most physically defensible (they actually represent the in-solid orbital), and the natural choice
  when the same $\mathbf n$ feeds DMFT, but more work to construct.

Because a more diffuse projector captures less of the in-solid charge, the **same physical correction
requires a different numerical $U$** for each projector. A $U$ from one code's atomic projectors is
not portable to another's PAW projectors. The single most important hygiene rule in DFT+U is therefore
to *quote $U$ together with the projector that defines it*, and to compute $U$ with the same projector
it will be used with (below).

## The Dudarev functional (rotationally invariant, single $U_{\mathrm{eff}}$)

The form I reach for first, because it is rotationally invariant in the $d/f$ subspace and needs only
one number. Dudarev et al. fold $U$ and $J$ into a single $U_{\mathrm{eff}} = U - J$ and write a
correction that penalizes any departure from idempotency:
$$
E_U^{\mathrm{Dud}} = \frac{U_{\mathrm{eff}}}{2}\sum_{I\sigma}
\mathrm{Tr}\!\big[\mathbf n^{I\sigma}\big(\mathbf 1 - \mathbf n^{I\sigma}\big)\big]
= \frac{U_{\mathrm{eff}}}{2}\sum_{I\sigma}\sum_m \lambda^{I\sigma}_m\big(1-\lambda^{I\sigma}_m\big),
$$
where $\lambda^{I\sigma}_m$ are the eigenvalues of $\mathbf n^{I\sigma}$. The term vanishes for any
integer (idempotent) occupation and is maximal at half-filling $\lambda = \tfrac12$; minimizing the
total energy therefore **drives the eigenvalues toward $\{0,1\}$**, i.e. toward the localized,
integer-occupied solution. The corresponding potential is
$$
V^{I\sigma}_{mm'} = \frac{\partial E_U}{\partial n^{I\sigma}_{m'm}}
= U_{\mathrm{eff}}\Big(\tfrac12\delta_{mm'} - n^{I\sigma}_{mm'}\Big),
$$
a level shift that pushes occupied subspace states ($\lambda \to 1$) **down** by $\sim U_{\mathrm{eff}}/2$
and empty ones ($\lambda \to 0$) **up** by $\sim U_{\mathrm{eff}}/2$ — manufacturing precisely the
on-site gap (the would-be Hubbard $U$ splitting) that semilocal DFT failed to open. This is the form
that makes the SIE connection most transparent: $\mathrm{Tr}[\mathbf n - \mathbf n^2]$ is a local
**convexity penalty**, the subspace analogue of flattening the convex $E(N)$ curve, and it is exactly
the term I cite in the SIE note as DFT+U's contribution to piecewise-linearity restoration.

## The full Liechtenstein form ($U$ and $J$ separately)

The Dudarev functional is a spherical average; the more general **Liechtenstein–Anisimov–Zaanen**
construction keeps the full anisotropy of the on-site interaction. One writes the mean-field energy of
a screened multi-orbital Hubbard interaction on the subspace,
$$
E_{ee} = \tfrac12 \sum_{\{m\},\sigma\sigma'}
\Big[\langle m\,m''\,\vert V_{ee}\vert\, m'\,m'''\rangle\, n^{\sigma}_{mm'} n^{\sigma'}_{m''m'''}
- \delta_{\sigma\sigma'}\,\langle m\,m''\,\vert V_{ee}\vert\, m'''\,m'\rangle\, n^{\sigma}_{mm'} n^{\sigma}_{m''m'''}\Big],
$$
where the antisymmetric (exchange) second term acts only within a spin channel. The matrix elements
are expanded in **Slater integrals** $F^k$ via Gaunt coefficients (for $d$ electrons $k=0,2,4$; for
$f$ electrons also $k=6$), and the physically meaningful averages are
$$
U = F^0, \qquad J = \frac{F^2 + F^4}{14},
$$
with the *ratios* $F^4/F^2$ (and $F^6/F^4$) fixed close to their atomic values, so that specifying
$(U,J)$ determines the whole tensor. Keeping $U$ and $J$ separate matters when the **multipole /
Hund's-rule** structure is physics, not detail: orbital ordering, the relative stability of
high- vs. low-spin states, and the anisotropy of the exchange splitting all live in $J$ and in the
$k>0$ integrals that the Dudarev average discards. The price is the genuine
[[mathematics/crystal-symmetry-groups|symmetry]]-breaking freedom of a full $5\times5$ (or $7\times7$)
occupation matrix, which is also where DFT+U's notorious **metastable orbital-occupation minima** come
from: the SCF can converge to the wrong orbital ordering and sit there. Occupation-matrix control
(initializing and, if needed, constraining $\mathbf n$) is the standard remedy. In the limit where the
anisotropy is averaged away the Liechtenstein energy reduces to the Dudarev expression with
$U_{\mathrm{eff}} = U - J$ — the two are not rival theories, but the anisotropic form and its spherical
average.

## Double counting: FLL vs. AMF

Both functionals add a Hubbard energy *on top* of an approximate $E_{\mathrm{xc}}$ that **already
contains some of that interaction in an averaged way**. The added $E_U$ must therefore subtract a
**double-counting (DC)** term $E_{\mathrm{dc}}$ for the mean interaction the base functional already
holds:
$$
E_{\mathrm{DFT}+U} = E_{\mathrm{DFT}} + E_{ee}[\mathbf n] - E_{\mathrm{dc}}[N^\sigma],
$$
and because $E_{\mathrm{xc}}$ is not a Hubbard model there is **no exact $E_{\mathrm{dc}}$** — this is a
real ambiguity, not bookkeeping, and it changes where the correction bites. Two limits are in use:

- **Fully-localized limit (FLL / "around-atomic-limit").** Assumes the subspace is close to integer
  occupation, subtracting the atomic-limit mean-field energy
  $E_{\mathrm{dc}}^{\mathrm{FLL}} = \tfrac{U}{2}N(N-1) - \tfrac{J}{2}\sum_\sigma N^\sigma(N^\sigma-1)$,
  with $N^\sigma = \mathrm{Tr}\,\mathbf n^\sigma$. This is the limit implicitly built into the Dudarev
  functional, and the right choice for **localized, near-integer** systems: Mott and charge-transfer
  insulators, rare-earth $f$ shells. It maximally favours integer occupation and can *over*-localize.
- **Around-mean-field (AMF).** Subtracts the energy of a *uniformly* occupied shell (each orbital at the
  average filling $N^\sigma/(2l+1)$). Appropriate when the system is **weakly correlated / itinerant**
  and the occupations are genuinely close to uniform — early transition metals, metallic correlated
  systems — where FLL would spuriously open a gap.

FLL is the common default for insulating oxides; AMF (or interpolations between the two) is the safer
choice when the shell is far from integer filling. The DC choice can swing computed gaps and even the
sign of relative phase stabilities, so it is part of the *method specification*, not a hidden knob.

## $U$ is not universal — and how to fix it *ab initio*

The most important conceptual point: **there is no transferable $U$**. The effective $U$ depends on
(i) the projector that defines $\mathbf n$, (ii) the underlying functional (LDA vs. PBE vs. SCAN screen
differently), (iii) the structure and coordination (bond lengths, pressure, the chemical environment
set the screening), and (iv) the oxidation / spin state (the same element needs a different $U$ as,
e.g., a $+2$ vs. $+3$ cation). Taking a literature $U$ for "Fe in oxides" and reusing it across these
axes is the single most common methodological error. There are two principled, system-specific routes
to compute $U$ from first principles rather than fitting it to experiment:

- **Linear-response / constrained DFT (Cococcioni–de Gironcoli).** Define $U$ as the curvature the
  exact functional *should* have but the approximate one lacks. Apply a small potential shift
  $\alpha_I$ to the subspace on site $I$ and measure the occupation response. The bare (non-interacting,
  Kohn–Sham re-screening) and interacting responses are
  $\chi^0_{IJ} = \partial n_I/\partial \alpha_J\big|_{\mathrm{KS}}$ and
  $\chi_{IJ} = \partial n_I/\partial \alpha_J\big|_{\mathrm{scf}}$, and
  $$
  U_I = \big(\chi_0^{-1} - \chi^{-1}\big)_{II},
  $$
  the difference removing the trivial rehybridization so that what remains is the missing on-site
  electron–electron curvature. This is *internally consistent* — the $U$ is computed with the very
  projector and functional it will be used with — and it is the route I default to when the value
  matters to the physics. A subtlety: applied to the converged $+U$ ground state it should be iterated
  to self-consistency in $U$, since adding $U$ changes the screening that sets $U$.
- **Constrained RPA (cRPA).** Compute the *screened* on-site interaction directly as the partially-screened
  Coulomb interaction $W$ in which screening processes *within* the correlated subspace are explicitly
  excluded (so they are not double-counted by the subsequent Hubbard treatment):
  $U(\omega) = \langle \mathrm{P}\mathrm{P}\,\vert\, [\,1 - v\,\chi_{\mathrm{rest}}(\omega)\,]^{-1} v\,\vert\,\mathrm{P}\mathrm{P}\rangle$,
  with $\chi_{\mathrm{rest}}$ the polarizability of *everything but* the subspace. cRPA naturally yields
  the full frequency-dependent $U(\omega)$ and the inter-orbital matrix, and is the standard provider of
  the Hubbard parameters that feed DFT+DMFT. Its weak point is the partitioning when the correlated and
  screening manifolds are strongly entangled (e.g. $d$ bands overlapping the ligand $p$ band), where the
  disentanglement choice noticeably moves $U$.

Whichever route, the discipline is the same: a computed, projector-matched, state-specific $U$ — not a
borrowed constant — and an honest statement of the double-counting choice.

## What it is not

DFT+U is a static, on-site mean-field correction. It opens the right gaps and stabilizes the right
moments and orbital orderings for the price of a near-zero-cost addition to the SCF, which is why it is
the default for high-throughput correlated-oxide work and for supplying the starting point and the
Hubbard parameters to DMFT. But it carries **no frequency dependence and no dynamical correlation**:
it cannot produce a Mott transition driven by spectral-weight transfer, quasiparticle renormalization,
or satellite structure — those need the explicit self-energy of DMFT or
[[methods/gw-quasiparticle|GW]]. And because the correction lives on the chosen subspace, it
inherits all the projector and double-counting ambiguities above. It is the cheapest rung that breaks
the semilocal SIE barrier, and it is best understood as exactly that.

> [!abstract] Prerequisites
> [[methods/kohn-sham-dft|Kohn–Sham DFT]] · [[methods/xc-functionals-jacobs-ladder|XC functionals & Jacob's ladder]]

**Builds toward:** [[methods/self-interaction-error|self-interaction / delocalization error]] · [[methods/beyond-dft-ladder|the beyond-DFT ladder]] · [[physics/exchange-tensors-from-dft|exchange tensors from DFT]] (the $+U$-dependence of extracted $J_{ij}$) · [[methods/density-driven-error|density-driven error (DC-DFT)]]

> [!cite] Key references
> - **LDA+U, original** — V. I. Anisimov, J. Zaanen & O. K. Andersen, *Phys. Rev. B* **44**, 943 (1991).
> - **Rotationally-invariant (full $U,J$) form** — A. I. Liechtenstein, V. I. Anisimov & J. Zaanen, *Phys. Rev. B* **52**, R5467 (1995).
> - **Simplified single-$U_{\mathrm{eff}}$ (Dudarev) form** — S. L. Dudarev, G. A. Botton, S. Y. Savrasov, C. J. Humphreys & A. P. Sutton, *Phys. Rev. B* **57**, 1505 (1998).
> - **Linear-response $U$** — M. Cococcioni & S. de Gironcoli, *Phys. Rev. B* **71**, 035105 (2005).
> - **cRPA for the screened interaction** — F. Aryasetiawan, M. Imada, A. Georges, G. Kotliar, S. Biermann & A. I. Lichtenstein, *Phys. Rev. B* **70**, 195104 (2004).
> - **Double counting — around-mean-field (AMF)** — M. T. Czyżyk & G. A. Sawatzky, *Phys. Rev. B* **49**, 14211 (1994) (introduces the AMF double-counting form). The **fully-localized-limit (FLL)** / atomic-limit form belongs to the original LDA+U line — Anisimov, Zaanen & Andersen (1991) and Liechtenstein, Anisimov & Zaanen (1995), above.
