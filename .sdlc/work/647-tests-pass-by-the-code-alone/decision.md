DECISION: READY

## Why
The change quotes the worktree path with `shlex.quote` in the three printed `git -C … reset --keep` commands in `train.py`. A new test covers a path holding a space. All five reviewers returned PASS, and the round gate passed. None of the three named tests was still flaky, so none was edited. The build report gives each one's cause, and all three were fixed earlier in 622, 607 and 593. It also records 200-run loops under load for each, with no failure.

## Open items
- None. No CHANGE is open.

## Decisions to confirm
- No blocking decisions and no open defaults. D1 to D5 are unticked `finding` lines: the landing shows them and its yes records them as seen.

## What the person should see at the landing
- SHOWN: The intent assumed all three named tests were still flaky, but none is. The 616, 607 and 593 reds were fixed by 622, 607 and 593. So the change edits none of the three tests and adds only the named causes, the loops and the `train.py` quoting fix. Bug 2026-12-28-5 retires through `fixes:`, so the person should know it retires without a test change.
- SHOWN: The loops, in the build report, were run by the builder and the reviewers did not rerun them. The counts are the stage-line test 400 runs, the staged-alike test 8,400 runs, and the odd-name test 800 runs in a Linux container. All passed.
- SHOWN: 619's unrecorded red is `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` (gate-mirror run 52042763539). It ended `held` with `runs/session-start.jsonl isn't a record the script wrote`. Its cause is unknown. It is carried as a seed below.

## For the person at ship
- Look first at `plugins/factory/scripts/train.py`: `_left_way_on()`, `_rounds_way_on()` and the `undo` in `_bring_up_behind()` (+5/−4).
- Then look at `tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space` (+26).
- No published interface is touched. The way-on wording keeps its shape, as the intent's *Contracts* says.

- IMPACT: patch — a pasted way-on or undo command now survives a worktree path holding a space; nothing else anyone receives changed.

- UNDONE: 619's red full check (its builder's call 73, 2026-12-27, output sent to /dev/null) was the gate mirror's run 52042763539: `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` ended `held`, not `landed`, with `runs/session-start.jsonl isn't a record the script wrote`. The next run, nothing changed in between, passed. It is none of 647's three tests, and its cause wasn't looked for here: a seed of its own, a bug. → seed: Find why the autopilot real-subprocess landing test sometimes ends held on session-start.jsonl
