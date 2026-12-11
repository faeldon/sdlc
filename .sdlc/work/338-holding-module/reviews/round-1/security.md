VERDICT: PASS

## Notes

**Trust boundaries.** None are added. This change moves code: the hold and wait functions leave `factory.py` for a new `plugins/factory/scripts/holding.py`. The untrusted inputs these functions read are unchanged: `depends_on:` frontmatter, the text of `intent.md` and `spec.md`, other changes' diffs read through `_git_z` argument lists (never `shell=True`), and `runs/held.md`. The new module imports only `keyword`, `re`, `time` and `pathlib`. It starts no subprocess of its own and calls the git helpers through `factory.<name>`.

STRIDE, briefly:
- **Spoofing and tampering:** the check that the records ledger vouches for `runs/held.md` before it is trusted is still in `release_state()`, word for word.
- **Elevation:** the refusal "a hold is the person's answer: never under autopilot" is still in `cmd_hold()`. The `run_digest` comparison that ties a release to the run the person approved is also unchanged.
- **Repudiation, information disclosure and denial of service:** nothing changes. `HOLD_POLL` and `HOLD_WAIT` stay in `factory.py`, and the loop still reads them as `factory.HOLD_WAIT`.

**Loader.** `_load_holding()` loads `holding.py` by a path resolved from `__file__`, in the same way `parking.py` and `run_state.py` are loaded. It reads no environment variable and no path from the working directory, so a host repo can't plant a replacement module.

**What I checked and ran:**
- I extracted all 29 top-level functions of `holding.py` with `ast` and compared each with its version in `HEAD:plugins/factory/scripts/factory.py`, with the `factory.`/`holding.` prefixes stripped. 25 are identical. The other 4 (`held_question`, `overlap_of`, `release_state`, `cmd_hold`) differ only in line wrapping and where string literals split; the strings they build are the same. No guard, refusal or vouching check was dropped or weakened.
- `landing.py`'s `released_by()` only switches to `factory.holding.<name>`, with the same logic.
- `.sdlc/function-heat.py`: `TOP` goes from 12 to 11, as decided in D1. This is a reporting setting and has no security effect.
- `tests/test_windows.py` now includes `holding.py` in `SCRIPTS`, so its rules (no platform-only module imported at the top of a script, `encoding` set on text-mode subprocess calls, `newline` on text writes) cover the new file.
- I didn't run the gate myself. The round's record (`build/round-1.gate.md`) shows `GATE: PASS` for `./round-check.sh`, scope round.

**Done well:** the move keeps behaviour unchanged. Every constant and regex that core's copies pin stays in `factory.py`, so `factory_records.py`'s copies still pin the same text. The new module's docstring states its contract, including that nothing may read `factory` while the module loads.

No findings.
