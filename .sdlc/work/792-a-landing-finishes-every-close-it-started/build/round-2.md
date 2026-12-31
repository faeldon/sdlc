I addressed the kept test change and both nits, and the full gate is green (remote run 52911749770).

**The kept change: `@needs_uv` in `tests/test_train.py`**
- `@needs_uv` is back directly above the 456 R21 test, `test_a_train_holding_an_unmade_fix_stops_and_carries_it`.
- The three new tests that run `uv` now carry it too:
  - `test_a_landed_change_with_its_worktree_standing_is_finished_first`
  - `test_a_finish_asked_for_another_deploy_stops_before_close`
  - `test_stop_leaves_a_landed_unfinished_change_and_names_it`
- The helper `_landed_unfinished` has no decorator now.
- The 792 helper and its tests had also landed under the 456 section's heading. They now sit above it, under a heading of their own, `a close a train stopped past its commit (792)`.

**The nit on `_labels_held` (`scripts/trackers/github.py`)**
- **The loop was real.** A shipped change with `impact: sweeping` showed it: the first archive adds that label, `_managed()` never matches it, and so the second archive took the edit path again.
- **The fix.** Both sides of the comparison are now cut to the labels sync manages: `have & managed == _wanted(change) & managed`. `sdlc` is dropped for the same reason the old subtraction dropped it, and the docstring now says why.
- **New test:** `test_an_archived_issue_with_an_impact_outside_the_vocabulary_is_left_alone`. Before the fix it was red on its assertion, with a second `issue edit` among the calls. After the fix it is green.

**A gap the fix uncovered.** Redoing the break for R9 showed that no test failed on stale labels alone. With `_labels_held` returning `True`, both R9 cases stayed green: in one the stale text already stops the shortcut, and in the other the labels were already right. I added a third case, `labels`, to `test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels`: the issue holds the landed text but still has `stage: plan`. With the labels check broken it goes red, because `stage: plan` is left on the issue. With the check put back it is green.

The first gate run was red on `test_no_test_takes_a_fixture_it_never_uses`, because my new archive test took `capsys` and never used it. I dropped it, and the rerun is green.

Each new suite test was proved by a broken run, so no requirement is marked untestable, and I raised no new decision.

## Evidence

- **The new test, before the fix:** red, `['issue', 'edit'] not in [... ['issue', 'edit'], ...]`. After the fix, run with the R9 and R10 archive tests (`-k "impact_outside_the_vocabulary or github_closed_before_close or already_closed_reads_as_archived"`): 4 passed.
- **The `labels` case, with `_labels_held` broken to `return True or …`:** `-k github_closed_before_close` gave 1 failed, 2 passed. The failure was `assert ('stage: shipped' in {'sdlc', 'stage: plan', 'tier: 1'})`. Restored with Edit; green.
- **Targeted run:** `pytest -n 1 tests/test_archive.py tests/test_register_github.py tests/test_direct_landing.py`, plus the three 792 train tests and the 456 R21 test: 461 passed.
- **Lint:** `ruff check .` gave all checks passed. `ruff format --check .` gave 572 files already formatted.
- **Shape test:** `pytest tests/test_suite_shape.py` with the new archive test: 7 passed.
- **First gate:** `factory.py check 792` was red: `test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses`, then 1 failed and 3501 passed. That was the unused `capsys`, now dropped.
- **Second gate:** `factory.py check 792` passed: "Remote gate passed: run 52911749770", "✔ Validation passed".
- **Budget warning:** the gate mirror's Actions budget runs out in about 0.6 days. Gates will fall back to local runs until it resets on 2027-01-01.

I haven't built this direction yet, and the tree is as round 1 left it. It changes spec R1, so the rules have me ask before building it.

Spec R1 says that when a train member is at `landed` and its worktree still stands, the reading names `finish` first. Your direction adds an exception: if the base branch no longer holds the change's `Close` commit, both the reading (`_unfinished()`) and `land <NNN> --close` (`_finish_landed()`) refuse. In that case R1, as worded, would still name `finish`. No numbered requirement covers the refusal or a test for a base moved back by hand.

I think the direction is right and recommend rewording R1 to include it. If the base was reset past the `Close`, `sdlc.py close` doesn't see a landed change. It would merge the branch and write a new `Close`, landing the change a second time. Checking the base first costs one `git log --grep` per landed member with a standing worktree. `status` already pays that, and the factory can make the same read with its own git call, since it doesn't import `sdlc.py`.

- DECISION: [blocking: spec] The person's direction R1 changes spec R1: a landed member whose `Close` the base branch no longer holds is refused, not finished. Reword spec R1 to include it? Recommend change R1.
  - OPTION: change R1 to: Take a train reading where a member is at `landed` (`run_records.member_state()`) and its worktree still stands (`_change_checkouts()` names it). Where the base branch's first-parent line still holds that member's `Close <branch>` commit, as `status` reads it (`close_on_trunk()`), the reading names the step `finish` for that member before any other step: before step 0's `wait` on a proposed change, and before `done`; with two such members, it names the first in the train's order. Where the base branch no longer holds it, the reading (`_unfinished()`) and `land <NNN> --close` (`_finish_landed()`) both refuse, naming the change and that the base branch no longer holds its `Close` commit, and nothing is merged or closed again. Tests in `tests/test_train.py` fail if the reading names `done`, `wait`, `close` or any step on another change first, and, on a base branch moved back by hand past the `Close`, if either one runs `sdlc.py close` — a base reset by hand can't make the train land a change twice; one more git read per landed member with a standing worktree
  - OPTION: keep R1 — no new check; a base reset past a `Close` would make the finish merge and close the change a second time
  - WHY: close can't tell a base moved back from a change never landed, so only the train's own record, checked against the base, keeps a change from landing twice

