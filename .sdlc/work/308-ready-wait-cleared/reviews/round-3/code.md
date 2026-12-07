VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/landing.py:849: D3 breaks the rerun of an `auto` landing whose commit failed. After `sdlc.py ship` has stamped `stage: shipped`, `accept_build()` returns `HEAD`, so the `PASS` recorded on the uncommitted build no longer matches. `land_parts()` then marks the checks unpassed, and `_land_readiness(…, "auto")` refuses with "the gate is the person's: acceptance checks to run: n". The train's reading ejects the change on that refusal, and a direct `land --by auto` rerun refuses too, even when the cause was only git's index lock. Before D3 a change with checks could never land as `auto`, so this path is new. Fix: for a change shipped but not committed (`_commit_failed()`), don't raise the `checks` signal, or have `_accept_state()` compare against the uncommitted build's digest, since the checks were already required before ship stamped it. Add a test: passed checks, `cmd_land(…, "auto")` with a failing commit hook, then a rerun that commits with `Sdlc-Landed: by=auto`.

- DECISION: [default] D3 also lowers autopilot's change risk: a landed change whose checks passed no longer adds the `checks` weight from `[autopilot.risk_weights]`. Autopilot runs or skips `accept` before `land-check` and holds a failure, so that weight now effectively never applies to what it lands. Assuming this is intended.
  - OPTION: keep as built — one rule for both gates; autopilot's risk limit admits more changes with agent-written checks, and the `checks` weight is nearly unused
  - OPTION: still count passed checks in autopilot's change risk — the run's risk budget stays as it was; the risk sum then needs something other than the landing's signals
  - WHY: D3 says to drop the signal when the checks passed, and it names no exception for autopilot

## Notes

- NIT: plugins/factory/skills/build/SKILL.md:719: the new `precheck` paragraph has a line well past the wrap width of its neighbours {style S low}
- NIT: [contract] plugins/factory/scripts/landing.py:553: `passed` comes from `_accept_state()`, which doesn't check `vouched()`. With D3, a hand-written `build/land-accept.md` now makes `land-check` report `clear` and "passed on the build as it stands". `land` still refuses it through `forged_records()`, so nothing lands. Mark `passed` only for a vouched record {robustness S med}

**For the docs reviewer.** `plugins/factory/README.md`, in the list of risk signals under the landing (about line 177), still names plain "acceptance checks". After D3 only checks not yet passed are a signal.

**Done well.** The D3 edit is small: the signal reads the same `passed` flag the question and the shown text use, so the three can't disagree. Its test runs a real `precheck` and `land-check` for both a passing and a failing check.

**Gate.** `build/round-3.gate.md` records `./check.sh` as PASS, exit 0. I didn't rerun it, and the part I read shows no test count.

**Tests I ran**, in the foreground, 3 passed:
- `tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal` (both cases)
- `tests/test_autopilot.py::test_every_signal_has_a_kind`

I traced the failed-commit rerun through the code and did not reproduce it with a test. The existing failed-commit test I read uses `--by person` and has no acceptance checks.
