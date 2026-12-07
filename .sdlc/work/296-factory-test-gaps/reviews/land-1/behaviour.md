VERDICT: PASS

## Notes

- **What was run:** the change only touches tests, so its Approach names no user-facing command. The closest end-to-end path is its stated outcome: each of the five rules has a test that passes on today's code and fails when the rule is broken. I checked this again in a fresh scratch clone at `3f26e6ec521b09f4b59881d9b50ebb97bdfb0d4d`, the worktree's HEAD, and removed the clone afterwards.
- **On today's code:** all six new or changed tests passed.
- **With each rule broken**, the matching tests failed. The first three mutations ran together, each reaching its own test.

| Nit | What I broke | Result |
|---|---|---|
| 2026-12-04-35 | removed the upgrade cutoff behind `person_steps()` | test failed |
| 2026-12-04-62 | ignored `state["answered"]` when picking the reviewer | test failed |
| 2026-12-04-63 | removed `handback` from `board.py`'s full-track rule | test failed |
| 2026-12-04-58 | removed the gate and accept exclusion in `_met_lock()` | test failed |
| 2026-12-04-58 | removed the `problem` words in `_met_lock()` | test failed |
| 2026-12-05-4 | let a resolve's result be written to any change in the train, ejected ones included, not only live ones | both tests failed |

- **What the ejection tests catch:** both fail because the ejected change's train entry gets rewritten. Neither failure shows the `ejected` field itself being cleared.
- **Scope:** the diff changes only `tests/` and the change's own `.sdlc/work/` folder, as the intent requires.
- **Gate:** the landing gate record, `build/land-1.gate.md`, is a PASS on build `3f26e6ec521b09f4`. I did not run the suite again.
- **Checks:** the change has no `checks.md`, so there are no acceptance checks to predict. It has no `decisions.md` either.

## Evidence

$ git diff 121952eb75f3e6c920a32297ca6c9879623b4db9...HEAD --stat && git status --short && ls -R .sdlc/work/296-factory-test-gaps

$ rm -rf /tmp/bhv296 && mkdir -p /tmp/bhv296 && git clone -q . /tmp/bhv296/repo && git -C /tmp/bhv296/repo rev-parse HEAD && git rev-parse HEAD && cat > /tmp/bhv296/mutate.py <<'EOF'
import sys
from pathlib import Path

path, old, new = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
text = path.read_text()
assert text.count(old) == 1, (old, text.count(old))
path.write_text(text.replace(old, new))
EOF

$ cd /tmp/bhv296/repo && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_board.py::test_a_handback_step_fills_the_track tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry

$ cd /tmp/bhv296/repo && python3 ../mutate.py plugins/factory/scripts/factory.py ' + ([upgrade["round"]] if upgrade else []))' ')' && python3 ../mutate.py plugins/factory/scripts/factory.py '(state.get("answered") or state).get("reviewers")' 'state.get("reviewers")' && python3 ../mutate.py scripts/board.py 'if step in ("handback", "done"):' 'if step == "done":' && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_board.py::test_a_handback_step_fills_the_track

$ cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py ' and result["argv"][0] not in ("gate", "accept"):' ':' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock

$ cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py 'words = [out.get("problem") or "", *(out.get("refusals") or [])]' 'words = [*(out.get("refusals") or [])]' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock

$ cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py 'if state is None or folder.name not in train_live(state):' 'if state is None or folder.name not in state["changes"]:' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
