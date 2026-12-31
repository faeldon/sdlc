VERDICT: PASS

## Notes
- The change folder has no `checks.md`, so there are no acceptance checks to read.
- The gate record `build/round-2.gate.md` is PASS (`./check.sh --round --remote`). I didn't rerun it.
- I read the round-2 diff of `fresh()`, `_wrote()` and `_touched()`. They match the Approach and the R1 direction. An issue that GitHub's list shows as read leaves `wrote`, so it isn't re-read. A write made after that read, which has a newer microsecond stamp, stays in `wrote`.
- One point I only read, and didn't run: `give_back()` now refreshes the copy after its write. The Approach lists `give_back()` among the places that record a write. The final refresh on that path follows `adopt()`'s existing pattern, and the new tests cover it.

## Evidence
I ran `uv run --group dev pytest tests/test_register_github.py -q`. All 190 tests passed in 117s. They include the new lag tests that use the fake `gh`'s `FAKE_GH_LAG`. They cover a filed idea and a filed nit showing at once, an edit, a retirement, an adopted seed, a second `fresh()` inside the window, a failed direct read, and no extra call when nothing was written lately. I also read the diff of `scripts/register_github.py` against the base commit. It is the end-to-end path here, since the change is a script-level fix to the register.
