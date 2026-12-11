VERDICT: PASS

- PREEXISTING: [correctness] scripts/closing.py:791: the scripts' own git calls (this commit loop, ship's commit, `rebase --continue`, the push) still inherit the plugin's environment. A host's git hook that calls a bare `python` therefore still gets the plugin's interpreter. The spec's R4 covers only `_sh(...)` children, so this is for a later change: give the git calls that fire hooks `host_env()`.

## Notes

**Requirements.** I found code and a test for each of R1–R10.
- All five factory host children still go through `child_env()`, which now starts from `host_env()`.
- Every `_sh(...)` child in `scripts/` passes `env=host_env()`, and so do `_handoff()` and `_run_own()`.
- The gate record's new line sits after `Exit:`.

**Done well**
- The rule takes only the folder `sys.prefix` names and compares whole path components, so a person's own venv and a sibling such as `env-other` survive.
- The copies are pinned.
- The AST test also fails if it loses sight of a call site.
- R8 exercises the real `uv run --script` start rather than a monkeypatched one.

**Checks I ran**
- `factory.py` declares `dependencies = []`, so I checked with a throwaway script that uv still gives such a script its own environment (uv 0.13.5, macOS). It does, so the strip applies to the factory too.
- With a symlinked `UV_CACHE_DIR`, `sys.prefix`, `VIRTUAL_ENV` and the `PATH` entry were spelled the same, so the text comparison holds there. I did not check this on Windows.
- `uv run --group dev pytest -q tests/test_modules.py::test_every_core_host_command_gets_host_env tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s tests/test_adoption.py::test_a_host_command_finds_the_persons_python`: 3 passed.
- The round gate record is green (`./round-check.sh`, `Scope: round`). I did not rerun it.

- NIT: tests/test_modules.py:662: `CORE_HOST_CHILDREN` is a set of function names, so `cmd_release`'s two commands (`after_bump`, `prepare`) count as one, and losing sight of either would not fail the test; count the call sites per function {tests S low}
- NIT: tests/test_hand_gate.py:625: no test covers `python_found()`'s `python3` fallback, so dropping it would pass; add a `PATH` holding only a fake `python3` {tests S low}
- NIT: plugins/factory/scripts/factory.py:5946: `Python:` is worked out after the check has run, though the spec's Design says before it; a check that creates or removes an interpreter on its `PATH` would be recorded wrongly. The same applies to `cmd_gate` in `scripts/sdlc.py` {robustness S low}
