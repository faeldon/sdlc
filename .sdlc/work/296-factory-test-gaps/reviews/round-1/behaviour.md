VERDICT: PASS

## Notes

**End-to-end path.** The intent names no command a person runs, since the change is tests only. I used its Outcome: each of the five tests passes on today's code and fails when its rule is broken.

- **Passing:** in a scratch copy of the worktree, the seven selected tests passed. These are the new or tightened tests and the existing neighbouring person-steps test.
- **Failing when broken:** I broke each rule in the scratch copy, one at a time, and restored the file after each. The script itself exits 0; the exit for each mutation is in its output, and every one was 1.

| Nit | Rule broken | Result |
|---|---|---|
| 2026-12-04-35 | upgrade round dropped from `person_steps()` | the upgrade test failed |
| 2026-12-04-58 | gate and accept exclusion dropped from `_met_lock()` | the lock test failed |
| 2026-12-04-58 | `problem` dropped from `_met_lock()` | the lock test failed |
| 2026-12-04-62 | the run's reviewers read instead of the answered round's | the prompt test failed |
| 2026-12-04-63 | `handback` removed from `board.py`'s track branch | the board test failed |
| 2026-12-05-4 | live check removed from `train_names()` | both ejection tests failed |

The board test fails with a `TypeError`. From reading `board.py` and `_states()`, this is because the card has no progress track once `handback` is gone, so it is the broken rule that fails it.

**Scope.** The diff against the merge base touches only four files under `tests/`.

**Suite.** I didn't run the whole suite. The round's gate record, `build/round-1.gate.md`, ends in a pass on its second attempt. The first attempt failed on a duplicated test helper name, which the builder's report says was renamed.

**checks.md.** The change folder has none, so there are no acceptance checks to predict.

**Evidence correction.** The earlier reply cited its first command with a placeholder path that was never run. I ran it again from the worktree without the `cd`, and cite it that way below. The mutation script stopped on its first run here because one search string matched two lines. I narrowed that string, and the cited run is the complete one.

## Evidence

$ ls -R .sdlc/work/296-factory-test-gaps && git log --oneline -5 && git status --short && git diff $(git merge-base HEAD main) --stat
$ git diff $(git merge-base HEAD main) -- tests
$ d=$(mktemp -d /tmp/behav296.XXXXXX) && rsync -a --exclude .git --exclude .venv --exclude __pycache__ ./ "$d"/ && echo "$d"
$ cd /tmp/behav296.ksUShL && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_factory_loop.py::test_person_steps_read_the_run_s_builder_reports tests/test_board.py::test_a_handback_step_fills_the_track tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry -rs
$ python3 -I /tmp/mut296.41RAFH/mutate.py /tmp/behav296.ksUShL
$ git status --short
