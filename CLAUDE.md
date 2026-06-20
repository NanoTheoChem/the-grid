# THE GRID — project contract for agents

This repo is a Quartz v4 digital garden. Content root is `content/`. Four topic
branches — `physics/`, `methods/`, `mathematics/`, `materials/` — each with a
folder-note `index.md` (a Map of Content / MOC). Depth is encoded by a `level/*`
tag; the whole site is laid out as one ladder in `content/atlas.md`. Full
conventions live in `content/conventions.md`; read it before writing anything.

This file loads into every custom subagent automatically. Treat it as binding.

## Ownership invariants (the concurrency contract)

- A **branch author** edits ONLY files inside its own `content/<area>/` folder.
  It may create new `.md` notes there. It must NEVER edit `content/atlas.md`,
  any `content/*/index.md` MOC, or any file in another area.
- The **integrator** is the ONLY agent that edits `content/atlas.md` and the
  four `content/*/index.md` MOCs, and the only one that reconciles cross-area
  wikilinks. It runs after authoring.
- The **reviewer** and **build-verifier** are read-only on content (no Write/Edit).

Because authors touch disjoint folders, they can run in parallel safely.

## Handoff mechanism

Authors do not edit shared files; they request changes. Each author appends a
manifest to `.grid-handoff/<area>.md` (create `.grid-handoff/` if absent; it is
outside `content/` so Quartz never publishes it) listing:

- notes created or promoted, with their final `level` and `status`;
- proposed MOC lines for `content/<area>/index.md`;
- proposed Atlas lines for `content/atlas.md` (area, level, status glyph, one-line);
- any cross-area prerequisite wikilink it wants (e.g. physics → `mathematics/...`).

The integrator consumes all `.grid-handoff/*.md`, applies them to the shared
files, then deletes the handoff directory.

## Authoring conventions (from content/conventions.md)

- Frontmatter every note: `title`, `tags` (topic tags + exactly ONE `level/N-name`
  tag), `level: N` (integer mirror), `status` (`seedling`|`growing`|`evergreen`),
  `date`.
- A note above seedling opens with no warning callout; a seedling opens with
  `> [!warning]`. Promote the status when you flesh a note out.
- Prerequisites are wikilinks in a callout, never prose:
  `> [!abstract] Prerequisites` followed by `[[area/note|Alias]]` links. These
  become graph edges, so only link targets that exist or that another agent is
  creating this run.
- Wikilinks use full path from content root: `[[physics/linear-spin-wave-theory|alias]]`;
  MOCs as `[[physics/index|Physics]]`.
- Math: inline `$…$` and display `$$…$$` BOTH work — Quartz is remark + KaTeX,
  not kramdown. Bare `|` inside math is fine. Do not impose `$$`-only rules.

## Physics / method correctness (reviewer enforces, authors respect)

Treat the reader as an expert; full formalism, correct notation. Flag, don't
paper over: acoustic sum rule and imaginary modes near Γ (artifact vs.
instability); BdG/Colpa para-Hermitian positive-definiteness as the stability
test; density-driven vs. functional error (DC-DFT); DFT+U double counting
(FLL vs. AMF); the Mermin–Wagner gap argument; LO–TO non-analytic term for polar
systems. Never fabricate citations — mark uncertain claims with a TODO.

## Definition of done (per note)

Frontmatter complete and valid; body carries the formalism (not a stub);
Prerequisites callout with resolving wikilinks; status promoted; no broken links
introduced. The run is done when `python scripts/check-grid.py` and
`npx quartz build` both pass.

## Build & verify

- Integrity: `python scripts/check-grid.py` (wikilink resolution, YAML, one
  level tag per note).
- Build: `npx quartz build`. If offline, the stock `Plugin.CustomOgImages()`
  fails fetching fonts — comment it out in `quartz.config.ts` for local builds.
