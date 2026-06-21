---
title: GW & quasiparticles
tags:
  - many-body
  - method
  - green-functions
  - spectroscopy
  - level/2-advanced
level: 2
status: evergreen
date: 2026-06-20
---

The GW approximation is the workhorse many-body method for **quasiparticle** spectra — the band
positions and fundamental gaps that Kohn–Sham eigenvalues systematically miss. It is the first term in
Hedin's expansion of the electron self-energy in the *screened* interaction $W$, and it lives in the
language of [[mathematics/greens-functions|single-particle Green's functions]].

## Self-energy $\Sigma = iGW$

The interacting Green's function obeys Dyson's equation $G = G_0 + G_0 \Sigma G$, with the self-energy
$\Sigma$ carrying all many-body exchange and correlation. Hedin's equations close exactly through the
vertex $\Gamma$; the **GW approximation sets $\Gamma = 1$**, giving
$$
\Sigma(\mathbf r,\mathbf r';\omega) = \frac{i}{2\pi}\int d\omega'\;
e^{i\omega' \eta}\, G(\mathbf r,\mathbf r';\omega+\omega')\, W(\mathbf r,\mathbf r';\omega'),
$$
i.e. $\Sigma = iGW$ — a screened-exchange-plus-Coulomb-hole self-energy. The screened interaction is
$W = \varepsilon^{-1} v$ with $v$ the bare Coulomb interaction and $\varepsilon$ the dielectric
function, computed in the random-phase approximation from the polarizability $P = -iGG$. The physical
content over Hartree–Fock (which is $\Sigma = iG v$, bare exchange) is exactly the **dynamical
screening** of the exchange hole — the dynamic-correlation piece of the spectrum.

The quasiparticle energies are the poles of $G$, i.e. the solutions of
$$
\varepsilon^\mathrm{QP}_{n\mathbf k} = \varepsilon^\mathrm{KS}_{n\mathbf k}
+ Z_{n\mathbf k}\,\big\langle \psi_{n\mathbf k} \big|\, \Sigma(\varepsilon^\mathrm{KS}_{n\mathbf k})
- V_\mathrm{XC} \,\big| \psi_{n\mathbf k}\big\rangle ,
$$
with the renormalization (quasiparticle weight) $Z_{n\mathbf k} = \big(1 - \partial_\omega
\mathrm{Re}\,\Sigma\big)^{-1} < 1$ accounting for spectral weight transferred to incoherent satellites.

## $G_0W_0$ vs self-consistency

**$G_0W_0$** evaluates $\Sigma$ once, perturbatively, on a fixed starting point $\{G_0, W_0\}$ taken
from a prior DFT (or HF) calculation, and applies the correction above as a one-shot shift. It is
cheap and accurate for many $sp$ semiconductors, but it is **starting-point dependent**: the result
inherits the wavefunctions and the screening of the underlying functional, so $G_0W_0$@PBE,
$G_0W_0$@HSE, and $G_0W_0$@HF differ — sometimes substantially for localized states and $d$/$f$
systems, where PBE's delocalization error contaminates both $G_0$ and the screening in $W_0$.

Removing the dependence requires **self-consistency**:

- **Eigenvalue-self-consistent GW** ($\mathrm{ev}$-$GW$) updates the energies in $G$ (and optionally
  $W$) to convergence, keeping the DFT wavefunctions — cheap, removes the energy starting-point
  dependence but not the orbital one.
- **Quasiparticle self-consistent GW (QSGW)** constructs an optimal static non-local exchange–correlation
  potential whose eigenstates best reproduce the GW quasiparticles, iterating *both* energies and
  wavefunctions to a starting-point-independent fixed point. More expensive, and tends to slightly
  *overestimate* gaps because the RPA $W$ is under-screened — it omits the electron–hole (excitonic)
  vertex that would enhance the screening — often corrected pragmatically by reintroducing an
  electron–hole vertex in $W$ (or the empirical $0.8\Sigma$ scaling).

## Quasiparticle gaps and the derivative discontinuity

The reason Kohn–Sham gaps are *not* the fundamental gap is the **derivative discontinuity** $\Delta_{xc}$
of the exact functional: the true gap $E_g = I - A = E_g^\mathrm{KS} + \Delta_{xc}$, and even the exact
KS gap misses $\Delta_{xc}$, which semilocal functionals set to zero. GW supplies precisely this missing
piece — the self-energy is non-local and frequency-dependent, exactly the structure $V_\mathrm{XC}$
lacks — so the GW gap is the quasiparticle (photoemission/inverse-photoemission) gap, the physically
correct $I - A$, not an optical gap (excitonic binding requires solving the Bethe–Salpeter equation on
top). This is the same exact condition that the [[methods/self-interaction-error|delocalization-error]]
discussion frames as restoring piecewise linearity, now seen in the spectrum: the integer-$N$
discontinuity *is* the gap.

## DMFT — the local-correlation neighbour (context)

GW captures *dynamic, non-local but weak-coupling* correlation through RPA screening; it does **not**
capture *strong, local* correlation — Mott physics, multiplets, heavy-fermion behaviour — because the
$\Gamma=1$ (RPA) closure misses the local vertex. That regime is the province of **dynamical mean-field
theory (DMFT)**, which solves a local interacting impurity problem with a full frequency-dependent
self-energy $\Sigma(\omega)$ but neglects its $\mathbf k$-dependence — complementary to GW's
$\mathbf k$-dependent-but-static-vertex content. The two are unified in **GW+DMFT**, with GW supplying
the non-local screened exchange and DMFT the local correlations. Here DMFT is *context only*: the
self-energy / spectral-function machinery is developed in
[[mathematics/greens-functions|Green's functions & LKAG]], and there is no standalone DMFT note in this
map by design.

> [!abstract] Prerequisites
> [[mathematics/greens-functions|Green's functions & LKAG]] · [[methods/hartree-fock|Hartree–Fock]] · the RPA dielectric function · [[methods/kohn-sham-dft|Kohn–Sham DFT]] as the GW starting point

**Builds toward:** [[methods/beyond-dft-ladder|the beyond-DFT ladder]] · [[physics/exchange-tensors-from-dft|exchange tensors from DFT]]

> [!cite] Key references
> - **The GW approximation** — L. Hedin, *Phys. Rev.* **139**, A796 (1965); M. S. Hybertsen & S. G. Louie, *PRB* **34**, 5390 (1986); review: D. Golze, M. Dvorak & P. Rinke, *Front. Chem.* **7**, 377 (2019).
> - **Self-consistency / QSGW** — M. van Schilfgaarde, T. Kotani & S. Faleev, *PRL* **96**, 226402 (2006); M. Shishkin & G. Kresse, *PRB* **75**, 235102 (2007).
> - **Quasiparticle gap & derivative discontinuity** — J. P. Perdew & M. Levy, *PRL* **51**, 1884 (1983); L. J. Sham & M. Schlüter, *PRL* **51**, 1888 (1983); optical gap / BSE: M. Rohlfing & S. G. Louie, *PRB* **62**, 4927 (2000).
> - **GW+DMFT** — S. Biermann, F. Aryasetiawan & A. Georges, *PRL* **90**, 086402 (2003).
