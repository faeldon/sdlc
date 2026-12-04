VERDICT: CHANGES

- CHANGE: tests/test_autopilot.py: R5 says the run runs `train --cancel` once when a train is under way, and no test covers it. `test_a_run_ends_when_its_code_changes_under_it` only edits a file during a `gate` step, with no train running. Add a case where the code changes while a `train` step is in flight. It should assert that `run_step` got exactly one `train --cancel` and that no further step started. Without it, deleting the `"train" in running` branch for `code_changed` would still pass.
- CHANGE: tests/test_autopilot.py: R2 says the cause names up to five paths, and nothing exercises the cap. The same gap applies to the five-file cap in R5's reason. Both are caps in code (`runs[:5]`, `moved[:5]`) that no test would catch if removed. Add one assertion for each with six touched or changed files.

## Notes

- The gate record, `build/round-1.gate.md`, is `GATE: PASS` from `./check.sh`, exit 0, in 314.8s. I did not read a test count from it. I ran the 10 new and changed 248 tests by name, in the foreground: `uv run --group dev pytest -q tests/test_autopilot.py -k "<the 248 test names>"`, which gave 10 passed, 80 deselected.
- Well covered:
  - R1: the first test asserts the exact path list against the real repo and that each listed directory exists. The second covers the outside case with an empty list.
  - R2: the hold fires with `guards = []`, and the sibling test shows `plugins/factory/README.md` is not held.
  - R3: the end-to-end test asserts the held place and the cause, that the change is never named in `land-check` or `train --begin`, and that `factory.py` is byte-identical afterwards. It would fail without the hold.
  - R4: the digest test checks the key shape, no `__pycache__`, no skills, docs or tests keys, and a clean `git status`.
  - R5: it checks the reason in both `--summary` and `summary.md`, that no step starts after the gate, and that a resumed `--run` starts nothing.
  - R6: it deletes `code` from the state and changes a file, and the run still lands.
  - R8: the test covers both the outside case and the paths case.
- R9's test checks for the phrase `whatever \`guards\`` in both the README and the `SKILL.md`, and that the old clause is gone from the README. The README diff shows the clause removed.
- R7: the only edit to existing tests is the docstring of `test_default_guards_hold_the_sensitive_paths`, as the spec allows.
- NIT: tests/test_autopilot.py:2204: the mid-file `import hashlib  # noqa: E402` could go in the top import block {style S low}
- `checks.md`: none exists for this change, and none is needed.
