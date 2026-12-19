VERDICT: PASS

The tests are solid. I found no requirement without a test, and no test that can't fail. I read the gate record and the tests. I did not run any test or check myself.

## Notes
- Gate: `build/round-1.gate.md` shows `GATE: PASS`, `./check.sh --round`, exit 0, `Scope: round`, tree unchanged. I did not count tests from it, and its tail is only the plugin-validate listing.
- R1–R5: `tests/test_machine.py` has tests for each requirement.
  - R1 parsing: macOS, Linux and unparseable input.
  - R2: descendants counted as own, pid 0 never named, ties go to the lowest pid, a ppid cycle ends.
  - R3: live and dead roots, a failed pid write on a busy lock, and the token shape of both `_take_hold()`s.
  - R4: no `ps` without pressure, the split kept under pressure, a failing `ps` changes nothing else, and the Windows and `NO_MEMORY_READING` switches.
  - R5: a table test.
- R6–R9: `tests/test_factory_park.py` covers the park, the `PARKED: agent` record, a re-park keeping its deadline, the parametrized "starts as today" cases, `verdicts` holding the step until the retry, a stale park for another round, and removal of an agent park but never a gate park.
- R10: `tests/test_modules.py` pins `OUTSIDE_BUSY` and both `PARKED_RE` copies. The card and status wording is tested in `tests/test_board.py` and `tests/test_sdlc.py`.
- R11–R13: `tests/test_unrun.py` covers each.
  - R11: the give-up line.
  - R12: the mark across the stream-shaped call mixes.
  - R13: the first outside-unrun reply gets a fresh review, the second becomes a mend, a failed fresh review takes its line back, and a non-outside unrun reply is still a mend.
  - `tests/test_metrics.py` asserts the `outside` line counts as no mend or reask.
- R14–R15: `tests/test_sdlc.py` covers the status line, no line without the culprit, and control characters stripped. `tests/test_board.py` covers `machineLine()`.
- R16: `test_process_names_stay_out_of_the_commit` runs a real agent park and an outside-unrun record, then `measure`, and checks that the stand-in name is in no file under the change folder or in any trailer.
- R17: `tests/test_autopilot.py` has a test that a parked agent is no failure.
- Checks in `checks.md`, not run:
  - *The agent park is in the docs*: it joins the whitespace before grepping, as it should. I expect it to pass, and it would fail on a revert of the prose. Its three `grep -qF` phrases are long, but each sits in a comment that is one line in the source. They break only if the comment is rewrapped.
  - *The board's .flag rule is retired*: short tokens only. I expect it to pass, and it fails on a revert.
- NIT: `.sdlc/work/468-park-under-outside-memory-pressure/checks.md`: the second check's three long-phrase `grep -qF` lines break on a rewrap of the `factory.py` comments. Grep a short token such as `outside the factory` per comment name instead {tests S low}
