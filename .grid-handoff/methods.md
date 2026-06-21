# Methods branch handoff — Wave 1

Author: methods branch author. Six new notes, all NEW content (not seedlings).
Edited only files under `content/methods/`. Integrator: apply the MOC + Atlas
lines below and wire the cross-area edges in section 4.

---

## 1. Notes created

- `content/methods/self-interaction-error.md` — level 1 — **evergreen** — one- vs many-electron SIE: PZ one-electron SIE distinguished from the Yang-group many-electron delocalization error; piecewise-linearity/convexity condition; fractional charge + fractional spin → flat-plane condition. The concept hub `+U`/hybrids/DC-DFT/flat-band invoke.
- `content/methods/dfpt-linear-response.md` — level 2 — **evergreen** — DFPT: Sternheimer equation (no empty-state sums), 2n+1 theorem, monochromatic perturbations at arbitrary **q** without supercells; Born charges $Z^*$ + $\varepsilon_\infty$ as the LO–TO inputs; charge-neutrality / symmetry sum rules on $Z^*$. Contrasted with finite displacement.
- `content/methods/machine-learned-potentials.md` — level 2 — **evergreen** — MLIPs: equivariant message-passing (MACE/NequIP) vs descriptor-based (GAP/ACE); energy/force/stress training (force training essential); active learning / uncertainty-driven growth; smooth-but-wrong extrapolation; DC-DFT corrupts the learned PES via the reference labels.
- `content/methods/mlip-phonons.md` — level 2 — **growing** — force constants + anharmonic sampling from MLIPs; the DC-DFT caveat: a density-sensitive functional poisons learned force constants invisibly to energy-only metrics. Soft forward edge to SSCHA (see §4).
- `content/methods/beyond-dft-ladder.md` — level 1 — **evergreen** — orientation/decision note: which error each rung fixes (SIE/delocalization → +U, hybrids; static correlation → DMFT, sometimes +U; dynamic → GW; density-driven → DC-DFT); honest about +U-as-cheap-SIE-patch and FLL vs AMF double counting.
- `content/methods/gw-quasiparticle.md` — level 2 — **evergreen** — GW: $\Sigma = iGW$; $G_0W_0$ (starting-point dependent) vs ev-GW / QSGW; quasiparticle gaps vs KS gaps and the derivative-discontinuity connection; DMFT introduced as the dynamic/local-correlation neighbour (context only, no standalone note).

All six: status above seedling → NO `> [!warning]` callout. Each carries exactly one `level/N-...` tag with integer `level:` mirror and `date: 2026-06-20`.

---

## 2. Proposed MOC lines for `content/methods/index.md`

Add under existing headings (and one new heading) as follows.

Under **## Functionals & corrections** (append after the DC-DFT line):
```
- [[methods/self-interaction-error|Self-interaction & delocalization error]] `L1` 🌳 — one- vs many-electron SIE; convexity / flat-plane condition
- [[methods/beyond-dft-ladder|The beyond-DFT ladder]] `L1` 🌳 — which error each rung fixes; +U vs hybrids vs GW vs DMFT vs DC-DFT
- [[methods/gw-quasiparticle|GW & quasiparticles]] `L2` 🌳 — $\Sigma = iGW$, $G_0W_0$ vs QSGW, quasiparticle gaps & the derivative discontinuity
```

Under **## Lattice dynamics workflows** (append after the imaginary-modes line):
```
- [[methods/dfpt-linear-response|DFPT & linear response]] `L2` 🌳 — Sternheimer, 2n+1, $Z^*$ & $\varepsilon_\infty$ for LO–TO; vs finite displacement
- [[methods/mlip-phonons|Phonons & anharmonicity from MLIPs]] `L2` 🌿 — force constants + anharmonic sampling from MLIPs; the DC-DFT caveat
```

