# Handoff manifest — mathematics (Wave 1)

Author: mathematics branch author. Two new notes created in `content/mathematics/`.
No edits made to `content/atlas.md` or any `content/*/index.md` (integrator applies the lines below).

Self-check: `python scripts/check-grid.py` passes (links resolve, frontmatter valid, one level tag each).

---

## 1. Notes created

- `content/mathematics/tight-binding-bloch.md` — level 0 — status **evergreen** 🌳 — Bloch's theorem (cell-periodic $u_{n\mathbf k}$, the $e^{i\mathbf k\cdot\mathbf r}$ phase), the LCAO/tight-binding secular equation $H(\mathbf k)c = E\,S(\mathbf k)c$ (on-site energies, hopping integrals, non-orthogonal overlap), and the explicit term-for-term analogy to the dynamical matrix.
- `content/mathematics/wannier-functions.md` — level 2 — status **evergreen** 🌳 — Maximally-localized Wannier functions: the $U(\mathbf k)$ gauge freedom, the spread functional $\Omega = \Omega_I + \tilde\Omega$ (Marzari–Vanderbilt), disentanglement for entangled/metallic bands (Souza–Marzari–Vanderbilt), and Wannier interpolation as the substrate for EPC interpolation and the LKAG/TB2J exchange branch.

---

## 2. Proposed MOC lines — `content/mathematics/index.md`

Add a new **Band theory** subsection (suggest placing it first, before "Symmetry", as it is the most-foundational backbone). Both lines mirror the existing `[[wikilink]] \`Lx\` glyph — one-liner` row format:

```markdown
## Band theory
- [[mathematics/tight-binding-bloch|Tight-binding & Bloch's theorem]] `L0` 🌳 — cell-periodic $u_{n\mathbf k}$, the LCAO secular equation $H(\mathbf k)c = E\,S(\mathbf k)c$, and the dynamical-matrix analogy
- [[mathematics/wannier-functions|Maximally-localized Wannier functions]] `L2` 🌳 — $U(\mathbf k)$ gauge freedom, the spread functional $\Omega = \Omega_I + \tilde\Omega$, disentanglement, Wannier interpolation
```

(If the integrator prefers to keep the existing section order, the two lines can equally be appended as a trailing "Band theory" section — placement is the integrator's call.)

---

## 3. Proposed Atlas lines — `content/atlas.md`

Under `## Mathematics — [[mathematics/index|index]]`, insert into the existing level buckets. Format matches existing Atlas rows (`glyph [[wikilink]] — one-liner`, "←" marks prereq edges).

Under **L0 — foundations** (alongside the existing `crystal-symmetry-groups` row):
```markdown
- 🌳 [[mathematics/tight-binding-bloch|Tight-binding & Bloch's theorem]] — cell-periodic $u_{n\mathbf k}$, the LCAO secular equation $H(\mathbf k)c = E\,S(\mathbf k)c$, and the dynamical-matrix analogy
```

Add a new **L2 — advanced** bucket to the Mathematics section (none exists yet):
```markdown
**L2 — advanced**
- 🌳 [[mathematics/wannier-functions|Maximally-localized Wannier functions]] — $U(\mathbf k)$ gauge, $\Omega = \Omega_I + \tilde\Omega$ (Marzari–Vanderbilt), disentanglement, Wannier interpolation  ← [[mathematics/tight-binding-bloch|tight-binding & Bloch]], [[mathematics/crystal-symmetry-groups|crystal symmetry]]
```

---

## 4. Cross-area edges requested

**Outbound from mathematics: none for the integrator to wire.** All outbound wikilinks in my note bodies already point at notes that exist now, so they are live and resolve under `check-grid.py`:
- `tight-binding-bloch.md` → `[[physics/dynamical-matrix-asr]]`, `[[mathematics/crystal-symmetry-groups]]`, `[[mathematics/greens-functions]]`, `[[mathematics/wannier-functions]]` (created this run), `[[mathematics/bogoliubov-de-gennes]]`.
- `wannier-functions.md` → `[[mathematics/tight-binding-bloch]]` (created this run), `[[mathematics/crystal-symmetry-groups]]`, `[[mathematics/greens-functions]]`.

**Forthcoming forward links left as plain text** (not live wikilinks, per the contract — flagged here for the integrator to upgrade once the targets exist):
- Both notes' "Builds toward" lines mention **Berry phase / modern theory of polarization** as plain text — target `physics/berry-phase-polarization` is a Wave-2 physics note (not yet created). Integrator may convert to a live wikilink after Wave 2.
- `wannier-functions.md` "Builds toward" mentions **electron–phonon-coupling interpolation** as plain text — target `physics/electron-phonon-coupling` is a Wave-2 physics note. Same treatment.

**Expected inbound edges from Wave-2 physics** (informational; those authors own the links):
- `physics/berry-phase-polarization` prereqs → `[[mathematics/tight-binding-bloch]]`, `[[mathematics/wannier-functions]]`.
- `physics/electron-phonon-coupling` prereqs → `[[mathematics/wannier-functions]]`.
- `physics/chiral-phonons-te` prereqs → `[[mathematics/crystal-symmetry-groups]]` (existing note).

Both of my notes are intentionally written as **evergreen** (full formalism, not stubs) so they can serve as the upstream targets those Wave-2 prereq callouts resolve to.
