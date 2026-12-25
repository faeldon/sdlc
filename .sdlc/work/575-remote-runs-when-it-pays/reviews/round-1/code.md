VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/factory.py:7194: A local run that times out (`code` None, but not "didn't run") records its `seconds`, which is the timeout, as a local figure. The 90th percentile then drifts toward `GATE_TIMEOUT`. That can only push a step toward the remote, which is today's behaviour, so it's harmless. Skipping `seconds` when `code is None` would keep the figure clean {robustness S low}
- I read every requirement (R1–R12) against the diff and found code for each.
  - The rule is pure: `remote_pays()` reads the history rows only. It makes no host or `gh` call, and `REMOTE_PAIRS` has no new key.
  - The `Weighed:` line is written after `Reused:` and before `Remote:`, so existing lines keep their places.
  - `leaks` skips weighing. `land_rest` and `--build` have no `REMOTE_PAIRS` entry, so they are never weighed.
  - `remote_overhead()` writes an overhead only for a run that decided. A clean 75, a timeout, a missing or unparsable line, a negative value, or a value above the run's seconds all leave it out.
  - The trim key in `_append_history` now includes `scope`, so round and full rows don't trim each other away.
  - `factory.py check` follows the same rule, and its local row says `scope: full`.
- A test exists for each requirement that names one, in `tests/test_factory_gate.py`, `tests/test_machine.py` and `tests/test_remote_gate.py`. R11 is covered by a `checks.md` section.
- Done well: the history row is extended through the existing `done` dict. Fit admission is untouched, and a test pins that the same rows give the same `measured_cores()` with and without the new fields.
- I ran no tests or commands. I relied on `build/round-1.gate.md`, which records a PASS.
