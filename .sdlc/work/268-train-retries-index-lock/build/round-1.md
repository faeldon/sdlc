A landing train that hits git's `index.lock` now waits and tries the step again a few times before stopping. If it still can't get past the lock, it stops naming the lock and tells you to rerun the landing; it no longer ejects the change. The four new tests pass, and nothing is committed.

This is Tier 1 and touched two code files plus the README, so I wrote no `plan.md`.

**What I built**
- **Telling the lock apart:** in `landing.py`, `GIT_LOCK_RE` matches `index.lock` or git's "Another git process seems to be running". A red gate's or a failed check's own output is never read for it, because a host's tests can print anything.
- **The retry, in the loop:** `_run_loop()` now runs each step's commands through a new `_run_retried()`. A command that failed on the lock is run again on its own, the same command each time, after `LOCK_WAIT` = 2 seconds, up to `LOCK_TRIES` = 4 tries in all. It never forces anything, removes the lock file, or changes what the step does.
- **When the tries run out:** the loop stops with a reason that names the lock and the number of tries, and the way on is "rerun /sdlc-factory:land once the other git process is done". It doesn't suggest ejecting the change or `train --stop`.
- **The fix in `land` itself:** `land` runs as its own process and previously marked the train's change as failed, which made the next reading eject it. `_land_refused()` now skips that when git's lock caused the refusal, and records a plain line saying another git process held the lock and to rerun the landing. This also covers `resolve`, which records its refusals the same way.
- **Any other refusal** is recorded and stops the loop at once, as before.
- `plugins/factory/README.md` says the same in one sentence where it lists the loop's stops.

**Tests added**
- `test_train_run_retries_a_step_that_met_gits_lock`: a step that meets the lock once and then succeeds is run twice and the train finishes.
- `test_train_run_stops_naming_the_lock_once_its_tries_are_spent`: a step locked every time is tried `LOCK_TRIES` times, then stops naming `index.lock`, telling you to rerun the landing rather than eject or put the train back.
- `test_train_run_never_retries_a_refusal`: any other refusal stops after one try, with its own reason.
- `test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected` uses a real `index.lock` in a scratch repo. The landing refuses naming the lock, leaves the lock file in place, records the plain line, and doesn't tell the train to eject. Once the lock is gone, the rerun commits.

All four failed first for the reasons I expected: the train was told to eject the change, and `LOCK_WAIT` didn't exist yet. Run by name, they now pass (4 passed). `tests/test_modules.py`, `test_nothing_local.py` and `test_windows.py` pass (189). Ruff check and format are clean on the three changed Python files.

Nothing was added to `notes.md`.

- DECISION: [default] Make the tries and the wait constants, 4 tries with a 2-second wait before each retry, rather than a `[land]` key. Going ahead with that unless told otherwise.
  - OPTION: constants (`LOCK_TRIES = 4`, `LOCK_WAIT = 2.0`) — simple, like `GATE_FIXES`; a host can't tune them
  - OPTION: a `[land]` config key — a host can tune them; one more key to document, record in setup and check for drift
  - WHY: another process's lock lasts seconds, so about 6 seconds of waiting covers it, and no host has needed to tune it

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_train.py::test_train_run_retries_a_step_that_met_gits_lock tests/test_train.py::test_train_run_stops_naming_the_lock_once_its_tries_are_spent tests/test_train.py::test_train_run_never_retries_a_refusal tests/test_land.py::test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected
$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_nothing_local.py tests/test_windows.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py
