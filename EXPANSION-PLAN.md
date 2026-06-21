# THE GRID — Expansion Plan (12 notes)

Finalized topic-map expansion. Twelve new notes across two dependency waves,
weighted toward the program's strengths (solids, phonons, MLIPs, DC-DFT) and
rebalancing `physics` away from being magnetism-heavy and thin on lattice
dynamics.

Each note below is listed as **`slug`** · level · one-line scope, followed by its
prerequisite edges. Prereq edges that resolve to wiki notes are given as
wikilinks (full path from content root); foundational prerequisites with no note
are listed as plain text.

This is a plan, not content. No `content/` notes are authored yet.

---

## Mathematics (upstream — Wave 1)

- **`mathematics/tight-binding-bloch`** · L0 · Bloch theorem, LCAO/tight-binding band eigenproblem, and the lattice-dynamics analogy; the foundation many prereq callouts currently point at as prose.
  - Prereqs: linear algebra of periodic Hamiltonians *(foundational, no note)*

- **`mathematics/wannier-functions`** · L2 · Maximally-localized Wannier functions, gauge freedom, the spread functional, and Wannier interpolation; the substrate for EPC interpolation and the LKAG/TB2J branch.
  - Prereqs: `[[mathematics/tight-binding-bloch|tight-binding & Bloch]]` · `[[mathematics/crystal-symmetry-groups|crystal symmetry]]`

## Methods (upstream — Wave 1)

- **`methods/self-interaction-error`** · L1 · One- vs many-electron self-interaction / delocalization error; piecewise-linearity / convexity condition (Perdew–Zunger, Yang); fractional charge and spin. The concept hub that `+U`, hybrids, DC-DFT, and flat-band all currently invoke but never define.
  - Prereqs: Kohn–Sham DFT, exchange–correlation functionals *(foundational)*

- **`methods/dfpt-linear-response`** · L2 · Density-functional perturbation theory — Sternheimer equation, the 2n+1 theorem, and Born effective charges + ε∞ as DFPT byproducts (the LO–TO inputs the ASR note needs); contrasted with finite displacement.
  - Prereqs: Kohn–Sham DFT, perturbation theory *(foundational)*
  - Sibling: `[[methods/phonons-finite-displacement|phonons by finite displacement]]`
  - Feeds: `[[physics/dynamical-matrix-asr|dynamical matrix & ASR]]`

- **`methods/machine-learned-potentials`** · L2 · Machine-learned interatomic potentials — equivariant message-passing (MACE/NequIP) vs descriptor-based (GAP/ACE), energy/force/stress training, active learning, and extrapolation failure modes.
  - Prereqs: Born–Oppenheimer potential-energy surface *(foundational)*
  - Ties: `[[methods/density-driven-error|density-driven error (DC-DFT)]]`

- **`methods/mlip-phonons`** · L2 · Force constants and anharmonic sampling from MLIPs; the DC-DFT caveat that a density-sensitive functional poisons learned force constants invisibly to energy-only metrics.
  - Prereqs: `[[methods/machine-learned-potentials|MLIPs]]` · `[[methods/phonons-finite-displacement|finite-displacement phonons]]`
  - Builds toward (soft edge): `[[physics/anharmonic-phonons-sscha|anharmonic phonons & SSCHA]]`

- **`methods/beyond-dft-ladder`** · L1 · Orientation / decision note — which error each rung fixes (SIE vs static correlation vs dynamic correlation vs density error), and when to reach for `+U`, hybrids, DC-DFT, GW, or DMFT.
  - Prereqs: `[[methods/dft-plus-u|DFT+U]]` · `[[methods/hybrid-functionals|hybrid functionals]]` · `[[methods/density-driven-error|DC-DFT]]` · `[[methods/self-interaction-error|self-interaction error]]`

