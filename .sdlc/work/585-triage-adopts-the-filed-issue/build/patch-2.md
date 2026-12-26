The landing gate failures are fixed, and the full gate on the stacked tree now passes (remote run 51929705132, plus both plugin validations). No git command was run, and nothing is committed.

## What broke

Every failure in `land-2.gate.md` was the same error: `TypeError: _Run.once() takes 3 positional arguments but 4 were given`, raised at `scripts/register_github.py:650`. Change 587, below this one in the stack, took the `landed` argument out of `_Run.once()`. Under 587's new rule, each step checks the fresh read itself before it writes. This change's `_Run.filed()`, which adopts an issue someone filed, still passed `landed`.

## What I built

In `_Run.filed()`, I dropped the `landed()` callback and call `self.once(key, call)` as 587's other steps do. I kept the check `landed()` made, in 587's form: before writing, the step reads the fresh view. If it already shows the kind label a stopped run put on the issue, the `adopt:` key is recorded as done and no second label edit is sent.

`test_an_adoption_stopped_part_way_finishes_once` already covers that check. With it turned off, the test went red on its assertion; with it restored, the test passed again. plan.md has a two-line "Patch round 2" note. Nothing else changed, and no requirement, decision or impact is involved.

- FIXED: tests/test_register_github.py::test_triage_on_issues
- FIXED: tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it
- FIXED: tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once
- FIXED: tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed
- FIXED: tests/test_register_github.py::test_a_change_takes_an_adopted_issue
- FIXED: tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title
- FIXED: tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back
- FIXED: tests/test_register_github.py::test_preflight_names_a_filed_own_issue
- FIXED: tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[mark-removed]
- FIXED: tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[seed-marker-planted]
- FIXED: tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark
- FIXED: tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread
- FIXED: tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal
- FIXED: tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal
- FIXED: tests/test_register_github.py::test_triage_tells_an_adopted_issue_once
- FIXED: tests/test_archive.py::test_sync_and_close_keep_the_filed_text
- FIXED: tests/test_intake.py::test_intake_never_offers_an_adopted_issue

## Runs

- `test_register_github.py`, `test_archive.py`, `test_intake.py` and `test_modules.py`, all of each file: 479 passed.
- Ruff: clean. `vet --strict`: 0 problems. `accept 585`: all 4 checks pass.

## Evidence

```
$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests
$ uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_archive.py tests/test_intake.py tests/test_modules.py
$ uv run --quiet --script scripts/sdlc.py vet --strict
$ uv run --quiet --script scripts/sdlc.py accept 585
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
```
