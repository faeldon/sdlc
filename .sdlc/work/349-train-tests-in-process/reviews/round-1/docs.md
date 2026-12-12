VERDICT: PASS

## Notes

- NIT: docs/CONTRIBUTING.md:107: "A new module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts fails" says slightly more than the test does. `_module_empties()` in `tests/test_land.py` only sees names bound to an empty literal (or `set()`, `dict()`, `list()`, `threading.local()`, `None`) in `scripts/*.py` and `plugins/factory/scripts/*.py`. It doesn't read `scripts/trackers/`, and it wouldn't see a `defaultdict` or a cache decorator. Saying "a new empty module-level binding in those two folders goes in `RESET`, or in `EXEMPT` with its reason" would be exact. {docs S low}
- NIT: docs/CONTRIBUTING.md:108: `RESET` can only reach `sdlc.py` and the modules bound to it as attributes, because `_bound()` in `tests/in_process.py` does `getattr(sdlc, name)`. A `factory.py` cache listed as `("factory", …)` would be skipped silently, and the reset test would still pass. No such cache exists among the names the test finds today, so the sentence isn't false yet. The fix would be in the helper rather than the doc. {tests S low}

**Done well**
- The new paragraph in `docs/CONTRIBUTING.md`, *The gate*, covers what a contributor needs: what runs in-process, what stays a real process, when to add the marker and the `REAL_PROCESS_TESTS` entry, and how to run that set alone. It matches `tests/in_process.py` on the guard, the stand-ins and the restored process state.
- The `tests/train_driver.py` docstring and the `real_processes` marker text in `pyproject.toml` agree with that paragraph.
- I found nothing in `AGENTS.md`, `README.md` or `docs/REFERENCE.md` that the diff makes false. No script or host-facing behaviour changes, and `AGENTS.md` needs no pointer beyond what `CONTRIBUTING.md` now says.

**What I read and ran**
- The change folder: `intent.md` (preview only), `spec.md`, `plan.md`, `decisions.md` and `build/round-1.md`.
- The work: `git status`, `git diff` and the untracked `tests/in_process.py`.
- Docs: `docs/CONTRIBUTING.md`, *The gate* (lines 74–125), and `AGENTS.md` as given in my context. I searched `README.md` and `docs/REFERENCE.md` for test-related statements rather than reading them in full.
- Commands: a `grep` for test references in the four docs, and a `grep` for `lru_cache` and `functools.cache` in the scripts, which found none. I did not run the gate or any tests.
