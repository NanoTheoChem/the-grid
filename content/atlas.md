---
title: The Atlas
tags:
  - index
---

> [!abstract] What this is
> The whole GRID as one tree, ordered by **depth** instead of topic. Within each area,
> notes climb from foundations to the research frontier; "←" marks a prerequisite edge.
> This is the view the graph can't give you — link topology isn't the same as a learning order.

## Legend

**Levels** — `L0` foundations · `L1` core working knowledge · `L2` advanced / what I actually
use · `L3` open frontier. Defined in [[conventions]].
**Maturity** — 🌱 seedling (sparse, maybe wrong) · 🌿 growing · 🌳 evergreen (reasonably complete).

---

## Physics — [[physics/index|index]]

**L0 — foundations**
- 🌳 [[physics/born-oppenheimer-pes|Born–Oppenheimer PES]] — $H = T_n+T_e+V_{ne}+V_{ee}+V_{nn}$, adiabatic separation in $\kappa=(m_e/M)^{1/4}$, the PES $E(\mathbf R)=E_\text{elec}+V_{nn}$ whose mass-weighted Hessian is the dynamical matrix; BO breakdown at conical intersections  ← prereqs foundational (many-electron Schrödinger eq. · Rayleigh–Ritz), written as prose

**L1 — core**
- 🌳 [[physics/dynamical-matrix-asr|Dynamical matrix & the acoustic sum rule]] — $D_{\alpha\beta}^{\kappa\kappa'}(\mathbf q)$ as the mass-weighted FT of $\Phi$, the $\omega^2$ eigenproblem, the translational ASR & its numerical enforcement, the LO–TO non-analytic term  ← [[physics/born-oppenheimer-pes|BO-PES]], [[methods/hellmann-feynman-forces|HF forces]], [[mathematics/crystal-symmetry-groups|crystal symmetry]]
- 🌱 [[physics/dzyaloshinskii-moriya|Dzyaloshinskii–Moriya & exchange anisotropy]] — the antisymmetric part of $\mathbf J_{ij}$, canting, spiral/skyrmion stabilization
- 🌱 [[physics/mermin-wagner|Mermin–Wagner]] — why 2D magnetism needs a gap, and how anisotropy supplies it

**L2 — advanced**
- 🌳 [[physics/linear-spin-wave-theory|Linear spin-wave theory]] — Holstein–Primakoff → BdG → Colpa  ← [[physics/dzyaloshinskii-moriya|DMI]], [[mathematics/bogoliubov-de-gennes|BdG algebra]], [[physics/mermin-wagner|Mermin–Wagner]]
- 🌱 [[physics/exchange-tensors-from-dft|Exchange tensors from broken-symmetry DFT]] — the front end that feeds LSWT  ← [[methods/dft-plus-u|+U]], [[methods/hybrid-functionals|hybrids]], [[mathematics/greens-functions|LKAG/Green's functions]]
- 🌳 [[physics/berry-phase-polarization|Berry phase & the modern theory of polarization]] — polarization as a Berry phase mod the quantum $e\mathbf R/\Omega$; $Z^*$ from the polarization side; gateway to topology  ← [[mathematics/tight-binding-bloch|tight-binding & Bloch]], [[mathematics/wannier-functions|Wannier functions]]
- 🌳 [[physics/anharmonic-phonons-sscha|Anharmonic phonons — QHA, SCHA & the SSCHA]] — QHA vs SSCHA; the free-energy Hessian (not $\boldsymbol\Phi$); finite-$T$ soft-mode stabilization  ← [[physics/dynamical-matrix-asr|dynamical matrix]], [[methods/imaginary-modes|imaginary modes]]
- 🌳 [[physics/electron-phonon-coupling|Electron–phonon coupling]] — $g_{mn\nu}(\mathbf k,\mathbf q)$, $\alpha^2F$ & $\lambda$, Allen–Heine–Cardona, Fröhlich + Wannier/EPW  ← [[physics/dynamical-matrix-asr|dynamical matrix]], [[methods/dfpt-linear-response|DFPT]], [[mathematics/wannier-functions|Wannier functions]]

**L3 — frontier**
- 🌿 [[physics/chiral-phonons-te|Chiral phonons in tellurium]] — phonon angular momentum & PAM selection rules; chiral space groups $P3_121$/$P3_221$  ← [[physics/dynamical-matrix-asr|dynamical matrix]], [[mathematics/crystal-symmetry-groups|crystal symmetry]]

## Methods — [[methods/index|index]]

**L0 — foundations**
- 🌳 [[methods/kohn-sham-dft|Kohn–Sham DFT]] — Hohenberg–Kohn theorems, the non-interacting KS mapping, $F=T_s+E_H+E_{xc}$ defining $E_{xc}$; small-but-decisive xc energy  ← [[physics/born-oppenheimer-pes|Born–Oppenheimer PES]], [[mathematics/second-quantization|second quantization]]

**L1 — core**
- 🌳 [[methods/hartree-fock|Hartree–Fock theory]] — best single determinant; $\hat J/\hat K$, exact cancellation of the Hartree self-interaction; Koopmans; Roothaan–Hall  ← [[physics/born-oppenheimer-pes|Born–Oppenheimer PES]], [[mathematics/second-quantization|second quantization]]
- 🌳 [[methods/xc-functionals-jacobs-ladder|XC functionals & Jacob's ladder]] — LSDA→GGA→meta-GGA (PBE, SCAN) anchored by exact constraints; semilocal-accuracy axis orthogonal to the SIE axis  ← [[methods/kohn-sham-dft|Kohn–Sham DFT]], [[methods/self-interaction-error|self-interaction error]]
- 🌱 [[methods/dft-plus-u|DFT+U]] — Dudarev vs. Liechtenstein, double counting, choosing $U$
- 🌱 [[methods/hybrid-functionals|Hybrid functionals]] — PBE0 / HSE06, exact-exchange admixture, cost in LCAO vs. PW
- 🌳 [[methods/phonons-finite-displacement|Phonons by finite displacement]] — the frozen-phonon supercell route: symmetry-reduced displacements, the supercell-vs-range tradeoff, ASR/`FC_SYMMETRY`, the phonopy + CRYSTAL23 workflow; contrasted with DFPT  ← [[physics/dynamical-matrix-asr|dynamical matrix]], [[methods/hellmann-feynman-forces|HF forces]], [[mathematics/crystal-symmetry-groups|crystal symmetry]]
- 🌳 [[methods/hellmann-feynman-forces|Hellmann–Feynman forces & the Pulay term]] — forces as the BO-PES gradient; electrostatic force theorem; Pulay term for atom-centred bases corrupts phonons  ← [[physics/born-oppenheimer-pes|Born–Oppenheimer PES]]
- 🌳 [[methods/self-interaction-error|Self-interaction & delocalization error]] — one- vs many-electron SIE; the convexity / flat-plane condition that +U, hybrids, DC-DFT all chase
- 🌳 [[methods/beyond-dft-ladder|The beyond-DFT ladder]] — which error each rung fixes; honest on +U-as-SIE-patch and FLL vs AMF  ← [[methods/self-interaction-error|SIE]], [[methods/dft-plus-u|+U]], [[methods/hybrid-functionals|hybrids]], [[methods/density-driven-error|DC-DFT]]

**L2 — advanced**
- 🌱 [[methods/density-driven-error|Density-driven error (DC-DFT)]] — splitting functional from density error; HF densities; the forces/MLIP angle
- 🌳 [[methods/imaginary-modes|Imaginary modes: artifact vs. instability]] — soft-mode artifact vs. true instability: ASR/basis-set artifacts, and the Born–Huang rotational + Huang vanishing-stress conditions for the 2D flexural (ZA) branch; worked through on monolayer SnSe₂  ← [[methods/phonons-finite-displacement|finite displacement]], [[physics/dynamical-matrix-asr|dynamical matrix & ASR]]
- 🌳 [[methods/dfpt-linear-response|DFPT & linear response]] — Sternheimer, the 2n+1 theorem, $Z^*$ + $\varepsilon_\infty$ as the LO–TO inputs  ← [[physics/dynamical-matrix-asr|dynamical matrix]]
- 🌳 [[methods/machine-learned-potentials|Machine-learned interatomic potentials]] — MACE/NequIP vs GAP/ACE; force/stress training; the DC-DFT data caveat  ← [[methods/density-driven-error|DC-DFT]]
- 🌿 [[methods/mlip-phonons|Phonons & anharmonicity from MLIPs]] — force constants from MLIPs, anharmonic sampling, density-driven poisoning of FCs  ← [[methods/machine-learned-potentials|MLIPs]], [[methods/phonons-finite-displacement|finite displacement]], [[methods/density-driven-error|DC-DFT]]
- 🌳 [[methods/gw-quasiparticle|GW & quasiparticles]] — $\Sigma = iGW$, $G_0W_0$ vs QSGW, the derivative-discontinuity gap; DMFT as context  ← [[mathematics/greens-functions|Green's functions]]

## Mathematics — [[mathematics/index|index]]

**L0 — foundations**
- 🌳 [[mathematics/second-quantization|Second quantization]] — Fock space & occupation numbers; fermionic CAR vs bosonic CCR; field operators; one-/two-body operators; normal ordering & Wick's theorem
- 🌳 [[mathematics/crystal-symmetry-groups|Crystal symmetry & space groups]] — the little group & star of $\mathbf k$, irreps and compatibility relations, Wyckoff site symmetry, and the symmetry-adapted normal-mode decomposition; the Herring test
- 🌳 [[mathematics/tight-binding-bloch|Tight-binding & Bloch's theorem]] — cell-periodic $u_{n\mathbf k}$, the LCAO secular equation $H(\mathbf k)c = E\,S(\mathbf k)c$, and the dynamical-matrix analogy

**L1 — core**
- 🌳 [[mathematics/bogoliubov-de-gennes|BdG & para-Hermitian diagonalization]] — the para-Hermitian metric $g$, why naive Hermitian diagonalization fails, Colpa's Cholesky route; positive-definiteness as the stability test  ← [[mathematics/second-quantization|second quantization]]
- 🌳 [[mathematics/greens-functions|Green's functions & LKAG]] — Lehmann/spectral $A(\omega)$, the Dyson equation & self-energy $\Sigma$, quasiparticle weight $Z$ vs. incoherent background, Matsubara; the LKAG exchange $J_{ij}$  ← [[mathematics/second-quantization|second quantization]]

**L2 — advanced**
- 🌳 [[mathematics/wannier-functions|Maximally-localized Wannier functions]] — $U(\mathbf k)$ gauge, $\Omega = \Omega_I + \tilde\Omega$ (Marzari–Vanderbilt), disentanglement, Wannier interpolation  ← [[mathematics/tight-binding-bloch|tight-binding & Bloch]], [[mathematics/crystal-symmetry-groups|crystal symmetry]]

## Materials & systems — [[materials/index|index]]

**L1 — core**
- 🌳 [[materials/perovskite-structure|Perovskite structure (ABX₃)]] — corner-sharing $BX_6$ aristotype; Goldschmidt $t$ & octahedral $\mu$; Glazer tilts; cubic→tetragonal→orthorhombic soft-mode transitions  ← [[mathematics/crystal-symmetry-groups|crystal symmetry]]

**L2 — advanced**
- 🌱 [[materials/snse2-wse2-heterostructure|SnSe₂/WSe₂ heterostructure]] — the phonon campaign, and the W-basis cautionary tale
- 🌱 [[materials/cri3-crsbr-magnets|CrI₃ and CrSBr]] — 2D FM vs. A-type AFM; a documented DFT-failure target
- 🌿 [[materials/perovskite-variants|Perovskite variants — double & antiperovskites]] — $A_2BB'X_6$ rock-salt B-site order ($Fm\bar3m$) & $X_3BA$ site inversion; Sr₂FeMoO₆, Mn₃GaN, Li₃OCl  ← [[materials/perovskite-structure|perovskite structure]], [[mathematics/crystal-symmetry-groups|crystal symmetry]]

**L3 — frontier**
- 🌱 [[materials/flat-band-kekule|Flat-band & Kekulé models]] — α–T₃, flat-band self-interaction error as *the* systematic
