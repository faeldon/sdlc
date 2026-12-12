VERDICT: PASS

## Notes

- NIT: docs/CONTRIBUTING.md:107: "A new module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts fails" says slightly more than the test does. `_module_empties()` in `tests/test_land.py` only sees names bound to an empty literal (or `set()`, `dict()`, `list()`, `threading.local()`, `None`) in `scripts/*.py` and `plugins/factory/scripts/*.py`. It doesn't read `scripts/trackers/`, and it wouldn't see a `defaultdict` or a cache decorator. Saying "a new empty module-level binding in those two folders goes in `RESET`, or in `EXEMPT` with its reason" would be exact. {docs S low}
- NIT: docs/CONTRIBUTING.md:108: `RESET` can only reach `sdlc.py` and the modules bound to it as attributes, because `_bound()` in `tests/in_process.py` does `getattr(sdlc, name)`. A `factory.py` cache listed as `("factory", …)` would be skipped silently, and the reset test would still pass. No such cache exists among the names the test finds today, so the sentence isn't false yet. The fix would be in the helper rather than the doc. {tests S low}

**Done well**
- The *The gate* paragraph in `docs/CONTRIBUTING.md` still holds after the rework to `tests/in_process.py`, `tests/test_land.py` and `tests/test_train.py`. The stand-ins, the guard on script processes, the restored process state and the `real_processes` set all match what it says.
- The new `checks.md` greps each of the three R12 files separately, so a revert of the doc paragraph alone would fail it.
- Nothing in the rework makes `AGENTS.md`, `README.md` or `docs/REFERENCE.md` false, since no script or behaviour a host sees changes.

**What I read and ran**
- **Change folder:** `spec.md` (through Verification), `plan.md`, `decisions.md`, `checks.md`, `notes.md`, `build/round-2.md` and my round-1 review. I didn't reread `intent.md` this round.
- **Work:** `git status`, `git diff` and `tests/in_process.py`.
- **Docs:** the added paragraph in `docs/CONTRIBUTING.md`, and `AGENTS.md` as given in my context. I didn't reread `README.md` or `docs/REFERENCE.md`, which I passed in round 1.
- **Commands:** a `grep` for the paragraph's line numbers, for files using `real_processes`, and for `_bound()`. I didn't run the gate or any tests.
