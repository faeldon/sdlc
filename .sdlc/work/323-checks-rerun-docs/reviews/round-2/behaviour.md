VERDICT: PASS

## Notes

**What the rework should do, and does**
- **Land question:** I generated the fullest form with `land_question()` and compared it with the skill's copy. The only differences are the placeholders and the skill's parenthetical about passed checks. "filed as bugs", which round 1 flagged, now matches.
- **Rerun wording (D1, qualify both):** `guide/process.md` and `docs/FEATURES.md` now match the code.
  - `_land_readiness()` asks for `accept` before the commit only when the checks haven't passed on the change as it stands.
  - A change the train rebases runs them again. The named tests for this pass.
- **Guide's narrower phrase:** it says the train moves the change "onto those landing ahead of it". From reading the code, I believe a first change rebased only because the base moved also reruns them. This is too small to rework.
- **Docstring:** `_run_check()`'s reads as the intent asks. The other places `factory.py` runs a host command through `_sh()` are `_run_setup()`, `_serve()` and `shots()`.
- **Unread cap:** the skill's copy still leaves out the script's ", not counting an unread scope's unknown cap" variant. The intent doesn't ask for it.
- **Setup record and suite:** `drift` reports nothing under `breaking`, `refresh` or `report`. The round's gate record, `build/round-2.gate.md`, is green with `Scope: round`.

**`checks.md`, read and not run. I expect all four to pass:**
- **`_run_check()`'s docstring:** both new phrases are there once whitespace is collapsed, and the diff removes the old "one place" phrase.
- **Feature map:** the `checks.md` entry is one line containing `factory.py accept`, "unless the build" and "once the train moves the change".
- **Process guide:** the Acceptance bullet contains the whole quoted sentence once whitespace is collapsed.
- **Land skill:** the "slow gate … skills'" text and the "filed as bugs" clause are there, and the diff removes "its build check run once".

## Evidence

$ uv run --group dev python <tmp>/tmp.2AQuBVBdR4/q.py "$PWD"
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_feature_map.py tests/test_defaults.py
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
