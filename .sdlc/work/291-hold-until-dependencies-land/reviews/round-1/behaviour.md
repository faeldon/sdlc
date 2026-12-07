VERDICT: PASS

The named tests for R1–R14 pass, and `hold` behaves as the spec says on the one live command I ran. I made no CHANGE or DECISION findings.

## Notes
- **`checks.md`:** the change has none, so there were no acceptance checks to read.
- **Gate:** the round-1 gate record (`build/round-1.gate.md`) is `GATE: PASS` with exit 0 from `./check.sh`. I did not run the gate again.
- **Targeted tests:** I ran only the six test files the spec's Verification names, and they cover R1–R14. All 1362 passed, with 29 skipped.
- **Live `hold` call:** I ran `hold` on this change itself, which is Tier 2 at `stage: build`. It refused, naming the allowed tier and stage combinations, exited 1 and wrote nothing.
- **Not run:**
  - A full `start` → `hold` → `status` → `close` run in a scratch repo. The tests cover it with fixtures.
  - The person's checks in the spec (the dialog, the board) need a live Claude session.
  - The skill cases (`run-cases`), which are a paid call.
- **Builder's added refusal:** the builder reports that `hold` also refuses a change a builder has already started. That sits inside R7's stage restriction, so it isn't a deviation.

## Evidence
$ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_board.py tests/test_sdlc.py tests/test_skills.py
$ uv run --quiet --script plugins/factory/scripts/factory.py hold 291 --on 999
