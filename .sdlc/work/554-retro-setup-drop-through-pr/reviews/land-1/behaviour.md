VERDICT: PASS

The spec names no command beyond the pull-request path, so I ran the closest one: the tests for the record pull-request lifecycle. All 203 passed, and I expect both checks in `checks.md` to pass.

## Notes
- **Gate:** `build/land-1.gate.md` reads `GATE: PASS` at build 2eaa406e, which matches HEAD. I didn't rerun the gate.
- **`checks.md`, "Its limits" (R26):** I expect it to pass.
  - The limits text names `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage`.
  - It contains none of `setup`, `retrospective`, `` `Drop` `` or `a drop`.
  - The section holds `Sdlc-Counted`, `sdlc-records.json`, `sdlc-retro-`, `sdlc-setup-` and `refs/sdlc/dropped/`. The grep counts were 1, 1, 1, 1 and 2.
- **`checks.md`, "pr-check" (R27):** I expect it to pass. `pr-check` never named these commits, and `land-accept.md` records four earlier passes of both checks, the last one on this build.
- **Not run:** I didn't run the factory or the real GitHub flow. Pull-request mode is covered only by the tests and the scripted checks.

## Evidence
- `git rev-parse` gave HEAD `2eaa406e`, the build the gate record names.
- I extracted the *Landing through a pull request* section of `docs/REFERENCE.md` the way R26's check does. The limits list holds the idea, bug and triage entry, the factory, auto-merge, signing and numbering points, and nothing about setup, a retrospective or a drop.
- `SDLC_CPUS=2 uv run --group dev pytest -q tests/test_record_pull_request.py tests/test_record_lifecycle.py -n 2` gave 203 passed in 142s.
