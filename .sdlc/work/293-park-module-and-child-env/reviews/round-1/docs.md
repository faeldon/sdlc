VERDICT: PASS

- PREEXISTING: [context] AGENTS.md:317: it says `gate` and `check` (through `_run_check()`) are the only places the factory runs a host's command, apart from `open-seed`'s setup. `shots` also runs the host's `[ui] serve` and `[ui] shoot` (`_serve()`, `shots()`). This was true before this diff. The diff's new `plugins/factory/README.md` paragraph lists both correctly.

## Notes

- NIT: docs/REFERENCE.md:228: "Every host command the factory runs (…)" reads as covering all of them, but the worktree setup, UI server and screenshot command are not given an `SDLC_CPUS` share. Naming the check and the build instead of "every host command" would remove the doubt. {docs S low}

**Done well**
- `AGENTS.md` and the factory README point to `parking.py`'s docstring rather than restating the park's rules.
- The trimmed park bullet in the README keeps what a host sets and prints. What it dropped (retry, deadline, what ends a park, a busy landing gate) is all in the new docstring.
- The new `child_env()` paragraph matches the code: both loop markers are removed, and `SDLC_CPUS` is set only for the check, the build and `claude`.
- `docs/REFERENCE.md`'s `[park]` section and `SDLC_CPUS` behaviour still hold after the move.

**Already recorded:** `notes.md` leaves an unticked line for core's docstrings and comments that still call `factory.py` the home of the park's code. They are outside the docs I was given, so I raised nothing for them.

**No change needed in `docs/CONTRIBUTING.md`:** its layout table does not list the factory's other modules either, apart from `landing.py`, and the factory README now says where `parking.py` is.

**What I read**
- **Change files:** `intent.md`, `spec.md`, `plan.md` and `notes.md`.
- **Diff:** `git status`, the diff of `AGENTS.md`, the factory README, `landing.py` and `run_state.py`, the added lines of `factory.py`, and all of `parking.py`.
- **Docs:** `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, by grep and the relevant sections rather than end to end, plus parts of `plugins/factory/README.md`.
- **Not run:** the gate and the tests.
