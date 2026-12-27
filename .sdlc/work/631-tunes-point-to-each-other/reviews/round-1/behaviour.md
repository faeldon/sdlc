VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` is green (attempt 1, exit 0). I didn't rerun it.
- I did not run the retro skill end to end. It is prose, so I read its diff against the Outcome instead.
- Decision for the person: the intent's open question asks whether the factory's pointer should fire whenever a core key has a measured figure, or only when a figure argues against the value. The build takes the first rule, as the seed says. That rule is a fact the script can decide, so I raise no DECISION.
- One edge case: a core key whose only non-null figure has `few` set comes out `measured: false`. That fits the Outcome's "not `unmeasured`, not `few`".

## Evidence
- **Live run.** I ran `factory.py tune` in the worktree. The output has a new `core` array beside `keys`, and `core_why` is null.
  - `core` has exactly four entries: `commands.check`, `commands.round_check`, `commands.land_rest` and `review.sensitive`.
  - Each entry carries `figures` copied from `sdlc.py tune` and a `measured` flag. All four are true on this repo, because they have real medians. For example, the round gate takes a median of 480.8 seconds over 14 attempts.
  - The factory's own `keys`, `overall` and `warnings` print as before.
- **Code.** In `tuning.py`, `_core()` calls `factory._sdlc(["tune"], main, pinned=True)` once. It returns `None` plus a `why` when the run isn't JSON, exits non-zero, or lacks `keys` or a key's figures. It never imports `sdlc.py` and never touches `config.toml`.
  - `measured` means at least one figure has a non-null value, isn't `few`, and has no `unmeasured` marker.
  - I did not run the failure paths. The 7 passing `-k core` tests in `tests/test_factory_tune.py` cover them.
- **Factory tune skill.**
  - Step 0 documents `core`.
  - The no-edit stop in Step 1 now includes Step 4's core line.
  - Step 4 ends with `<keys> have figures in sdlc.py tune: run /sdlc:setup tune…`, naming only `measured` keys, and omits it when none are measured or `core` is null.
  - The skill still calls only `factory.py`.
- **Retro skill.**
  - Step 2's tune bullet gains the factory keys, tied to the counts it already holds (slot waits, base moves, ejections, share at full depth).
  - It applies only where `prose.factory_skills` is present, with disposition `/sdlc-factory:tune`, and says to run neither tune.
  - Step 3's Tune disposition names whichever tune owns the key.
  - Step 7's end line names `/sdlc:setup tune`, `/sdlc-factory:tune` or both, and is left out when there are no findings.
  - The retro reads no tune output.
- **Files touched.** `tuning.py`, `factory.py`, both skills, `tests/test_factory_tune.py`, `tests/test_skills.py` and the factory README. `docs/FEATURES.md` and `docs/REFERENCE.md` also changed. All match the Affected list except those two docs, which I take to be the feature map and reference pointers.
