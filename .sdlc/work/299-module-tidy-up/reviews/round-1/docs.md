VERDICT: PASS

- PREEXISTING: [context] plugins/factory/README.md:876: says `gate`, `gate --land --build` and `check` are the only places the factory runs a host's command, except `open-seed`'s setup. `shots` also runs `[ui] serve` and `[ui] shoot`, as lines 886 and 916-917 of the same file say. This change fixes that sentence in `AGENTS.md` only.
- PREEXISTING: [context] docs/REFERENCE.md:228: "Every host command the factory runs (…)" lists only the check, `factory.py check` and the build, and says they run with `SDLC_CPUS`. The factory also runs `worktree_setup`, `[ui] serve` and `[ui] shoot`, which `plugins/factory/README.md:918-919` says are not given it.

## Notes

**Done well**
- The new `AGENTS.md` sentence matches the code. `shots()` starts `[ui] serve` and runs `[ui] shoot`, and `[ui]` is read from the base branch (`_ui()`).
- The `read_park()` and `capped_park()` docstrings and the `sdlc.py` park comment now name `parking.py`. Both `read_park()` docstrings also say that control characters are dropped from the resource and holder.
- `function-heat.py`'s docstring no longer counts "four scripts", and the new `TOP` value has a comment giving its reason.

**Judged, no line needed**
- None of the four named docs states the heat indicator's file list or top count. `docs/RETRO-SCORECARD.md`'s description of function heat still holds.
- The rule that every script must be listed in `test_windows.py`'s `SCRIPTS` is enforced by a test whose failure names the missing file, so it needs no new text in `AGENTS.md`.
- D1 (`TOP = 12`) is an open default in `decisions.md`. No doc depends on which way it goes, so I raise no new decision.

**Read**
- The change's `intent.md`, `plan.md`, `decisions.md`, `notes.md` and `build/round-1.md`. It is Tier 1, so there is no `spec.md`.
- `git status` and `git diff`.
- `AGENTS.md` from the session context.
- `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` by grep and targeted excerpts for the changed names and behaviours, not end to end.
- Parts of `plugins/factory/README.md`, `docs/RETRO-SCORECARD.md`, `factory.py` and `landing.py`.
