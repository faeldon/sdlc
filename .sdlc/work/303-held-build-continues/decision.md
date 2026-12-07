DECISION: READY

**Why**
All seven round-4 reviews are `VERDICT: PASS`, and the gate record for that round is `GATE: PASS`. The test gap behind the first escalation is closed, D4 stands as built and D5 is built as you decided. What's left is low-value nits, filed as minor in `findings.md`, and I found nothing in the reviews to suggest the spec was wrong.

**Open items**
- None. No reviewer has an unresolved CHANGE.

**Decisions to confirm**
- None. No decision is open or blocking.

**For the person at ship**
- **Look first at the write before the question (D5):** `cmd_start()` and `spend_hold()` in `plugins/factory/scripts/factory.py`. When an approved hold doesn't start, `start --for build` uses up the earlier yes before asking.
  - This also happens if you run `/sdlc-factory:build NNN` while the hold is still waiting, so you would have to answer the hold again. The factory README doesn't mention that case.
  - `AGENTS.md` now lists it as the eighth write before a WAIT. It rests on your D5 answer.
- **Approved interface, the build skill's WAIT:** its answer now approves a run that starts later. You approved this in the spec's *Contracts touched*.
- **Approved interface, the digest (D4):** it reads the base branch's `factory.toml`, while the question is worded from the checkout's. On a worktree behind the base, the question can name a different run from the one that starts. You chose "keep D1 as built".
- **Additions beyond the spec:** the `SEEN:` line, the `HOLD_WAIT` bound and `hold.plain` are recorded in `plan.md`.
- **Sensitive path:** `landing.py` adds `released_by()` and `released` to its output. The land skill never names `released_problem`, so a failed read can look like nothing was released.
- **Rebase conflict:** `conflicts.md` records one in `plugins/factory/README.md`, so check that file's diff.
- **Your paid run is still to do:** no agent session exercised the background wait or the start with no question (spec, *Verification*). The behaviour check also ran no real train.

**Release impact**
- IMPACT: minor — a person can now approve a held build to start once what it waits on lands, and holds made earlier still ask.

**Undone items**
- UNDONE: A change that edits its own `.sdlc/factory.toml` gets a hold digest from the base branch's file (`_run_fields()`), not from the checkout's file its question was worded from. Both stay stable until the base branch changes, so a release still stops only on a base-branch change. Worth a line in `run_digest()`'s docstring if it ever matters. → dropped: you decided D4 as "keep D1 as built", so this is the intended behaviour
- UNDONE: `released_by()` runs `_start_out()` for each approving held change on every close. That is cheap for a few holds. A train closing many changes with many holds open would repeat it. → dropped: not worth doing at the number of holds expected, and no reviewer found a cost
- UNDONE: AGENTS.md's factory paragraph could name the approving hold beside autopilot as a second deferred approval. The spec leaves this open, so this change doesn't edit it. → dropped: nothing in that paragraph is false, and the map changes only when it stops being true
- UNDONE: test: tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcoding `mode`, `ui`, `models_at`, `max_runs` or `reviewers` there leaves the tests green; only `rounds` is exercised. Add a test on a host with non-default base-branch `factory.toml` values and a `[review] sensitive` list. It should assert `_run_fields(tree, tier)[k] == start_out[k]` for every `RUN_KEYS`, and that `start`'s `hold.run` is accepted by `hold` and differs once `sensitive` changes. → dropped: done, since `test_the_run_fields_are_the_run_start_names` now also asserts that `hold` accepts `start`'s digest, and the round-4 test review passed it
