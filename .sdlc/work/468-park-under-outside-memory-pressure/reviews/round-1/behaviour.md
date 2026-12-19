VERDICT: PASS

The agent park path does what the spec says, and I expect both acceptance checks to pass. I found no CHANGE, DECISION or PREEXISTING failure.

## Notes

- **End-to-end path:** the spec's verification step needs a real machine under kernel memory pressure. I couldn't run that without disturbing the host, so I ran the closest path, which is the change's own tests with stand-in readings. They cover:
  - the process list and the split between the factory's own memory and the largest outside process (R1–R2)
  - the `outside_pressure` rule (R5)
  - `agent` parking on `OUTSIDE_BUSY` and the `verdicts` reading of that park (R6–R9)
  - the `command-run` give-up line and the UNRUN `outside` mark (R11–R13)
  - the board strip, the autopilot reading of `parked`, and the metrics and modules pins (R15–R17)
  - `status`'s Machine line, through the 10 selected `tests/test_sdlc.py` tests
- **Test results:**
  - 1638 passed and 68 skipped across `tests/test_machine.py`, `tests/test_factory_park.py`, `tests/test_unrun.py`, `tests/test_board.py`, `tests/test_modules.py`, `tests/test_autopilot.py` and `tests/test_metrics.py`.
  - 10 passed in `tests/test_sdlc.py` with `-k "machine or outside or reading"`. That selection is my own, so it doesn't cover the whole file.
- **Gate:** I did not rerun it. Its record, `build/round-1.gate.md`, is green (`Scope: round`).
- **`checks.md`, section "The agent park is in the docs":** I expect it to pass.
  - I read the files with grep and didn't run the check's own block.
  - `PARKED: agent` or `outside the factory` is present in each file. `AGENTS.md` has `PARKED: agent` and `outside the factory` once the whitespace is collapsed.
  - The three phrases the check looks for are in `factory.py`, at lines 6462, 7902 and 10384.
- **`checks.md`, section "The board's .flag rule is retired":** I expect it to pass.
  - `scripts/board.html` has no `.flag` rule and no `class: "flag"`.
  - It has `class: "reg-problem"` at line 1234 and `class: "deploy-failed"` at line 1176.
  - It has the shared `.reg-problem, .deploy-failed {` rule at line 230.
  - The remaining `flag` hits at lines 763, 764 and 1000 are the icon table, which the check doesn't match.
- **Not run:** one grep command was refused with exit 75 for the machine's slots, and I reran it unchanged. The text-only cases above were read through the code and the tests, not a live pressure scenario.

## Evidence

```
$ uv run --group dev pytest -q tests/test_machine.py tests/test_factory_park.py tests/test_unrun.py tests/test_board.py tests/test_modules.py tests/test_autopilot.py tests/test_metrics.py -n "${SDLC_CPUS:-2}" --dist worksteal
$ grep -c "outside the factory" AGENTS.md plugins/factory/README.md plugins/factory/scripts/parking.py plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py; grep -n "under pressure with whose memory it is\|start into pressure from outside the factory, and parks\|names memory held outside" plugins/factory/scripts/factory.py; grep -nE 'flag|reg-problem|deploy-failed' scripts/board.html | head
$ tr -s '[:space:]' ' ' < AGENTS.md | grep -oE 'PARKED: agent|outside the factory' | head -3; grep -nE '\.flag\b|class: "flag"' scripts/board.html | head -3
$ uv run --group dev pytest -q tests/test_sdlc.py -k "machine or outside or reading" -n "${SDLC_CPUS:-2}"
```
