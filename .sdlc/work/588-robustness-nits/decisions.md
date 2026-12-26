# Decisions

- [x] D1 (builder round 1, default): Stop a resumed `stale` through `_pr_propose()`'s own `stop()` (a refusal with `way_on`, nothing written), not `_close_stopped()` as the Approach says. Going ahead with `stop()` unless told otherwise. → settled by the approver: `_pr_first()`'s docstring and R16 say a stop is never written on a change that is `proposing`, and `stop()` writes nothing while `_close_stopped()` amends the branch under close's proposal record. The refusal names `/sdlc:close NNN`, and the code review (`reviews/round-1/code.md`) agreed.
  - OPTION: `stop()` — keeps R16's rule that nothing is written in a worktree once close has the change; the refusal names `/sdlc:close NNN`, but no `runs/land-step.md` records why
  - OPTION: `_close_stopped()` — the record says why, but its amend moves the change's branch under close's proposal record, and writes into a change already handed to close
  - WHY: `_pr_first()`'s docstring and R16 already say a stop is "never written on one that was (`proposing`)"
  - REASON: spec
- [x] D2 (builder round 1, finding): This round's remote gate didn't run: "gate (3) ran no steps (the minutes may have run out)", so `check` fell back to a local run. The gate mirror's Actions minutes may be spent. → decided: seen
- [x] D3 (code round 1, default): D1 is already open in `decisions.md`. The builder stops a resumed `stale` with `stop()` rather than `_close_stopped()`, which the intent's Approach names. I agree: the function's own docstring and R16 say nothing is written once a change is `proposing`, and `_close_stopped()` amends the branch under close's proposal record. The refusal names `/sdlc:close NNN`, but `runs/land-step.md` gets no record of why. I'm not raising it as a new decision. → decided: the assumed default, confirmed
  - OPTION: `stop()` — writes nothing in the worktree, so it respects R16; the cost is no `land-step.md` record.
  - OPTION: `_close_stopped()` — leaves a record, but moves the branch under close's proposal record.
  - WHY: a stop that writes into a change already handed to close breaks the invariant, and the refusal text carries the reason.
  - REASON: scope
