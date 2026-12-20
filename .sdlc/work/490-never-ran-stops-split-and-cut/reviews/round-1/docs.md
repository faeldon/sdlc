VERDICT: PASS

I found no CHANGE, DECISION or PREEXISTING line. The docs match the diff.

## Notes
- NIT: `docs/REFERENCE.md`:2050: the REFERENCE.md `never_ran` text lists the shapes `inside`, `pipe`, `chain`, `cd`, `alike`, `unseen` and `other`, in the same order as `NEVER_RAN_SHAPES` plus `other`. A reader may not see `other` is a bucket and not a recorded shape. The paragraph already says "a name it doesn't know", so this is only a wording nit. {docs S low}
- Done well: `plugins/factory/README.md` records `runs/never-ran.jsonl` as written by agent, never vouched, and read only by the retrospective. This matches the `factory.py` comment. `docs/RETRO-SCORECARD.md` has its "Where" and "Status" lines updated. The `reviewer-behaviour.md` rule now says what goes under `## Evidence` and where a command for the person belongs.
- Read: `AGENTS.md`, `docs/REFERENCE.md` (the diff, with grep for "never ran" across the four named docs), `plugins/factory/README.md`, `docs/RETRO-SCORECARD.md`, `reviewer-behaviour.md`, the `retro.py` and `factory.py` diffs, `NEVER_RAN_SHAPES` in `factory_records.py`, and `intent.md`. I ran only git and grep reads.
- I didn't read `docs/CONTRIBUTING.md` or `README.md` in full. A grep for "never ran" found nothing in either, and the diff adds no command, flag or key that they cover.
- I didn't read `spec.md` or `plan.md`.
- `AGENTS.md` names the factory's run records only in general terms. The new file doesn't make anything there false.
