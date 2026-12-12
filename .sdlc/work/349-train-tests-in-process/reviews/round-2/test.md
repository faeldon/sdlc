VERDICT: CHANGES

- CHANGE: .sdlc/work/349-train-tests-in-process/checks.md: the R10 check ("No plugin script or adoption test changes") diffs from `git merge-base main HEAD`. That fails for reasons outside this change when a landing train stacks it on an earlier change. There `main` hasn't moved, so the merge base is main's tip and the diff includes every earlier stacked change's commits. One edit under `scripts/` or `plugins/` among them fails the rerun, and the landing stops with "ship it by hand". Diff from this change's own base instead: the parent of the first commit in `main..HEAD` that touches `.sdlc/work/349-train-tests-in-process`, or `HEAD` when there is none yet. For example: `first=$(git log --reverse --format=%H main..HEAD -- .sdlc/work/349-train-tests-in-process | head -n 1); base=${first:+$first^}; test -z "$(git diff --name-only "${base:-HEAD}" -- scripts plugins tests/test_adoption.py tests/uv_run.py)"`.

## Notes

**Changes kept from round 1: all four are made.**
- Both parity tests are now marked `portable`.
- `test_this_files_steps_run_in_process` covers `test_train.py`'s fixture.
- The step-shape test now pins argv, a separate directory for each step, the environment, empty stdin, and `said` as stderr or else stdout.
- `checks.md` exists. The R12 check greps each file on its own and squeezes the driver's lines.

**Checks** (the builder also cited them; I ran the three `sh` blocks on the tree as it stands, and each exited 0):
- **R10:** can fail on a script edit and passes alone today, but has the stacking fault above.
- **R11:** would fail if a test were removed or renamed, and leaves the tree unchanged. It shares the merge base, but a stacked earlier change would have to delete a test for that to matter.
- **R12:** would fail without the docs, the marker registration or the helper.

**Run**
- The gate record's latest attempt is `Verdict: PASS`, `Scope: round`, `Exit: 0`, `./round-check.sh`, 658.3s. Its last 80 lines hold only plugin validation, so it shows no test count.
- Attempt 1 failed with `1 failed, 5504 passed, 61 skipped`, on `test_every_portable_test_s_helpers_name_their_encoding[test_land.py]`. The `newline="\n"` edit in `_repo` fixed it.
- `uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "in_process or held_lock or module_cache or script_process or git_calls_leaves or boundary_set or this_files_steps"`: `11 passed, 447 deselected`.
- `uv run --group dev pytest -q tests/test_windows.py -k "test_land.py or test_train.py"`: `4 passed, 248 deselected`.

**Nits from round 1, all still true**
- NIT: tests/test_land.py:352: `LOOP_MARKERS` is empty before the step, so dropping `factory.LOOP_MARKERS.update(markers)` from `_as_a_child` still passes; seed one entry first {tests S low}
- NIT: tests/test_land.py:303: the cache scan matches names without their module, so a new `_READERS` or `_TRUNKS` in another script counts as reset when it isn't; compare `(file, name)` pairs {tests S low}
- NIT: tests/in_process.py:48: `("board", "_HISTORY")` is never reached, because `sdlc` has no `board` attribute and `_load_board()` builds a fresh module each time; `_bound` skips it silently {tests S low}
