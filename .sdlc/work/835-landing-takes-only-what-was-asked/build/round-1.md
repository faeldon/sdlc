I built both halves of 835 and left them uncommitted: a person's train now begins only with changes its last landing question asked about. A change that an earlier person's train committed, and a later person's train lands, now gets the later landing's `signals=`. The full gate is green; the last `check 835` exited 0 with no code edited after it.

**What changed in the code**
- **The refusal.** I pulled `way_refusal()`'s comparison against the recorded question's `batch` out into one helper, `train.uncovered()`, and `--way direct` now uses it too. A new `asked_refusal()` runs in `_train_begin()` for `--by person`, after `way_refusal()` and before the pull or any state write. It refuses when a change isn't covered, naming each one and pointing to `/sdlc-factory:land`. It also refuses when no record reads (missing, won't parse, wrong shape); that message names every change as unasked. Part of the batch still begins, and `--by auto` and `--by autopilot` behave as before.
- **The rewrite.** `_relanded_by_person()` now also matches `by=person` and amends only when the message text would change, so a rerun makes no commit. A change the marshal added mid-train (`joined`) keeps its own rule.

**Tests**
- New: `test_begin_by_person_refuses_a_change_its_question_didnt_cover` (four cases: a change outside the batch, no record, an unreadable record, a misshapen one) and `test_begin_by_person_takes_part_of_its_questions_batch`. I also extended `test_only_the_persons_train_records_a_relanded_landing_as_theirs` with a person → put back → person case and a rerun check.
- Changed: five test cases that expected a begin with no covering record are now covered by the refusal test, so I removed them. They are the missing, unreadable and wrong-batch cases in `test_begin_by_person_records_the_kinds_its_question_showed`, `unrecorded` in the cases test and `unasked` in the checks test in `test_train_loop.py`.
- One thing the intent didn't foresee: a clear batch is landed `--by auto`, so `land-check --asking` writes no record for it. Helpers and tests that began a person's train on a clear batch would all refuse. I added `train_driver.asked_about()`, which writes the record directly (no `land-check` run, so the gate isn't slower) and does nothing when the batch is already covered. It's called from `ask_first()` on a clear batch, from the person-begin helpers in `test_land_pr.py` and `test_train_loop.py`, and before each direct person-begin in `test_train.py`, `test_land_base.py`, `test_land_question.py`, `test_train_gate.py` and `test_train_lifecycle.py`.

**Prove it can fail** (each broken with Edit, run by name, then restored and rerun green)
- Refusal: changing the guard to `by == "nobody"` turned all four refusal cases red on `assert code == 1`.
- Part of the batch begins: making `uncovered()` flag any subset turned `test_begin_by_person_takes_part_of_its_questions_batch` red on its `(1, None, None) == (0, 'begun', ['002-bb'])` assertion.
- An earlier person's `signals=` is rewritten: taking `person` out of the regex turned `test_only_the_persons_train_records_a_relanded_landing_as_theirs` red on its `signals=checks` assertion.
- A rerun makes no commit: disabling the "text unchanged" check turned the same test red on `a rerun commits nothing`. I first checked this with `rev-parse HEAD`, which didn't catch it: an amend in the same second keeps the same hash. So the test compares the reflog instead, which went red.

**Docs**
- `plugins/factory/README.md` and `plugins/factory/skills/land/SKILL.md` each got a sentence on the refusal.
- `docs/REFERENCE.md` got one on a relanded change's `signals=` being rewritten even when an earlier person's train committed it.
- I searched with `git grep -n "train --begin --by person"` and `git grep -n "signals="` across `docs/`, `README.md` and `plugins/`. Nothing else needed changing, and no counts or lists changed.

No `plan.md` and nothing left in `notes.md`. The behaviour reviewer should stay in, since this diff changes how a train begins, so there is no skip line.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_train.py -k "didnt_cover or part_of_its_questions or relanded_landing_as_theirs or records_the_kinds_its_question"`: 5 failed before the code (the four refusal cases began a train; the relanded test kept `signals=open`), then 10 passed with `direct` added to the filter.
- `-k "didnt_cover"` with the guard broken: 4 failed on `assert 0 == 1`. `-k "part_of_its_questions"` with `uncovered()` broken: 1 failed on its assertion. `-k "relanded_landing_as_theirs"`: red with `person` out of the regex, green with the equality check disabled under the `rev-parse` assertion, red under the reflog one, then green once the code was restored.
- `uv run --group dev pytest -q -n 6` per file: `tests/test_train.py` 81 passed, `tests/test_land_pr.py` 79 passed, `tests/test_train_loop.py` 225 passed with 1 skipped, `tests/test_land_base.py`, `tests/test_land_question.py` and `tests/test_train_lifecycle.py` 273 passed, `tests/test_train_gate.py` 77 passed.
- `uv run --group dev ruff check tests plugins`: all checks passed. `uv run --group dev ruff format --check tests plugins`: 317 files already formatted.
- `factory.py check 835`: red three times while I found the test call sites (first in `test_land_pr`, `test_train_loop` and `test_train`; then `test_land_base`, `test_land_question` and `test_train_lifecycle`, plus one E501; then `test_train_gate`). The last run exited 0: "Remote gate passed: run 53167994683", "✔ Validation passed".
