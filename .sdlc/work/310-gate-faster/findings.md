# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: ran

## F1. [important] [correctness] `test_train_run_ejects_a_gate_fault_and_lands_the_rest` now has two changes with the faulty one (`bb`) on top, so no change is left above it to re-stack and land.

tests/test_train.py:2653: `test_train_run_ejects_a_gate_fault_and_lands_the_rest` now has two changes with the faulty one (`bb`) on top, so no change is left above it to re-stack and land. The named successor, `test_an_ejection_is_recorded_and_amended_in`, goes through `drive_train`, not `train --run`, and I found no other `train --run` test that ejects a gate fault below another change. That rule (147 R5) is no longer pinned for the loop, against R9. Keep two changes but make the first one faulty (`check="test ! -f aa.txt"`, eject `trees[0]`, assert `landed == [trees[1].name]`), and update the assertions and docstring to match.

Evidence: tests/test_train.py:2653
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `test_train_run_stops_at_a_kept_change_and_resumes` has the same gap.

tests/test_train.py:2535: `test_train_run_stops_at_a_kept_change_and_resumes` has the same gap. The kept change is the last one, so the resumed `train --run` never re-stacks a change past the person's `--eject`. The named successor, `test_a_kept_landing_change_ejects_only_its_change`, uses `drive_train` and has no stop, `--eject` or resume. Keep two changes but have the reviewer keep a change in the first one, and assert that the resumed run lands the second.

Evidence: tests/test_train.py:2535
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] `_git_class()` keeps `rev-parse :2:x` and `cat-file blob :x`, which read the index; only `show` passes a `:`-prefixed argument through.

plugins/factory/scripts/factory.py:533: `_git_class()` keeps `rev-parse :2:x` and `cat-file blob :x`, which read the index; only `show` passes a `:`-prefixed argument through. I found no such caller today, but the spec says never to memoise an index read, so apply the `:` test to `rev-parse` and `cat-file` too

Evidence: plugins/factory/scripts/factory.py:533
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [correctness] `_GIT_MEMO` is one process-wide global and autopilot runs steps in threads.

plugins/factory/scripts/factory.py:509: `_GIT_MEMO` is one process-wide global and autopilot runs steps in threads. I found no `load_config()` call in those workers, but one added later could race between the `is not None` check and the dict access. A thread-local, or a line in `git_memo()`'s docstring, would cover it

Evidence: plugins/factory/scripts/factory.py:509
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] nothing fails if the memo keeps a working-tree or index read, which the spec's Boundaries forbid ("Never: memoise a working-tree or index read"); add a `portable` test that, inside one `factory.git_memo()`, reads `status --porcelain`, `ls-files`, a one-revision `diff --name-only HEAD` and `show :<path>`, changes the file or index with the test's own `_git` (not `factory._git`, which would empty the memo), reads each again and asserts the new answer

tests/test_train.py: nothing fails if the memo keeps a working-tree or index read, which the spec's Boundaries forbid ("Never: memoise a working-tree or index read"); add a `portable` test that, inside one `factory.git_memo()`, reads `status --porcelain`, `ls-files`, a one-revision `diff --name-only HEAD` and `show :<path>`, changes the file or index with the test's own `_git` (not `factory._git`, which would empty the memo), reads each again and asserts the new answer

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [correctness] no test fails if `_sdlc()` stops calling `_git_forget()`; inside an open memo, read a tip, move the ref with the test's `_git`, call `factory._sdlc(["config"], root)` and assert the next read is the new tip

plugins/factory/scripts/factory.py:8238: no test fails if `_sdlc()` stops calling `_git_forget()`; inside an open memo, read a tip, move the ref with the test's `_git`, call `factory._sdlc(["config"], root)` and assert the next read is the new tip

Evidence: plugins/factory/scripts/factory.py:8238
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F7. [nit] [correctness] `test_a_driven_train_reads_git_within_its_bound` passes with a count of 0 if the driver stops reaching the wrapped `cmd_train`; also assert `spans` is non-empty and `counted > 0`

tests/test_train.py: `test_a_driven_train_reads_git_within_its_bound` passes with a count of 0 if the driver stops reaching the wrapped `cmd_train`; also assert `spans` is non-empty and `counted > 0`

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [nit] [correctness] no test covers `git_memo()` being cleared when its body raises (the spec's Design names this), or `load_config()` reading the base file once a call (D2)

tests/test_train.py: no test covers `git_memo()` being cleared when its body raises (the spec's Design names this), or `load_config()` reading the base file once a call (D2)

Evidence: tests/test_train.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F9. [nit] [correctness] `Removed tests are accounted for` and `Nothing newly skipped` diff from `git merge-base main HEAD`, so a change stacked in a train would also be judged on the changes below it; diffing the change's own commit and tree would avoid that

.sdlc/work/310-gate-faster/checks.md: `Removed tests are accounted for` and `Nothing newly skipped` diff from `git merge-base main HEAD`, so a change stacked in a train would also be judged on the changes below it; diffing the change's own commit and tree would avoid that

Evidence: .sdlc/work/310-gate-faster/checks.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [contract] `log` is kept even with no revision, which reads `HEAD`; this relies on every write emptying the memo first rather than on the spec's "log with an explicit revision" — require a revision before keeping it, or say so in the docstring

plugins/factory/scripts/factory.py:546: `log` is kept even with no revision, which reads `HEAD`; this relies on every write emptying the memo first rather than on the spec's "log with an explicit revision" — require a revision before keeping it, or say so in the docstring

Evidence: plugins/factory/scripts/factory.py:546
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F11. [nit] [correctness] `landing.py`'s own git writes bypass `_git_call()`, so they would never empty an open memo

The memo empties itself before a write sent through `factory._git()`, but the landing's direct `subprocess.run(["git", …])` writes (the commit, `rebase --onto`, `reset --keep`, `rebase --continue`) skip it. No memo is open around any of them today (only a plain reading and `load_config()` open one), so nothing reads stale now; a memo for each landing step, which notes.md carries forward as a seed, would.

Evidence: plugins/factory/scripts/landing.py:1786
Class: a write that bypasses the cache's invalidation
Disposition: recorded
By: fresh

## F12. [nit] [cost] `_z_listing()` now only forwards to `factory._git_z()`

After the diff its body is `return factory._git_z(root, *args)` under a docstring repeating `_git_z`'s, with its own `LANDING_NAMES` entry; its callers could call `factory._git_z` directly.

Evidence: plugins/factory/scripts/landing.py:1845
Class: a one-line forwarding layer left after a refactor
Disposition: minor
Reason: harmless, and a cleanup of `landing.py`, a sensitive path, isn't worth another gate under today's load
By: fresh

## F13. [nit] [context] `test_every_script_is_a_windows_script`'s docstring reads "and this repo's own the retrospective runs"

A word is missing ("this repo's own scripts, which the retrospective runs").

Evidence: tests/test_windows.py:363
Class: garbled prose
Disposition: minor
Reason: the sense is clear from the code below it