Proposed NEW heading (place after **## Lattice dynamics workflows**):
```
## Machine-learned potentials
- [[methods/machine-learned-potentials|Machine-learned interatomic potentials]] `L2` 🌳 — MACE/NequIP vs GAP/ACE, force/stress training, active learning, extrapolation failure
```
(If you prefer to avoid a new heading, `machine-learned-potentials` and `mlip-phonons` can both live under the new heading, or `mlip-phonons` can stay under Lattice dynamics — author's suggestion is the new heading for both MLIP notes; integrator's call.)

---

## 3. Proposed Atlas lines for `content/atlas.md`

Format mirrors existing rows: `🌳/🌿/🌱 [[wikilink]] — one-line  ← [[prereq]]` lines, grouped by level under **## Methods — [[methods/index|index]]**.

Add under **L1 — core** (Methods):
```
- 🌳 [[methods/self-interaction-error|Self-interaction & delocalization error]] — one- vs many-electron SIE; the convexity / flat-plane condition that +U, hybrids, DC-DFT all chase
- 🌳 [[methods/beyond-dft-ladder|The beyond-DFT ladder]] — which error each rung fixes; honest on +U-as-SIE-patch and FLL vs AMF  ← [[methods/self-interaction-error|SIE]], [[methods/dft-plus-u|+U]], [[methods/hybrid-functionals|hybrids]], [[methods/density-driven-error|DC-DFT]]
```

Add under **L2 — advanced** (Methods):
```
- 🌳 [[methods/dfpt-linear-response|DFPT & linear response]] — Sternheimer, the 2n+1 theorem, $Z^*$ + $\varepsilon_\infty$ as the LO–TO inputs  ← [[physics/dynamical-matrix-asr|dynamical matrix]]
- 🌳 [[methods/machine-learned-potentials|Machine-learned interatomic potentials]] — MACE/NequIP vs GAP/ACE; force/stress training; the DC-DFT data caveat  ← [[methods/density-driven-error|DC-DFT]]
- 🌿 [[methods/mlip-phonons|Phonons & anharmonicity from MLIPs]] — force constants from MLIPs, anharmonic sampling, density-driven poisoning of FCs  ← [[methods/machine-learned-potentials|MLIPs]], [[methods/phonons-finite-displacement|finite displacement]]
- 🌳 [[methods/gw-quasiparticle|GW & quasiparticles]] — $\Sigma = iGW$, $G_0W_0$ vs QSGW, the derivative-discontinuity gap; DMFT as context  ← [[mathematics/greens-functions|Green's functions]]
```

---

## 4. Cross-area edges requested (for the integrator)

These are edges I could NOT safely write as live wikilinks from my own folder (target file is in another area, or does not yet exist). I put live links where the target exists AND the link sits in MY note body (allowed); the items below are edges the integrator must add to files I am forbidden to touch, or forward edges to wire later.

1. **`methods/dfpt-linear-response` → FEEDS → `physics/dynamical-matrix-asr` (exists).**
   My note already contains live `[[physics/dynamical-matrix-asr|...]]` links in its body and Builds-toward line (allowed — those are in my file). Requested change to the *physics* file (do NOT let me edit it): add `[[methods/dfpt-linear-response|DFPT]]` as a source/prerequisite link inside `content/physics/dynamical-matrix-asr.md` — natural spots are its Prerequisites callout (the $Z^*$ / $\varepsilon_\infty$ inputs come from DFPT) and/or its Builds-toward line. DFPT is the analytic source of the Born charges and dielectric tensor that file's non-analytic LO–TO term needs.

2. **`methods/mlip-phonons` → BUILDS-TOWARD → `physics/anharmonic-phonons-sscha` (Wave 2, does NOT exist yet).**
   SOFT EDGE. I deliberately wrote this as **plain text** ("anharmonic phonons & SSCHA (forthcoming)") in the Builds-toward line of `content/methods/mlip-phonons.md` to keep the build green — there is no live `[[physics/anharmonic-phonons-sscha|...]]` wikilink anywhere in my notes. Once `physics/anharmonic-phonons-sscha` is authored (Wave 2), replace that plain text with a live `[[physics/anharmonic-phonons-sscha|anharmonic phonons & SSCHA]]` wikilink, and (reciprocally) that Wave-2 note's own plan already lists `[[methods/imaginary-modes|imaginary modes]]` as a prereq — `mlip-phonons` is a natural additional incoming edge for it.

### Notes for reviewer / integrator
- Every other wikilink in my six notes points at a target that EXISTS now (verified: `physics/dynamical-matrix-asr`, `physics/exchange-tensors-from-dft`, `mathematics/greens-functions`, `materials/flat-band-kekule`, `materials/cri3-crsbr-magnets`, and the live methods siblings). `python scripts/check-grid.py` passes with no unresolved links introduced by methods.
- `machine-learned-potentials` links forward to `mlip-phonons`; both are created this run, so that intra-folder edge is live and fine.
- TODO(cite) markers left (honest, not fabricated): PZ-SIC + FLO-SIC; Cohen–Mori-Sánchez–Yang flat-plane; Gonze/Baroni DFPT RMP; Hedin / Hybertsen–Louie / QSGW. These are well-known references the reviewer may want filled with exact citations.
