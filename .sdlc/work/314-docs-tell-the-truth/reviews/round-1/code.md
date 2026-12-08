I'm doing a last check for other places that still make the old claims, and writing up the review now.

VERDICT: PASS

- PREEXISTING: [correctness] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also run host commands. It should say it is the one function for the check and the build.

## Notes

I found no Critical or Required issue. I checked each of the seven fixes against the code or the sources below:

1. **Host-command lists:** `_run_check()` uses `child_env(jobs)`. `_run_setup()` and the two `shots` calls use `child_env()` with no share. The `landing.py` docstring, the factory README, `REFERENCE.md` and `AGENTS.md` now agree.
2. **`config.toml` comment:** it points to `function-heat.py`'s `FILES` instead of giving a count. I took the intent's and plan's word for the list's contents.
3. **`verdicts` list:** `evidence_problems()` reads `runs/unrecorded` through `unrecorded()`, which checks that the records ledger vouches for it where the reply has no line of its own.
4. **Ship's factory brief:** `evidence_record()`'s two filename forms both match `build/*.evidence.md`.
5. **Template and builder quote:** the diff makes the same edit in both.

`guide/process.md:292` still says only that `/sdlc:ship` reruns a check. That is the guide for work done by hand, so I don't count it as false.

- NIT: docs/REFERENCE.md:233: the reflow leaves a very short line ("below 1. With") in the middle of the paragraph {style S low}

**Done well:** the `SDLC_CPUS` paragraph says what the unshared commands actually see, which is whatever the factory's own environment has, rather than only that they aren't given it. The change also stays text-only.

**What I ran:** `git diff`, `git status`, `git grep` and file reads. I ran no tests or acceptance checks. I read the gate's result from `build/round-1.gate.md`: PASS, exit 0. The lines of it I read don't include a test count.