- **`methods/gw-quasiparticle`** · L2 · The GW approximation — quasiparticle self-energy Σ = iGW, G₀W₀ vs self-consistent GW, quasiparticle gaps; DMFT introduced as the dynamic-correlation neighbor (kept as context, not a standalone note).
  - Prereqs: `[[mathematics/greens-functions|Green's functions & LKAG]]`

## Physics (downstream — Wave 2)

- **`physics/berry-phase-polarization`** · L2 · Berry phase / Berry curvature, the modern theory of polarization, and Born effective charges as the polarization derivative (closing the LO–TO loop from the other side); the gateway to band topology.
  - Prereqs: `[[mathematics/tight-binding-bloch|tight-binding & Bloch]]` · `[[mathematics/wannier-functions|Wannier functions]]`

- **`physics/anharmonic-phonons-sscha`** · L2 · Beyond the harmonic approximation — cubic/quartic force constants, the quasi-harmonic approximation vs self-consistent / SSCHA renormalization, and soft-mode stabilization at finite temperature.
  - Prereqs: `[[physics/dynamical-matrix-asr|dynamical matrix & ASR]]` · `[[methods/imaginary-modes|imaginary modes]]`

- **`physics/electron-phonon-coupling`** · L2 · Electron–phonon coupling — the matrix elements g_{mn}(k,q), the Eliashberg function α²F, Allen–Heine–Cardona zero-point band-gap renormalization, and phonon-limited mobility.
  - Prereqs: `[[physics/dynamical-matrix-asr|dynamical matrix & ASR]]` · `[[methods/dfpt-linear-response|DFPT]]` · `[[mathematics/wannier-functions|Wannier functions]]`

- **`physics/chiral-phonons-te`** · L3 · Chiral phonons — phonon angular momentum, circularly polarized phonons, and chiral crystals (tellurium); the chirality axis routed through lattice dynamics.
  - Prereqs: `[[physics/dynamical-matrix-asr|dynamical matrix & ASR]]` · `[[mathematics/crystal-symmetry-groups|crystal symmetry]]`

## Materials (downstream — Wave 2)

No new notes in this set. Wave 2 is physics-only.

---

## Two-wave schedule

Authors edit only their own `content/<area>/` folder and append a manifest to
`.grid-handoff/<area>.md`. Within an area, one author writes the notes in the
dependency order listed. Across areas in the same wave, authors run in parallel
(disjoint folders).

**Wave 1 — upstream (`methods` + `mathematics`, parallel)**

- `methods` author (6, in order): `self-interaction-error` → `dfpt-linear-response` → `machine-learned-potentials` → `mlip-phonons` → `beyond-dft-ladder` → `gw-quasiparticle`
- `mathematics` author (2, in order): `tight-binding-bloch` → `wannier-functions`

**Wave 2 — downstream (`physics`, parallel-capable)**

- `physics` author (4, in order): `berry-phase-polarization` → `anharmonic-phonons-sscha` → `electron-phonon-coupling` → `chiral-phonons-te`
- `materials` author: none

**Then, in order:** `integrator` (rebuilds `content/atlas.md` + the four
`content/*/index.md` MOCs from the handoff manifests, reconciles cross-area
wikilinks) → `physics-reviewer` (read-only correctness gate) → `build-verifier`
(`python scripts/check-grid.py` + `npx quartz build`).

## Soft-edge note (wave ordering)

`methods/mlip-phonons` (Wave 1) links `physics/anharmonic-phonons-sscha`
(Wave 2) only as a **builds-toward** reference, not a hard prerequisite. This
keeps the wave ordering acyclic: no Wave 1 note depends on Wave 2 content for its
own derivation. The integrator wires the forward link when both notes exist.

## Excluded from this set

Per the finalized scope (the core 12), the following are deferred and **not**
authored in this run: `physics/topological-magnons`, `materials/te-helices-ciss`,
`mathematics/second-quantization`. Standalone DMFT and general topological-insulator
notes are rejected; DMFT stays as context inside `gw-quasiparticle` and
`[[mathematics/greens-functions|Green's functions]]`.
