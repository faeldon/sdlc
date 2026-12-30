VERDICT: PASS

This is a pure move, and each requirement has a guard that fails without it. I did not run the gate or the whole suite. I ran only the proof script.

## Notes

- **Moved exactly:** I ran the builder's `/tmp/b726/prove.py` against `HEAD:scripts/closing.py` and the two new files. It printed "moved 100 names; stayed 134; faults 0". The build report shows it going red (`AST GIT_NEEDED`) when `GIT_NEEDED` is changed. The script is not kept in the suite, which is what the intent asked for.
- **No copy or alias left in `closing.py`:** `test_no_name_is_defined_twice_across_the_landing_ways` now covers `land_change`. The report shows it red on a planted `_close_pr = None`.
- **`[review] sensitive`:** `.sdlc/config.toml:79` names `scripts/land_change.py`. `test_the_landing_code_is_reviewed_in_depth` is red when the line is removed.
- **Who may push:** `CORE_SOURCES` takes the new file with two planted-push rows. The report shows `test_only_the_named_steps_push` red at `[3, 1, 1]` on a planted push.
- **The 100-line cap and the lifecycle readers:** `land_change` is in `LANDING_WAYS`, and every `module == "closing"` rule now covers it too. `test_no_reader_of_the_state_is_left_out` is red on a planted reader.
- **Modules read nothing while loading:** `test_the_modules_read_nothing_while_loading` caught the first `REMADE` move, so `REMADE` stayed in `closing.py`.
- **Old landings finish under the new code:** A temporary test ran the base commit's scripts. They proposed one change and stopped a second partway through a direct landing, and the new code finished both. Breaking `_finish()` turned the first one red. The test was deleted, as the intent asked.
- **No test's expected value changed:** the collected ids went from 11,909 to 11,922, with only additions.
- **The gate:** `build/round-1.gate.md` shows PASS on attempt 1, with the round scope and exit 0. The builder's evidence record shows the full check ending "Validation passed" after one fix, which the evidence record confirms. The first remote gate failure, `test_the_pr_reading_docstring_holds_the_rules`, was fixed and the gate re-run.
- **No `checks.md`:** the change has none, and none is needed.
- **Not a reader of an agent's reply:** nothing here judges a freely written reply.
- NIT: tests/test_skills.py: the push guard's regex misses a push written `sdlc._git(c.main, "push", …)`. It was already there, and the builder noted it for `notes.md`. {robustness S low}
