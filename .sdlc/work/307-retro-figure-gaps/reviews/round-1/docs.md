VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1930: it says a `/sdlc:spec` spec gets `drift`, `drift_reqs` and `drift_ids` whenever its intent has a `spec_hash:` line. That is false for a hand-written spec the factory then built. Its `decision.md` makes `factory_records.spec_counts()` return a dict with `draft: None`, so close and `spec_view()` never call `hand_spec_counts()`, and no drift is written (the build's own `notes.md` says so). Such a change also gets the run's `untestable`, `escalations` and `restarts` fields, so "`requirements` and `model` alone" doesn't hold for it. Edit the sentence to: "`hand` for a spec written with `/sdlc:spec`. One the factory never built (no `decision.md`) gets `requirements` and `model` alone, but for `drift`, `drift_reqs` and `drift_ids` when its intent has a `spec_hash:` line; one the factory built gets the run's own fields and no drift." Keep the `mark-spec` sentences after it. `scripts/metrics.py`'s docstring has the same wording and should match. If the rework instead extends the fallback to cover this case, the current sentence needs only its "alone" clause corrected.

## Notes

- NIT: docs/REFERENCE.md:1927: "read from the change's branch alone" no longer covers a hand spec's drift, whose approved blob comes from the local object store, so a clone without it gets no drift {docs S low}
- NIT: docs/REFERENCE.md:1939: `drift` is defined only against `runs/spec-draft.md`; adding "(a hand spec's: the `spec_hash:` blob)" would make the definition complete on its own {docs S low}

**Done well:**
- REFERENCE.md was updated for all four parts: a fixed bug reading `shipped`, `mark-spec` and its refusals, `autopilot_overturned` with what it can't see, and `read_on`.
- The `/sdlc:spec` `calls:` line in `docs/PROCESS.md` now includes `mark-spec`.

**Read:**
- **Change files:** `intent.md`, `spec.md`, `plan.md`, `notes.md` and `build/round-1.md`. There is no `decisions.md`.
- **Diff:** `docs/`, `skills/` and `scripts/`. I did not read the test diffs.
- **Docs:** `AGENTS.md`, plus searches and the relevant sections of `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. These were not read end to end. I also searched `docs/FEATURES.md` and `plugins/factory/README.md`.
- **Commands:** `git status`, `git diff`, `grep` and `sed` over `spec_counts()` and `spec_line()`. I did not run the gate or any tests.
