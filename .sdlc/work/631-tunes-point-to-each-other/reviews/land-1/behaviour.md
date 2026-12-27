VERDICT: PASS

I ran `factory.py tune` live on the worktree and it does what the Outcome says. I'm finishing the report now.

## Notes
- There is no `checks.md` for this change, so there are no acceptance checks to read.
- The gate record `build/land-1.gate.md` is `GATE: PASS` (`./check.sh --remote`, exit 0). I didn't run the gate again.
- I did not run the retro skill end to end, because it is prose. I read its diff against the Outcome instead.
- The intent's open question is whether the pointer should fire whenever a core key has a measured figure, or only when a figure argues against the value. The build takes the first rule, as the seed says. A script can decide that, so I raise no DECISION.
- A core key whose only non-null figure is marked `few` comes out `measured: false`. That fits the Outcome's "not `unmeasured`, not `few`".

## Evidence
- **Live run.** `factory.py tune` printed a new `core` array beside `keys`, and `core_why` was null.
  - `core` has the four keys: `commands.check` (9 figures), `commands.round_check` (3), `commands.land_rest` (4) and `review.sensitive` (2).
  - All four are `measured: true` on this repo. The figure counts match the intent's "9, 3, 4 and 2 rows".
  - The factory's own `keys` still print as before.
- **Code.** `tuning._core()` runs `factory._sdlc(["tune"], main, pinned=True)` once. It returns `None` plus a `why` in these cases:
  - the output isn't JSON;
  - the exit code isn't 0;
  - `keys` is missing;
  - a key's figures are missing.
  - It never imports `sdlc.py` and never reads `.sdlc/config.toml`.
  - The docstrings in `tuning.py` and `factory.py` are updated to match.
- **Tests.** I ran `tests/test_factory_tune.py -k core` and all 7 tests passed. The failure paths were covered by those tests, not by a live run.
- **Factory tune skill.**
  - Step 0 documents `core`.
  - The no-edit stop in Step 1 now includes Step 4's core line, so the pointer shows on the no-edit path too.
  - Step 4 ends with `<keys> have figures in sdlc.py tune: run /sdlc:setup tune…`, naming only the `measured` keys. It omits the line when none are measured or `core` is null.
  - The skill still calls only `factory.py`.
- **Retro skill.**
  - Step 2 adds the `.sdlc/factory.toml` keys, only where `prose.factory_skills` is present. Its disposition is `/sdlc-factory:tune`, and it says to run neither tune.
  - Step 3's Tune disposition names whichever tune owns the key.
  - Step 7's end line names `/sdlc:setup tune`, `/sdlc-factory:tune` or both, and is left out when there are no findings.
