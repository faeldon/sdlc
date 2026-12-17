VERDICT: PASS

## Notes

- The end-to-end path does what the Approach describes, run through the train harness in `tests/test_train.py`:
  - After a kept review and a docs-only fix on the same base with the same batch, the second train names no `build` step and lands the change. Its build record is vouched, names `land-1 attempt 1` and says `build: reused from land-1`.
  - The build still runs in full, with nothing reused, when the fix touches a `build_when` path, when it touches a sensitive path, when the base moved, and when a change was added to the batch.
- The existing build tests I named also pass, including a red build stopping the train, an unset or invalid `build_when`, and a build round's gate never running the build.
- The line `train --run` prints has no test of its own, so I ran `_run_steps` with its `train` subprocess, plan and end stubbed out. Given a reading that carries `reused`, it printed `train: build reused from land-1 on 002-bb`.
- I didn't separately run a reordered batch, or a commit that `gc` has pruned. My verdict doesn't rest on either.
- The change has no `checks.md`, so there was no acceptance check to read.
- D1 in `decisions.md` is an open default. I ran the change as it takes that default, reusing the build from an earlier landing round's record.
- The gate record `build/round-1.gate.md` is green for `./check.sh`. I didn't run the suite again.

## Evidence

```
$ uv run --group dev pytest -v -n 1 -p no:cacheprovider ../../../tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover"
$ uv run --group dev pytest -v -n 1 -p no:cacheprovider ../../../tests/test_train.py -k "which_changes_call_for_the_build or red_build_stops or train_of_one_runs_the_build or no_build_runs_unless or build_rounds_gate_never_runs_the_build"
$ uv run --group dev python -B -c '
import importlib.util, sys
from pathlib import Path
p = Path("../../../plugins/factory/scripts/factory.py").resolve()
sys.path.insert(0, str(p.parent))
s = importlib.util.spec_from_file_location("factory", p)
f = importlib.util.module_from_spec(s); sys.modules["factory"] = f; s.loader.exec_module(f)
L = f.landing
f._slot_dir = lambda main: None
L.train_path = lambda main: None
L._run_one = lambda main, argv, cwd: (0, {"next": "land", "change": "002-bb", "reused": {"change": "002-bb", "from": "land-1"}}, "")
L._run_plan = lambda main, reading: ([], {"stub": True})
L._run_end = lambda *a: 0
sys.exit(L._run_steps(Path(".")))
'
```
