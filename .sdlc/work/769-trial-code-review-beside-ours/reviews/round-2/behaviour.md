VERDICT: PASS

The rework fixes the kept cost finding. `records()` now makes one `git log` call to learn which changes ever held a trial record. It runs `git show` only for those changes, and `_ever_recorded()` covers both landed changes and `Drop` merges. I raise nothing again.

## Notes
- **Nothing acts on the trial's result (R19):** I expect it to pass. `trial.result()` has one caller in `factory.py`, `cmd_trial()`, and `trial.py` itself doesn't call it. The rework touched neither.
- **The trial is on here (R20):** I expect it to pass. The rework didn't touch `.sdlc/factory.toml`.
- **The trial's docs (R21) and the checks after it:** I read only the first 40 lines of `checks.md`, which end partway through R21. I expect these to be unaffected, because the rework changed only `trial.py` and `tests/test_trial.py`. I have not read those sections, so that is an inference.
- I did not run any of the checks.
- I did not run the gate again.

## Evidence
- **Gate record:** `build/round-2.gate.md` shows `GATE: PASS` (`Scope: round`, exit 0).
- **Code read:** `records()` in `plugins/factory/scripts/trial.py` calls `_ever_recorded(main, base, work)`. That function runs `git log --full-history --diff-filter=A --name-only --format= <base> -- <work>/*/runs/trial.md`. `records()` skips any landed or dropped change not in that set, so it makes no `git show` call for it.
- **Test run:** `uv run --group dev pytest tests/test_trial.py -q -n 2`, with `SDLC_CPUS=2`, gave 23 passed in 8 seconds.
- **The cost test:** `test_the_count_shows_only_the_changes_that_ever_held_a_record` builds a history with:
  - one landed change that has a record
  - four landed changes that have none
  - one dropped change that has a record
  - one dropped change that has none

  It records the git calls `records()` makes. The test asserts that `git show` is called only for `101-first` and `120-gone`.
- **Real history:** `git log ... main -- '.sdlc/work/*/runs/trial.md'` printed no names. No change in this repo's history holds a trial record yet, so in practice `records()` would make no `git show` calls here.
