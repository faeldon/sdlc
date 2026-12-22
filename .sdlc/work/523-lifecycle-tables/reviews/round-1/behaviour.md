VERDICT: PASS

## Notes

**What was run**
- The six test files the spec's Verification names (the four lifecycle files, `test_feature_map.py` and `test_modules.py`) passed: 295 tests in 91.85 s. The slowest single test took 6.34 s.
- In a throwaway repo, the two guard fixes behaved as R15 and R16 say:
  - `factory.py stage 001 test` on a change at `plan` was refused, naming `design or build`, and the line stayed `plan`.
  - `stage 001 build` moved it, and running it again succeeded.
  - On a dropped change, `sdlc.py ship` refused and named `/sdlc:close 001`. `stage 001 build` was refused, and the line stayed `dropped`.
- R11 (no build on a change still in a landing train) was checked only through `test_train_lifecycle.py`, not by hand.
- I read the build skill's and autopilot's `stage` calls against the new table and found none that it now refuses. The patch round's instructions leave the stage alone.
- The suite's result for this round is the gate record, `build/round-1.gate.md`: PASS, with `Scope: round`.

**`checks.md`**
- *the docs name each table*: I expect it to pass. I read this in the diff and did not run it.
  - `docs/CONTRIBUTING.md` now has the heading *The lifecycle tables*, naming all five tables, `test_stage_lifecycle` and `test_lifecycles`. The old *A patch round's states* heading is gone.
  - `AGENTS.md` names all five tables.
  - The factory README names the stage, patch, train and member tables.

**Not run**
- How GitHub renders the five diagrams in `docs/PROCESS.md` is still the person's check.
- The whole suite's time before and after was not measured here.

## Evidence

```
$ cd <path-to-clone> && uv run --group dev pytest -q -n 1 --durations=15 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_feature_map.py tests/test_modules.py
$ cd <tmp>/tmp.98W6Ca226G/repo && P=<path-to-clone>; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 test; echo "plan-to-test=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "plan-to-build=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "rerun=$?"; git commit -qam build; uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; git log --oneline -3; grep stage: .sdlc/work/001-reopen-drafts/intent.md
$ cd <tmp>/tmp.98W6Ca226G/repo && P=<path-to-clone>; printf '\n## Dropped\n\nNot needed any more.\n' >> .sdlc/work/001-reopen-drafts/intent.md && uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/scripts/sdlc.py ship 001; echo "ship=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "stage-dropped=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; git status --short
```
