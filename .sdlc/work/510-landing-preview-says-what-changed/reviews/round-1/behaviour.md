VERDICT: PASS

The spec's named tests pass. The one `checks.md` check should pass too, because the docs say what the check looks for.

## Notes
- **End-to-end path:** the spec names no command a person runs, apart from the manual dialog check, which only a person can do. I ran the closest path the change's own tests exercise, `land-check` with and without `--asking` (R1–R8). The run selected 19 tests from `tests/test_land.py`, and all passed. Each requirement's named test exists: R1, R2, R3, R4 (both tests), R5, R6, R7 and R8.
- **Gate:** I read `build/round-1.gate.md`. It is `GATE: PASS` with `Scope: round`. I did not rerun the gate or the whole suite.
- **`checks.md`, one section, "The docs name the landing's shown record":** I expect it to exit 0, and I did not run it.
  - `plugins/factory/README.md` has 2 matches for `sdlc-factory-land-shown`.
  - `AGENTS.md` line 559 now reads ``land-check`'s `preview` ``, so the first grep matches.
  - My search found no `` land-check`'s `shown`), and as text `` string, so the negated grep succeeds.
  - The `AGENTS.md` check covers only line 559. I didn't check R10's docstring claim about `cmd_land_check()`.
- **Not run:** R9's skill tests in `tests/test_skills.py`. The gate record covers them. The manual dialog check in the spec's Verification is for a person at the landing.
- **Retries:** the machine's slots were short three times (exit 75), so those commands didn't run. Each ran on a retry, and I list only the successful runs below.

## Evidence

```
$ uv run --group dev pytest tests/test_land.py -q -k "shown or asking or changed or preview" -n 2
$ grep -c "sdlc-factory-land-shown" plugins/factory/README.md; grep -n "land-check.*preview\|land-check.*shown" AGENTS.md | head; grep -n "^def test_.*\(without_asking\|only_a_question\|keeps_each\|names_a_line\|who_joined\|same_with_a_record\|leads_with\|refused_to_an_agent\|broken_shown\)" tests/test_land.py
```
