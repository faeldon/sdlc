VERDICT: PASS

I found nothing that fails against the intent. `checks.md` doesn't exist for this Tier 1 change.

## Notes
- **`checks.md`:** there is none, so I read no acceptance checks and none would fail.
- **Where the writer lives:** the Approach says `sdlc.py accept`'s record writer adds each check's seconds. The change put it in `factory.py`'s `_accept_attempt()`, which is the code that writes `land-accept.md`. `sdlc.py accept` only prints the JSON that `_accept_attempt()` formats. This is a mismatch with the Approach's wording, not a defect.
- **Old attempts:** an attempt written before this change has no seconds. They are counted as untimed, 310 of them in this repo's history, and not as 0.
- **Gate record:** `build/round-1.gate.md` is a PASS. I did not rerun the gate or the whole suite.
- **Not exercised:** I did not create a fresh `land-accept.md` attempt with `, <s>s` on its check lines. The round trip rests on `test_retro.py` and `test_land.py`, which passed.

## Evidence
I ran the end-to-end path a person would use, `sdlc.py retro --report`, against this repo's history. It printed the new figures.
- **Patch round gates:** median 418.2s over 25 this window, with a 51% slower trend against the last window.
- **Slow build gates:** "none recorded", so it shows null and not 0.
- **Round and landing gates:** they still print, with their own `n`.
- **Acceptance checks:** the line reads "none recorded (310 untimed, from before their seconds were kept); the landing's checks step median 30s, 85th percentile 296s, over 38". That matches the Outcome.

I read the diff. In `run_records.py`, `gate_kind()` now names `patch` and `build`, and `pipeline_counts()` carries `check_times` and `check_steps`. `accept_check_times()` parses lines with or without the seconds field. In `factory.py`, `_accept_attempt()` appends the seconds only when `check.seconds` is a number.

I ran the targeted tests with `pytest -n 2` on `test_retro.py`, `test_land.py` and `test_board.py`, filtered by `-k "patch or accept or build or gate or check_times or 619"`. Result: 217 passed, 35 skipped.
