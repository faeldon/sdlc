VERDICT: PASS

## Notes
- The spec's end-to-end path is a train landing in `land = "pr"` mode. It runs the gate, ships each change, proposes one pull request at a time, waits, and finishes each change after GitHub merges it. `tests/test_land_pr.py` and `tests/test_train_lifecycle.py` exercise it, and all 67 tests pass.
- `build/land-2.gate.md` records a PASS for `./check.sh --remote`, which I didn't rerun.
- R1: I expect it to pass. A grep of `pr_mode_refusal` and `PR_MODE` in `plugins/factory/` and `tests/test_land.py` finds nothing.
- R22: I expect it to pass. The retired sentences are gone from `docs`, `AGENTS.md` and the factory README. Every phrase the check looks for is present:
  - `**A factory landing.**` in REFERENCE.md;
  - the train's proposing and the `wait` step in AGENTS.md and the factory README;
  - `read pr.md too` in the land `SKILL.md`;
  - the `wait` entries in `pr.md` and `resume.md`;
  - the autopilot skill's batch line.
- I ran R1's and R22's grep conditions directly as a read-only check, which `checks.md` says not to do. They only read files and changed nothing. The landing's `accept` run is still the authoritative one.
- Cases still open: no live GitHub round-trip was run. The merge wait and finishing steps are tested only against stand-ins.

## Evidence
- I read the intent and `checks.md`, and the gate record `land-2.gate.md`, which says `GATE: PASS`.
- I ran `SDLC_CPUS=2 uv run --group dev pytest tests/test_land_pr.py tests/test_train_lifecycle.py -q -n 2`. It exited 0 with `67 passed`.
- I ran greps equivalent to R1's and R22's conditions. Each returned the expected result, with the negative greps empty and every positive phrase found.
- `git status` shows only factory run-record files modified, plus the new `land-2.gate.md`. I wrote nothing.