## Evidence

`sed -n 1,45p .sdlc/work/792-*/spec.md` and `cat .sdlc/work/792-*/decisions.md` showed spec R1 and R2, which name `finish` for any landed member whose worktree stands, and the person's direction R1, which adds the refusal. Nothing else ran this round, and no code was edited, so round 1's green gate (remote run 52911749770) still covers the tree.

The landing now refuses to finish a change whose `Close` commit the base branch no longer holds, as D2 asked. The train's reading and `land <NNN> --close` both refuse, and nothing is merged or closed again. The full gate is green (remote run 52918848203).

**How it works**
- **The check.** A new `close_gone(main, base, name)` in `landing.py` reads the base branch's first-parent line for `Close <name>` the same way `status`'s `close_on_trunk()` does. If the commit is gone, or git can't read the line, it gives the refusal: `<change> is recorded landed, but <base> no longer holds its Close <change> commit, so nothing is merged or closed again`. It lives in `landing.py` because the train and the landing both call it.
- **The way on.** `close_back()` says to put `Close <change>` back on the base first (`git reflog <base>` shows where it was), then run `/sdlc:close <NNN>`.
- **The reading.** `_unfinished()` now returns each landed member with a standing worktree together with that check's answer. When the first such member's `Close` is gone, the reading stops the train with the refusal and the way on.
- **The landing.** `_finish_landed()` refuses before it even reads `close --check`, so `sdlc.py close` never runs.
- **`train --stop`.** It still leaves such a change as it is. Its `left_unfinished` entry names the way back rather than `/sdlc:close` alone, which would merge the change again. D2 didn't ask for this; I added it because the old way on would have led straight to the double landing.

**The test.** `test_a_landed_change_whose_close_the_base_lost_is_refused_never_closed_again`, in `tests/test_train.py`, moves `main` back past the `Close` with `git reset --keep`, as a person would. It checks:
- the reading says `stop`, naming the lost commit;
- `land --close` refuses the same way;
- no `close` call runs;
- `main`, the train's record and the worktree are unchanged;
- `train --stop` gives the way back.

**Broken runs**, each restored with Edit and rerun green:
- With the check off in `_finish_landed()`, the test went red on its assertion, and `sdlc.py close` ran and exited 0. That is the second landing D2 guards against.
- With the reading's refusal off, it went red because the reading named `finish` instead of `stop`.

**Other updates**
- In `tests/test_train_lifecycle.py`, the `landed` cell for `_land_close_step` is now this refusal, because the fixture has no `Close` on its base. The `_unfinished` cell follows the new signature.
- `tests/test_modules.py` lists `close_gone` and `close_back` in `landing.py`.
- `resume.md`, `steps.md`, the factory README and `train.py`'s docstring now say a change whose `Close` the base lost is refused, never finished.

- BUILT: D2: before finishing a landed member, the train's reading (`_unfinished()`) and `land <NNN> --close` (`_finish_landed()`) check, through `landing.close_gone()`, that the base branch's first-parent line still holds its `Close <branch>`; where it doesn't, both refuse, naming the change and the lost commit, and run no `sdlc.py close`; a test in `tests/test_train.py` moves the base back by hand and fails if either one runs close.

## Evidence

- **New test and its neighbours:** `uv run --group dev pytest -q tests/test_train.py -k "close_the_base_lost or worktree_standing_is_finished_first or another_deploy or stop_leaves_a_landed"`: 5 passed.
- **Check off in `_finish_landed()`:** `-k close_the_base_lost` failed at `assert code == 1 and lost in out["refusals"][0]` with `assert (0 == 1)`, close's own report shown. On the first try, with `update-ref`, close's `--check` refused on a dirty main checkout. I switched the test to `git reset --keep` so the checkout stays clean.
- **Refusal off in the reading:** it failed with `assert (0, 'finish') == (0, 'stop')`.
- **Lint:** `ruff check .` gave all checks passed. `ruff format --check .` gave 576 files already formatted.
- **Targeted run:** `pytest -q -n 1 tests/test_train_lifecycle.py tests/test_modules.py tests/test_train.py tests/test_train_loop.py tests/test_land_direct_train.py tests/test_land_pr.py`: 716 passed, 1 skipped.
- **Acceptance:** `sdlc.py accept 792` passed, `"warnings": []`.
- **Docs search:** I grepped the docs that describe `finish` and updated the four places named above.
- **Full gate:** `factory.py check 792` gave "Remote gate passed: run 52918848203" and "✔ Validation passed". It warned again that the gate mirror's Actions budget runs out in about 0.6 days (today, 2026-12-31), and that raising it by $4 would carry it to the month's reset on 2027-01-01.
