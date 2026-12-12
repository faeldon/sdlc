VERDICT: CHANGES

- CHANGE: tests/test_surface.py: R5's "that why is never in `never`" has no test that would fail without it. Adding `IDLE_CALLER_WHY` to `_retire()`'s `never` tuple would leave every test green, because `never` only filters on the current window's state. Where R5 expects `mark-spec` to be named, the newest window is `SKILLS`, so it isn't idle there. Where the newest window is idle, the test only asserts the command is not named. Extend `test_an_idle_window_is_passed_over_in_the_retire_walk` with a third repo, `_windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS))`, and assert `"sdlc.py:mark-spec" in names and windows == 4`.

## Notes

- NIT: tests/test_surface.py:497: no test covers the spec's edge of a command run by both `batch.md` and a `SKILL.md`, which should still be measured through the `inside` site {tests S low}
- NIT: tests/test_surface.py:549: R6's test has only one idle reader; one idle reader plus one outside-only reader would pin that the idle why wins over `UNSEEN_READ_WHY` {tests S low}

**Coverage by requirement** (from reading the tests against the diff; I ran no mutations):

| Requirement | Proof | Fails without the change? |
|---|---|---|
| R1 | `test_a_batch_only_call_runs_outside` | Yes |
| R2 | `test_a_command_whose_recorded_callers_never_ran_is_unmeasured` | Yes |
| R3 | `test_a_command_its_recorded_caller_ran_without_is_unused` | Pins behaviour that must not change, as the plan says |
| R4 | `test_a_window_without_skill_lines_measures_no_idle_command` | Yes |
| R5 | `test_an_idle_window_is_passed_over_in_the_retire_walk` | Yes for the pass-over; the `never` clause is the gap above |
| R6 | `test_a_key_read_only_by_idle_commands_is_passed_over` | Yes |
| R7 | `test_a_skill_is_measured_by_its_own_runs` | Pins behaviour that must not change |
| R8 | `test_every_skill_says_where_it_runs`, extended | Can fail on a key naming a missing side file |
| R9 | `test_the_reference_quotes_every_surface_why` | Yes, for the quoted whys |
| R10 | gate record | Passed |

**The tests themselves:** they use real scratch repos with real `Close` trailers and mock only `factory_enabled`. Each has its own `tmp_path`, and the names read as behaviours. The change has no `checks.md`.

**Gate:** `build/round-1.gate.md` shows `Verdict: PASS`, `Exit: 0`, `Command: ./round-check.sh`, `Scope: round`. The 80 lines it keeps are plugin validation output, so it shows no test count.

**My run:** `uv run --group dev pytest tests/test_surface.py -q -k 'batch_only or never_ran or caller_ran_without or without_skill_lines or own_runs or idle or says_where or quotes_every or call_counts_once or retire'` gave `13 passed, 23 deselected`.
