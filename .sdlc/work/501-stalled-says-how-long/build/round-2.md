I fixed the one kept change: the status skill now describes the Stalled line in the new wording. `test_skills.py` and `test_stalled.py` pass (601 tests).

- **KEPT (code, `skills/status/SKILL.md:60`):** it now says `stalled at <step> for <n> minutes: /sdlc-factory:build NNN`, which matches what `status` prints.

My round-1 search for old wording only looked in `docs/`, `README.md`, `plugins/` and `scripts/`, which is how it missed `skills/`. This time I searched the whole repo except `.sdlc/work/` and `CHANGELOG.md`, and it found two lines that should stay:
- `docs/REFERENCE.md:1044` is the mend line (`mending the <role> since HH:MM`), which this change doesn't touch.
- `tests/test_board.py:6155` is my own check that the old drawer sentence is gone.

The narrower search I cite below finds nothing.

No code changed this round, so no test was added or rewritten and nothing needed a broken run. `plan.md` is unchanged, since the fix is a line in a skill's text, and nothing went into `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ ! git grep -n -e "stalled at <step> since" -e "Stalled at arbitrate since" -e "deployed cleared it\." -- . ':!.sdlc/work' ':!CHANGELOG.md'
$ uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_skills.py tests/test_stalled.py
```
