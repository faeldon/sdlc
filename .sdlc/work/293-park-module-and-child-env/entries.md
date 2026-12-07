# 293-park-module-and-child-env — entries

## [2026-12-07-23] [idea] Point core's park-copy docstrings and comment at parking.py

Left undone by 293-park-module-and-child-env, carried forward when it landed: Core's prose still names `factory.py` as the home of the park's code: `factory_records.py`'s `read_park()` and `capped_park()` docstrings ("a copy of `factory.py`'s"), and the comment above `sdlc.py`'s `_park_deadline_at()`. The pins compare against `parking.py`'s code now. The spec forbids editing `factory_records.py`'s copies, so the wording is left for a change of its own.
See .sdlc/work/293-park-module-and-child-env/notes.md in its commit.
Raised 2026-12-07.

## [2026-12-07-24] [idea] Cover run_state.py and autopilot.py in the Windows script tests

Left undone by 293-park-module-and-child-env, carried forward when it landed: `tests/test_windows.py`'s `SCRIPTS` lists `parking.py`, `evidence.py`, `factory.py` and `landing.py`, but not `run_state.py` or `autopilot.py`, so the Windows rules don't cover those two. Adding them is outside R13.
See .sdlc/work/293-park-module-and-child-env/notes.md in its commit.
Raised 2026-12-07.

## [2026-12-07-25] [idea] Correct AGENTS.md's list of where the factory runs host commands

Left undone by 293-park-module-and-child-env, carried forward when it landed: pre-existing: [context] AGENTS.md:317: it says `gate` and `check` (through `_run_check()`) are the only places the factory runs a host's command, apart from `open-seed`'s setup. `shots` also runs the host's `[ui] serve` and `[ui] shoot` (`_serve()`, `shots()`). This was true before this diff. The diff's new `plugins/factory/README.md` paragraph lists both correctly.
See .sdlc/work/293-park-module-and-child-env/notes.md in its commit.
Raised 2026-12-07.
