VERDICT: PASS

The spec names no command a person would run, so I ran the nearest path: the change's own new tests. All 6 matching tests passed. They cover the four behaviours the spec asks for:
- A direction removed mid-session stops the build.
- A direction left in place, or told before the session started, stops nothing.
- A round that edits the register stops before review.
- `open-seed` refuses a nit claimed since `start`.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The gate record `build/round-1.gate.md` is green (Attempt 1, exit 0). I did not rerun the gate.
- My first read-only `ls` call failed with exit 75. The machine's slots stayed short for 301s and the command didn't run. I re-ran it and it worked.
- I ran the tests with `env -u SDLC_FACTORY_AGENT_SESSION`. D1 in `decisions.md` records that the `tell` tests fail inside an agent session, and the gate isn't affected.

## Evidence
```
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 1 tests/test_factory_edits.py tests/test_factory_seed.py -k "mid_session or in_place_or_told or edits_the_register or nit_beyond"
```
