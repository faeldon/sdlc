VERDICT: PASS

- PREEXISTING: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command", but `_run_setup()` and `shots()` run host commands from the same script
- PREEXISTING: guide/process.md:292: says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept`

## Notes

The change is text only and has no spec path. The closest end-to-end path was reading each corrected sentence against the code, running `sdlc.py drift`, and running the tests that cover these files. `drift` reported no `breaking`, `refresh` or `report` items, and the 755 named tests passed. The round's gate record, `build/round-1.gate.md`, is PASS.

What I found in the code for the seven corrections:
- **Host commands:** `_run_check()`, `_run_setup()` and `shots()` (with its server start) are the places that run a host's configured commands. The other subprocess sites I read run git or the plugin's own scripts. The `landing.py` docstring, the factory README and REFERENCE.md now agree with this.
- **`SDLC_CPUS`:** `child_env(jobs)` sets it for the check, the build and agent sessions. Setup and the UI commands call `child_env()` with no `jobs`, as REFERENCE.md now says.
- **`retro.indicators` comment:** `function-heat.py`'s `FILES` holds eight scripts, and the comment no longer gives a count.
- **`verdicts` list:** `run_state.py` calls `evidence_problems()`, which reads `runs/unrecorded`.
- **Evidence brief:** records are `build/<kind>-<n>[.<role>].evidence.md`, each holding the exit and the last 20 lines of output.
- **Checks note:** the builder's quote matches the template, and `.sdlc/setup.json` records the new template.

I did not run anything from `checks.md`. From reading the files, I expect all seven checks to exit 0 and leave the tree unchanged:
1. **`landing.py` docstring:** passes. The old "the only / place" wrap is gone, and the new `_run_setup()` and `shots()` wording is there.
2. **Factory README names `shots`:** passes. The expected phrase is in the host-command sentence.
3. **REFERENCE.md and `SDLC_CPUS`:** passes. The old opening is gone, and the new phrase is there across a line wrap, which the check collapses.
4. **`retro.indicators` comment:** passes. "the four scripts" is gone, and the `FILES` phrase sits on one line.
5. **AGENTS.md `runs/unrecorded`:** passes. The expected phrase is there across a line wrap.
6. **Checks template and builder quote:** passes. Both name `/sdlc-factory:land`'s `factory.py accept`.
7. **Ship's factory brief:** passes. The old wording is gone, and `build/*.evidence.md` is named.

## Evidence

$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_nothing_local.py
$ grep -rnE "_sh\(|\bPopen\(|child_env\(|\"sh\", \"-c\"|def _run_check|def _run_setup|def shots|def cmd_shots|worktree_setup" plugins/factory/scripts/*.py
$ grep -nE "subprocess\.(run|Popen|check_output|call)" plugins/factory/scripts/*.py; grep -rn "evidence_problems(" plugins/factory/scripts
$ grep -rnE "Every host command|four scripts|output and$|ship. reruns" docs/REFERENCE.md .sdlc/config.toml skills templates defaults guide plugins/factory/agents
