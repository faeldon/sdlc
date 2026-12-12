# Decisions

- [x] D1 (builder round 1, default): Which documents count as a fix: the four the Approach names, directly in the folder. Going ahead with the four unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: the four named (`checks.md`, `spec.md`, `plan.md`, `intent.md`) — exact, and a new run record can't be counted by mistake; any other document added later needs adding to the list
  - OPTION: any tracked file in the folder outside `runs/`, `build/`, `reviews/` and `decisions.md` — covers future documents; a new run-record file would read as a fix
  - WHY: the intent's constraint never to count the landing's own records as the fix
- [x] D2 (builder round 1, default): Keep `spec.md` in `FIX_DOCS`, but the builder's session still stops at the `runs/edited.md` stop when it edits `spec.md` (it is `WATCHED`: no agent may edit the approved spec), so a landing fix to the spec still won't go through. The docs name only the other three. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: keep `spec.md` as a protected file — no agent edits an approved spec; a spec fix at landing still needs the person
  - OPTION: let a `land-fix` session edit `spec.md` — the intent's outcome holds for the spec too; it weakens the rule that no agent may edit the approved spec
  - WHY: the "no agent edits an approved spec" rule in AGENTS.md outweighs the intent naming `spec.md`
