VERDICT: PASS

The end-to-end path does what the spec says. I found nothing to change.

## Notes

- **R11 and R12, end to end.** I built a red record naming one `FAILED` id, with a matching `1 failed` summary. I ran `./check.sh --failed` with `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT=1` pointing at it.
  - It printed `running pytest alone, on the 1 test id attempt 1 of the red gate names`.
  - It ran pytest alone, found no such test, and exited 0, which is the pass the spec gives when none of the ids exist at that prefix.
  - The run took about 105 s, because the xdist workers collected the whole suite before filtering.
- **R11 fallback.** With `SDLC_RED_GATE=/nonexistent` and no attempt, the reader printed `running the whole check: no SDLC_RED_ATTEMPT names an attempt` and exited 1. That exit sends `check.sh` to the full steps.
- **R13.** `./check.sh --bogus` printed the usage line `usage: ./check.sh [--round | --rest | --failed]` and exited 2.
- **Targeted tests.** 31 passed, selected with `-k "bisect or failed or covers"` in `tests/test_failed_gate.py` and `tests/test_train.py`. I did not run the whole suite. The gate record `build/round-1.gate.md` is PASS (`Scope: round`).
- **`checks.md`, `bisect_check is set`.** I expect it to pass. `.sdlc/config.toml` line 18 is exactly `bisect_check = "./check.sh --failed"`. The comment three lines above it says "Its pass only settles the bisect". After the check's `tr` collapses whitespace and `#`, that reads as the phrase it greps for.
- **`checks.md`, `docs name bisect_check`.** I expect it to pass.
  - Every listed file matches `bisect_check` or `--failed`.
  - `docs/REFERENCE.md` holds `SDLC_RED_GATE`, `SDLC_RED_ATTEMPT` and `Scope: bisect`.
  - The land skill's text contains the required phrase.
  - The old `more gates, until` wording is gone (0 matches).
- I did not run either `checks.md` command. I only read them and grepped the same facts.

## Evidence

$ SDLC_RED_GATE=<scratch>/rec.md SDLC_RED_ATTEMPT=1 SDLC_CPUS=2 ./check.sh --failed   → exit 0, pytest alone, nothing ran
$ SDLC_CPUS=2 ./check.sh --bogus   → usage line, exit 2
$ SDLC_RED_GATE=/nonexistent uv run --quiet --group dev python tests/failed_gate.py   → whole-check fallback line, exit 1
$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_failed_gate.py tests/test_train.py -k "bisect or failed or covers"   → 31 passed
$ grep -n 'bisect_check' .sdlc/config.toml; grep -c … docs/REFERENCE.md plugins/factory/skills/land/SKILL.md (and the other docs)   → matched as listed above
