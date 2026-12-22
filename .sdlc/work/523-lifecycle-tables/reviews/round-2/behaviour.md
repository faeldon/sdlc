VERDICT: PASS

## Notes

**What I ran**
- The six test files the spec's Verification names, plus `tests/test_lifecycles.py`, gave 324 passed.
- In a throwaway repo, the guard fixes for R15 and R16 behaved as the spec says:
  - `factory.py stage 001 test` on a change at `plan` was refused, naming `design or build`, and the line stayed `plan`.
  - `stage 001 build` moved it, and running it again succeeded.
  - After the drop, `sdlc.py ship` refused and named `/sdlc:close 001`. `stage 001 build` was also refused, and the line stayed `dropped`.
- R11, including the new refusal in `fresh`, was checked through `tests/test_train_lifecycle.py` and by reading `cmd_fresh()`, not by hand.
- The suite's result for this round is the gate record, `build/round-2.gate.md`: PASS, with `Scope: round`.

**Kept changes from round 1:** all three are made, in substance if not word for word.
- `docs/PROCESS.md` and `docs/CONTRIBUTING.md` now say which states are stored, including a train member's `landed` and `ejected`.
- `AGENTS.md` now says the guards a table names are read from it, and names `mark-spec`, `write-spec` and `tell` as the commands that still compare the stage themselves.

**`checks.md`**
- *the docs name each table*: I expect it to pass. I read this in the diff and did not run the check.
  - `docs/CONTRIBUTING.md` has the heading *The lifecycle tables*, naming all five tables, `test_stage_lifecycle` and `test_lifecycles`. The old *A patch round's states* heading is gone.
  - `AGENTS.md` names all five tables.
  - The factory README names the stage, patch, train and member tables.

**Not run**
- How GitHub renders the diagrams in `docs/PROCESS.md` is still the person's check.
- I did not measure the whole suite's time before and after.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables && uv run --group dev pytest -q -n 2 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py
$ cd <tmp>/tmp.LyUV80lvpk && P=<path-to-clone>; git init -q -b main . && mkdir .sdlc && : > .sdlc/config.toml && git add -A && git commit -qm init && uv run --quiet --script "$P"/scripts/sdlc.py new reopen-drafts --tier 1; git add -A; git commit -qm new; git status --short; grep -n stage: .sdlc/work/001-reopen-drafts/intent.md
$ cd <tmp>/tmp.LyUV80lvpk && P=<path-to-clone>; git checkout -q -b 001-reopen-drafts; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 test; echo "plan-to-test=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "plan-to-build=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "rerun=$?"; git commit -qam build; uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/scripts/sdlc.py ship 001; echo "ship=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "stage-dropped=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; git status --short
```
