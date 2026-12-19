VERDICT: PASS

I ran the spec's named test files against the change, and every one passed. I did not run a real-machine memory-pressure test.

## Notes
- **End-to-end path:** the spec's Verification names a person's check on a real machine. It holds memory from outside the factory, then runs a build to a review step, with no paid run. I didn't run it: it needs real kernel memory pressure, and the spec leaves it to the person. The closest runnable path is the stand-in tests, which cover the following:
  - the agent park (R6–R10)
  - the outside-unrun mend exemption (R11–R13)
  - `status` and the board's culprit line (R14–R15)
  - names kept out of committed files (R16)
  - autopilot treating a park as not a failure (R17)

  All of those tests pass.
- **Gate record:** `build/round-2.gate.md` is `GATE: PASS` for `./check.sh --round`. I relied on it for the rest of the suite and did not run the gate again.
- **checks.md, "The agent park is in the docs":** I expect it to pass. A `grep` showed each of the five files holds `PARKED: agent` or `outside the factory`. Each of the three literal phrases appears once in `factory.py`.
- **checks.md, "The board's .flag rule is retired":** I expect it to pass. `scripts/board.html` has no `.flag` or `class: "flag"`. It has `class: "reg-problem"` and `class: "deploy-failed"`, and line 234 is `.reg-problem, .deploy-failed {`.
- **Not run:** the Windows `-m portable` job, which the gate covers where applicable.

## Evidence
```
$ uv run --group dev pytest -q tests/test_factory_park.py tests/test_unrun.py tests/test_modules.py tests/test_autopilot.py -n ${SDLC_CPUS:-2} --dist worksteal
$ uv run --group dev pytest -q tests/test_machine.py tests/test_board.py tests/test_metrics.py -n ${SDLC_CPUS:-2} --dist worksteal
$ grep -nE '\.flag\b|class: "flag"|reg-problem|deploy-failed' scripts/board.html
```
