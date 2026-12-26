
Resolved:
- **Does `open-seed` (and `new --tier 2` under the factory) still scaffold `plan.md`?** Yes for both.
  `new` is the hand path's and keeps its scaffold. Changes opened by `/sdlc:intent` or autopilot
  are scaffolded before any build, so readers have to treat an unfilled scaffold as no plan
  anyway (R3, R9, R11). That defeats the recommendation's reason, and removing it in `open-seed`
  alone would be extra code. `upgrade`, which only the factory runs (`cmd_upgrade()`'s
  docstring), stops scaffolding `plan.md` (R8). If you'd still rather `open-seed` removed it, it
  is one line after `new`, and nothing else changes.
- **What tells `artifact_gaps()`, `vet`, `status` and the board that a change is the factory's?**
  `runs/builder.sessions`, read once in `run_records.built_by()` (R1). Not `run_mode()`, which a
  seed's spec records already set before any build (see Alternatives rejected).
- **Without a plan, where does the approver find its rollback?** From the code: Tier 1 factory
  runs already have no `plan.md` (`builder.md`) and still write `- RECOVER:` lines. The approver
  starts from `plan.md`'s Rollback when there is one, else from the touched paths and the reviews
  (R11). The intent's recommendation, a rollback line in the builder's report, is not taken: the
  approver doesn't read `build/round-N.md` today, and the line would add to what the builder is
  told. Say if you want it anyway.
- **Builder-prompt wording.** The intent's Outcome has the builder prompt name "the spec, the
  diff, and the builder's report" as what the approver uses. The approver reads the spec, the
  folder's files and the reviews, not the builder's report, so R10 says "the spec, the diff and
  the reviews". This is a wording difference from the intent.

Left for you:
- **Should close record whether the builder wrote a plan?** Taken as recommended: R13, `plan=0|1`
  on `Sdlc-Spec`. It is a new metric key and touches `scripts/closing.py`, which is on the
  sensitive list. Striking R13 drops only that: the next retrospective then has escapes, rework
  and stops, but can't tell changes with a plan from those without.
- **R9 hides a factory build's unfilled `plan.md` from `status` and the board.** The file is
  still committed with the change. If you'd rather it showed as `plan~` and only the status
  skill's wording changed, R9 becomes a prose edit.

Nits: none offered, and the intent names none, so the spec has no `Nits taken in:` line.
Design notes: none were named in the prompt.
