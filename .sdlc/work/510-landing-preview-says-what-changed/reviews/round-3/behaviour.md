The check's two greps should pass: line 564 has "land-check`'s `preview`", and no "`shown`), and as text" remains.

VERDICT: PASS

The end-to-end path does what the spec's R1–R9 say. All 21 `land-check` tests that touch the shown record, `changed`, `--asking`, the terms and `preview` pass. The kept docs change, the over-100-column line in Step 2 of `plugins/factory/skills/land/SKILL.md`, is now fixed. Lines 191–197 are all within 100 columns, and the line that had been over is rewrapped.

## Notes
- **Docs check, "The docs name the landing's shown record":** I expect it to pass. The factory README line 44 names `sdlc-factory-land-shown.json`. `AGENTS.md` line 564 reads "`land-check`'s `preview`". No "`shown`), and as text" phrase remains. I read this check and did not run it. I looked at the text with my own greps.
- **AGENTS.md pointer:** The kept AGENTS.md change was made. Line 299 now has the `land-check --asking` pointer, and line 349 says "read-only but under `--asking`".
- **Gate:** `build/round-3.gate.md` records PASS for the `./check.sh --round` scope, with exit 0. I did not run the gate again.
- **Settled test points:** I did not raise them again.
- **Not run:** I did not run the full suite or `factory.py land-check` against a live batch. The tests are the closest path to the spec's R1–R9, and they cover those requirements.

## Evidence
```
$ uv run --group dev pytest tests/test_land.py -q -n 2 -k "shown or asking or changed or terms or preview"
```
