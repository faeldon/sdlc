The full gate is green: ruff is clean, the suite passes, and `claude plugin validate --strict` passes.

# Round 1 report: 792-a-landing-finishes-every-close-it-started

All work is uncommitted on the change's branch. Nothing was committed, pushed or stashed. The register and `spec.md` are untouched.

## What was built

1. **The train finishes the closes it started (R1–R7).**
   - **New step.** `train.py` gains `_unfinished(state, trees)`: the landed members whose worktree still stands, in the train's order. `_train_reading()` names the new step `finish` for the first of them, before every other step. `finish` is in `TRAIN_STEPS`, and `RUN_STEPS["finish"]` is the same `land {change} --close`.
   - **Running it.** `landing._land_close_step()` routes a landed member to `_finish_landed()`. That function reads `close --check`, asks `_approved()` (a deploy or cleanup the yes didn't name stops it), then runs `sdlc.py close <NNN>`. Close resumes from its own record, so nothing is pushed or filed twice. It falls back to the train's own `fixes_unknown` (from 780) for an old state.
   - **A failed close after its `Close` landed.** In the local, direct and pull-request paths alike, a close that fails once its `Close` has landed stops through `_landed_stop()`. The stop names the change, that it landed on the base, the steps left and close's refusal. Its way on is `rerun /sdlc-factory:land, which finishes it, or /sdlc:close NNN`.
   - **`train --stop`** names each such change in `left_unfinished`. The train state gains no key, so old states still read.
2. **Status (R8).**
   - **Shared helper.** `close_on_trunk()` is the one `git log --first-parent --grep` read; `put_back()` now calls it too.
   - **Landing line:** `landed on <base>, its close unfinished: /sdlc:close NNN finishes it`.
   - **Train line:** `landed, its close unfinished`. `train_of()` names that change first in its command.
   - **JSON.** `status --json` gets a `ready` list of `{change, kind, unfinished}` (see the decision below).
3. **The archive (R9–R12).**
   - In `trackers/github.py`, an issue counts as already archived only when all three hold:
     - `_holds()`;
     - the text above `_kept()` matches the landed body, for every reason;
     - for a shipped change, the managed labels are the wanted ones (`_labels_held()`).
   - Otherwise the existing path writes the text and labels over it. Dropped changes and filed issues keep their rules, and the tracker interface is unchanged.
4. **The unread bug's note (R13–R14).**
   - **Kept.** `land_change._keep_unknown()` keeps `fixes_unknown` in the change's PROPOSALS entry, for a proposal and for a direct landing.
   - **Recovered.** `closing.unknown_fixes()` gets it back on a rerun: from the kept entry, or else from the `Close` commit's `Sdlc-Fixes: … reported=unknown` lines, with `UNKNOWN_FIX_WHY` as the reason. It runs only while the register is on GitHub issues.
   - **Not overwritten.** A local close rerun past its commit no longer overwrites the note.
5. **Docs (R15).**
   - Updated: the factory README, `land/resume.md`, `land/steps.md` (a new `finish` bullet), the `train.py` docstring, and REFERENCE.md's *Trackers* and the `status` Landing and Train text.
   - `checks.md`: a new section, `## The docs say a landing finishes its closes`.

**Tests added:**
- `test_archive.py`: the landed-text-and-labels test, run on stale text with labels and on stale text alone.
- `test_direct_landing.py`: the direct-push variant.
- `test_register_github.py`: a filed issue keeps the filer's part.
- `test_train.py`: R1 at positions 1 and 3, R3, R6.
- `test_train_loop.py`: R2 local.
- `test_land_direct_train.py`: R2 direct, R4, R5.
- `test_land_pr.py`: R2 pull request, R7, R13 ×2, R14 ×2.
- `test_status.py`: R8 for local, direct and pull request, each alone and in a train.
- `test_modules.py`: placement of the new functions.

**Existing tests updated to the new behaviour:**
- `test_board.py`: the put-back change with a `Close` on the base now reads as unfinished.
- `test_land_question.py`: the step set includes `finish`.
- `test_train_lifecycle.py`:
  - a `landed` cell for `_land_close_step`;
  - `_unfinished` added as a reader;
  - the "train ended" fixture removes the finished change's worktree.
- `test_stage_lifecycle.py`: `closing._close_here` is listed among the readers that ask only whether a change is shipped.
- `train_driver.py`: a `finish` branch.

## Each requirement's broken run

Each break was made with Edit, the test run by name and seen red on its assertion, then restored with Edit and rerun green.
- **R1:** with the finish reading turned off (`if False and …`), the R1 tests went red, reading `done` or `close 002-bb` instead of `finish`.
- **R2:** with the same break, each R2 test went red:
  - local loop: `train: close 002-bb`;
  - direct: the reading names `close 002-bb`;
  - pull request: pr-check's `closes is unmet`.
- **R3:** with `_approved` stubbed to `([], None)`, the R3 test went red ("nothing close named left: close exited 1", with no words on the deploy).
- **R4, R5:** with the landed routing in `_land_close_step` off, `test_a_finish_that_fails_again_files_and_posts_nothing_twice` went red on the pull-request refusal.
- **R6:** with `left_unfinished` emptied, `test_stop_leaves_a_landed_unfinished_change_and_names_it` went red (`None != [...]`).
- **R7:** with the train-state fallback removed, `test_an_old_state_s_landed_unfinished_change_is_finished` went red (`fixes_unknown` None).
- **R8:**
  - with `close_unfinished` returning False, the Landing cases went red;
  - with the `_train_lines` branch off, the train cases went red (`'landed'`).
- **R9:**
  - with the old `told` and labels taken as held, both R9 tests went red on the labels;
  - with only the text check reverted, the stale-text case went red on the body.
- **R10, R12:** they keep existing behaviour, covered by `test_an_issue_already_closed_reads_as_archived` and the command tracker cases, which stay green. No new broken run.
- **R11:** with `change["body"]` used in place of `self._body(issue, change)`, the filed-issue test went red (the filer's part lost).
- **R13:**
  - with `unknown_fixes` returning at once, all three note tests in `test_land_pr.py` went red;
  - with `_keep_unknown` off, they went red on the why.
- **R14:** with the `_close_here` call removed, the local rerun test went red.
- **R15:** proved by its `checks.md` check, so no broken run.

## Runs

- **Targeted files:**
  - `pytest -n 1 tests/test_train.py test_train_loop.py test_land_direct_train.py test_land_pr.py test_status.py test_modules.py test_train_patch.py`: 719 passed, 1 skipped.
  - `pytest -n 1 tests/test_archive.py test_direct_landing.py test_register_github.py test_pull_request.py test_skills.py`: 1801 passed, 1 skipped.
- **Full gate, first run:** `factory.py check 792` on the remote gate was red on 7 tests: the 6 updated above, plus 2 unused `monkeypatch` arguments in `test_land_pr.py` caught by the suite's shape check, both now dropped. After the fixes:
  - `pytest -n 1 tests/test_train_lifecycle.py`: 43 passed;
  - `tests/test_stage_lifecycle.py` with `tests/test_suite_shape.py`: 58 passed;
  - the board and land-question tests: green.
- **Full gate, second run:** `factory.py check 792` was green: ruff clean, the suite passing, `claude plugin validate --strict` passed.
- **Remote gate budget.** The gate reported that the mirror's Actions budget runs out in about 0.6 days (today, 2026-12-31). Gates will fall back to local runs until it resets on 2027-01-01.

## plan.md and notes.md

`plan.md` is left as its unfilled scaffold, since a factory build's plan is optional. Nothing was left in `notes.md`.

- DECISION: [default: spec] Add a `ready` list to `status --json` (`{change, kind, unfinished}`) to carry R8's `unfinished: true`, since `--json` had no ready records before? Going ahead with the new key unless told otherwise.
  - OPTION: add the `ready` key — R8's JSON part holds as worded; one more key in the status JSON
  - OPTION: drop R8's JSON part and keep the text lines — no new key; a JSON reader can't see an unfinished close
  - WHY: the spec asks for `unfinished: true` on a `--json` ready record, and none existed to carry it

## Evidence

- **Lint:** `uv run --group dev ruff check .`: all checks passed. `uv run --group dev ruff format --check .`: 557 files already formatted.
- **Targeted runs:**
  - `uv run --group dev pytest -q -n 1 tests/test_train.py tests/test_train_loop.py tests/test_land_direct_train.py tests/test_land_pr.py tests/test_status.py tests/test_modules.py tests/test_train_patch.py`: 719 passed, 1 skipped.
  - `uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_direct_landing.py tests/test_register_github.py tests/test_pull_request.py tests/test_skills.py`: 1801 passed, 1 skipped.
- **First full gate:** `factory.py check 792` was red on the remote gate. The failures were:
  - `test_land_question::test_a_person_step_is_never_an_acceptance_check`;
  - `test_suite_shape::test_no_test_takes_a_fixture_it_never_uses`;
  - three tests in `test_train_lifecycle`;
  - `test_board::test_a_put_back_change_names_the_factory_s_landing`;
  - `test_stage_lifecycle::test_no_function_that_decides_by_a_stage_is_left_out`.
- **Reruns after the fixes:**
  - `pytest -q -n 1 tests/test_train_lifecycle.py`: 43 passed.
  - `pytest -q -n 1 tests/test_stage_lifecycle.py tests/test_suite_shape.py`: 58 passed.
  - `pytest tests/test_train_lifecycle.py tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_land_question.py::test_a_person_step_is_never_an_acceptance_check tests/test_suite_shape.py`: 50 passed, plus the one transitions test, then green.
- **Second full gate:** `factory.py check 792`: green, "✔ Validation passed".
- **Acceptance:** `sdlc.py accept 792`: passed, `"warnings": []`.
- **Docs-list searches:**
  - `git grep -n "status --json\|left_direct"` over README.md, docs, the factory README and the skills: brought REFERENCE.md's Landing and Train text, `resume.md` and `pr.md`'s context in line.
  - `git grep -n "fixes_unknown"` over the same docs: the factory README updated; `land/SKILL.md`, `pr.md` and `close/SKILL.md` still hold.
  - `grep` for the step bullets in `land/steps.md`: the `finish` bullet added.
  - The `train.py` module docstring updated.

I rewrote the acceptance check without `sed`. The factory can now run it before the landing, so it's no longer the person's to run. It passes, and only `checks.md` changed, so the code the gate passed is untouched.

**Why it still proves the same thing.** The `sed` ranges only narrowed each grep to one section of a file: *Where the loop stops* in `resume.md`, and *Trackers* in REFERENCE.md. Now each line greps the whole file for a phrase found exactly once there, in the sentence this change wrote. I counted each phrase across its file before relying on it. A note under the section's heading says this.

The new lines in `## The docs say a landing finishes its closes`:
- **`resume.md`:** `` next step is `finish`, before any other ``.
- **REFERENCE.md:** `GitHub already closed, as a direct`, `counts as archived only once it holds the landed text and labels`, and `writes the landed text and labels over it`.
- **The factory README:** its two lines were already `grep` alone and are unchanged.

Every phrase is matched as `grep -qzE` with `[[:space:]]+` between words, so rewrapping the prose won't break it.

- DECISION: [default] (supersedes D1) Add a `ready` list to `status --json` (`{change, kind, unfinished}`) to carry R8's `unfinished: true`, since `--json` had no ready records before? Going ahead with the new key unless told otherwise.
  - OPTION: add the `ready` key — R8's JSON part holds as worded; one more key in the status JSON
  - OPTION: drop R8's JSON part and keep the text lines — no new key; a JSON reader can't see an unfinished close
  - WHY: the spec asks for `unfinished: true` on a `--json` ready record, and none existed to carry it

## Evidence

- **Acceptance:** `uv run --quiet --script scripts/sdlc.py accept 792` passed: `"passed": true`, `"warnings": []`, `"problems": []`, nothing left in the tree.
- **The read-only list:** `factory.off_list_checks(root, folder)`, the caller that reads checks through `sdlc.py checks`, returned `[]`: no check refused. My first try passed the raw block, trailing newline included, straight to `read_only_command()`. That refused it as "an empty command between separators", which is why I went through the real caller.
- **Each pattern can fail:**
  - The `resume.md` pattern run on `plugins/factory/skills/land/steps.md` exited 1.
  - The "counts as archived only once" pattern run on `README.md` exited 1.
  - The "GitHub already closed, as a direct" pattern on `git show HEAD:docs/REFERENCE.md`, the file before this change, exited 1.
- **Phrase counts:** `tr '\n' ' ' < <file> | grep -oE … | wc -l` found 1 for `` next step is `finish` `` in each of `resume.md` and the factory README. In REFERENCE.md, the "GitHub already closed" phrase is found once, in the sentence this change added.
- **Gate:** no code changed this round. The last `factory.py check 792` was green: ruff clean, the suite passing, "✔ Validation passed".
