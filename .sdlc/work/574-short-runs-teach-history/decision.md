DECISION: READY

**Why:** The change meets its intent. A held block under 2.0 s adds its `MACHINE_HISTORY` row only when `accept` or `precheck` says every check ran and gave an exit. The `ended` flag keeps a block that raised out of the history, and every other short block keeps the floor. All five round-1 reviews are `VERDICT: PASS`, and the gate passed on both attempts. The row shape, `run_records.py` and the config are untouched. There is no `notes.md`, no `decisions.md` and no spec, so no defaults or undone items exist.

**Open items**
- None. The round-1 nits are style and docs only:
  - code: a comment on the `wall > 0` guard.
  - docs: REFERENCE wording that should say a held, skipped or timed-out check doesn't count as ran.
  - docs: a README rewrap.

**Decisions to confirm**
- None.

- SHOWN: `cores = cpu / wall` on a block of a few milliseconds can be noisy, because `sdlc.py` and uv start-up CPU time counts against the short wall. `fit_weight()` caps the result at the fixed weight, so this costs precision and never safety. Watch the first measured `accept` admissions on a host to see that the p90 behaves.
- SHOWN: The pool's measuring and admission code in `machine_pool.py` changes for every factory host, but only for `accept` and `precheck`.
- PERSON: After landing, run a few short `accept` rounds and check that `sdlc-factory-machine-history.jsonl` gains `accept` rows and that admission falls to 1 slot after five. The reviewers checked this only through the stand-in `sdlc.py`.

**For the person at ship**
- Look first at `plugins/factory/scripts/machine_pool.py`: the `ended` flag at both yield sites and `_use_end()`'s `ran and wall > 0` condition.
- Then look at `accept_ran()` in `factory.py` and its use in `cmd_accept()` and `cmd_precheck()`.
- No published interface is touched, and `MACHINE_HISTORY`'s row shape is unchanged.

- IMPACT: patch — a host gets faster admission of cheap acceptance checks. Nothing needs doing differently, and nothing new is exposed.

**Undone items:** none, since `notes.md` doesn't exist.
