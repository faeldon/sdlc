VERDICT: PASS

The change does what its spec says, both in the lifecycle tests and in a command-line trial in a scratch repo.

- **Lifecycle tests:** the four lifecycle test files, `test_lifecycles.py`, `test_feature_map.py` and `test_modules.py` gave 324 passed in 104.75 s.
- **`factory.py stage` (R15):** it refused `plan → test`, `build → design` and `test → design`, and left the `stage:` line as it was. It allowed `plan → build` and `build → test`. On a dropped change it refused `build`.
- **`sdlc.py ship` (R16):** on a dropped change it printed "002-save-drafts is dropped: /sdlc:close 002 records it. Not stamping." and exited 1, with the stage still `dropped`.
- **Train refusal (R11):** I didn't build a live train by hand. This rests on `tests/test_train_lifecycle.py`, part of the run above.
- **Gate:** `build/land-1.gate.md` records `./check.sh` as PASS, exit 0, on build 076e68d9.

## Notes

- **`the docs name each table` (the only check in `checks.md`):** I expect it to pass, and I didn't run it.
  - `docs/CONTRIBUTING.md` has the `### The lifecycle tables` heading and names all five tables, `test_stage_lifecycle` and `test_lifecycles`.
  - My search found no "patch round's states" in the three files it covered.
  - `AGENTS.md` names all five tables.
  - `plugins/factory/README.md` names the four tables the check asks of it.
- **Not run:** how GitHub renders the diagrams in `docs/PROCESS.md`; the spec leaves that to the person.
- **Scratch repo:** the trial ran in a temporary directory outside the worktree.

## Evidence

```
$ cd <path-to-clone> && uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py --durations=15
$ cd <tmp>/tmp.O5FnCTPxq4/repo && P=<path-to-clone>; uv run --quiet --script $P/scripts/sdlc.py new save-drafts --tier 1 --worktree && W=$PWD/.claude/worktrees/002-save-drafts && cd $W && I=.sdlc/work/002-save-drafts/intent.md && for st in test build design test design; do echo "== stage $st"; uv run --quiet --script $P/plugins/factory/scripts/factory.py stage 002 $st; echo " exit $?"; grep '^stage' $I; done; echo == drop; uv run --quiet --script $P/scripts/sdlc.py drop 002; echo "exit $?"; grep '^stage' $I; echo == ship; uv run --quiet --script $P/scripts/sdlc.py ship 002; echo "exit $?"; grep '^stage' $I; echo == stage build on dropped; uv run --quiet --script $P/plugins/factory/scripts/factory.py stage 002 build; echo "exit $?"; git status --short
$ cd <tmp>/tmp.O5FnCTPxq4/repo/.claude/worktrees/002-save-drafts && P=<path-to-clone>; I=.sdlc/work/002-save-drafts/intent.md; printf '\n## Dropped\n\nNot needed any more.\n' >> $I; uv run --quiet --script $P/scripts/sdlc.py drop 002; echo "exit $?"; grep '^stage' $I; git status --short; echo == ship; uv run --quiet --script $P/scripts/sdlc.py ship 002; echo "exit $?"; grep '^stage' $I; git status --short; echo == stage build; uv run --quiet --script $P/plugins/factory/scripts/factory.py stage 002 build; echo "exit $?"; grep '^stage' $I
$ cd <path-to-clone> && grep -n -E "_LIFECYCLE|test_stage_lifecycle|test_lifecycles|[Ll]ifecycle tables|patch round's states" AGENTS.md docs/CONTRIBUTING.md plugins/factory/README.md
```
