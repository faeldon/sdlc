DECISION: READY

## Why
All twelve requirements are built. The code, behaviour, docs, UI and UX reviewers all returned `VERDICT: PASS` in round 1, and the gate record is green. Each count test went red at today's numbers before its code changed, and the builder broke each one by hand to show it fails. `checks.md` proves R11 and R12: `closing.py`, `plugins/factory/` and `tests/in_process.py` are untouched, no module cache was added, and `TRAIN_GIT_BOUND` fell from 547 to 494. The one step left for a person is the `spawnprof` re-measure. The count tests already cover what the change does, so the re-measure doesn't stand in for a test the repo could run.

## Open items
- None. The only findings are two nits that the factory marked minor. One is untyped `listed=_UNREAD` parameters. The other is the `notes.md` dispositions below.

## Decisions to confirm
- None. `decisions.md` doesn't exist, and the builder raised no decisions.

## What the person should see at the landing
- SHOWN: R1 now probes a missing ref with two processes where it used to take one. Config shows first and `rev-parse` runs only if the show fails, so a missing ref is rare and pays only on failure. — this is a real trade-off of the change.
- SHOWN: `plan.md` is still an unfilled scaffold. — a factory build's plan is the builder's choice, so this is expected.
- SHOWN: the builder wrote the count tests straight at their target counts instead of committing them first at today's numbers, as the spec's *Design* describes. It recorded today's numbers from the red run. — a small departure from the spec's described order.

## A check only the person runs
- PERSON: re-measure the suite with the review's `spawnprof` plugin (spec, *Verification*). Compare the named rows with the 2026-12-29 run: `changed_paths`, `_status_entries`, `_config_at`'s `rev-parse` half, `repo_root`, check-ignore, worktree listings, `_park_deadline_at` and `last_touched`. No named row should rise. The same run shows whether `_TRUNKS` should be re-keyed. The maintainer runs it.

## For the person at ship
- Start in `scripts/sdlc.py` with `_config_at`, `ignore_reading`, `_checkouts`, `cmd_preflight` and `cmd_ship`.
- Then `scripts/board.py`'s `state()`, which reads the park deadline lazily and shares one status mapping.
- No published interface changed, and `closing.py` isn't edited.
- `work_ignored()` is removed, and nothing in the repo still names it.

- IMPACT: patch — fewer git processes per command, and nothing anyone receives or must do differently has changed.

- UNDONE: `_docs_applies()` lists every file in the change's checkout (`ls-files --cached --others`) once in each `preflight` and `ship`, beside the diff those commands now read once. It answers another question than the diff's, so 671 left it; a reading that holds both could fold it in. → seed: Fold the docs pass's file listing into the shared diff reading
- UNDONE: `_cases_report()`'s host branch still asks its own `merge-base` (the spec's *Alternatives*): one process, in a host with `[cases]` only. → dropped: the spec's Alternatives rejects it on purpose. It is one process, only in a host with `[cases]`, and a different reading when the diff fails while the merge base doesn't.
- UNDONE: `cmd_new()` still lists the worktrees twice: once for its slug check before the lock (kept, per the spec), and once inside `next_id()` under the lock. → dropped: the spec keeps both on purpose. `next_id()` must count after `_main_lock()` is held, or two sessions take one id.
