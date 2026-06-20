# Orchestration prompt

Paste this into a Claude Code session at the repo root (the simple path — no
`--agent` needed). It drives the five subagents in `.claude/agents/`.

---

Coordinate a multi-agent expansion of THE GRID, the Quartz v4 wiki under `content/`.
Read `CLAUDE.md` and `content/conventions.md` first — they are the contract.

Goal: turn the `status: seedling` stubs into full notes, add obviously-missing
notes, and keep the level/prerequisite system, `content/atlas.md`, and the four
`content/*/index.md` MOCs consistent — without breaking the build.

1. INVENTORY. List every seedling note grouped by area, plus the gaps each
   `index.md` implies. Identify cross-area prerequisites: `mathematics` and
   `methods` are upstream of `physics` and `materials`. Run `mkdir -p .grid-handoff`.

2. AUTHOR IN TWO WAVES.
   - Wave 1 (parallel): use the `branch-author` subagent for the `mathematics`
     branch, and a second `branch-author` for `methods`. Each edits ONLY its own
     `content/<area>/` folder and writes its manifest to `.grid-handoff/<area>.md`.
     Neither may touch `atlas.md` or any `index.md`.
   - Wave 2 (parallel, after wave 1): `branch-author` for `physics`, and for
     `materials`; they may link to the notes wave 1 created.

3. REVIEW. Use the `physics-reviewer` subagent over all new/changed notes. Route
   every CRITICAL and WARNING back to the owning `branch-author` until clean.

4. INTEGRATE. Use the `integrator` subagent. It reads `.grid-handoff/*`, rebuilds
   `content/atlas.md` and the four MOCs, reconciles cross-area wikilinks, dedups,
   and deletes the handoff dir.

5. VERIFY. Use the `build-verifier` subagent. On FAIL, route shared-file failures
   to the `integrator` and note-body failures to the owning `branch-author`;
   re-run until PASS.

6. REPORT. Notes promoted seedling→growing/evergreen, notes added, out-of-scope
   TODOs the reviewer flagged, final build status.

Guardrails: authors never edit shared files; only the integrator writes
`atlas.md` and `*/index.md`; one `level/*` tag per note; inline `$…$` is allowed
(remark + KaTeX, not kramdown); never fabricate citations — mark uncertain claims
as `TODO(cite)`.

---

Alternative one-command path:

    claude --agent coordinator

then type `go`. The `coordinator` agent carries the same pipeline as its system
prompt and is restricted to spawning exactly the four worker agents.
