VERDICT: PASS

## Notes

Each requirement has a test that would fail without it:

| Req | Test | What I confirmed |
|---|---|---|
| R1 | `test_the_landings_git_writes_empty_the_memo` | Fails with `_git_forget` stubbed out. It covers commit, `reset --keep`, `rebase --onto` and `rebase --continue`. |
| R2 | `test_landing_starts_git_only_through_its_runner` | Reading it, a direct `["git", …]` call outside `_git_run` fails it. |
| R3 | `test_each_landing_step_opens_one_memo_for_its_call` | Covers all four steps, and a build round's `gate` opening no memo. |
| R4 | `test_a_hosts_check_empties_the_memo` | Fails with `_git_forget` stubbed out. |
| R4 | `test_a_landing_gate_keeps_nothing_across_its_slot_wait` | The builder reports it failed with the slot's forget removed. I did not rerun that. |
| R5 | `test_the_step_memos_change_no_step` | It compares output with the memo off and on, as the spec defines it. It does not catch a missing forget (the builder says so); R1 and R4 do. |
| R6 | `test_a_driven_trains_steps_read_git_within_their_bound` | With only the three new step wrappers removed, the count is 225, above the bound of 175, so the test fails without the change. |

- NIT: .sdlc/work/326-landing-step-memo/notes.md:12: the note says the 395 "before" figure is "a little above" what the steps started before this change, but with only the step memos removed (`load_config()`'s kept) the count is 225, not near 395; state 225 as the pre-change count here and in the `STEP_GIT_BOUND` comment in tests/test_train.py, beside the 395 the spec asks for {docs S med}
- NIT: tests/test_train.py: R3 says no memo is left after "a refusal's early return", but the test never makes a step refuse; call one of the four steps on an unknown change and assert `factory._GIT_MEMO is None` {tests S low}

**Checks:** the change has no `checks.md`.

**Gate:** `build/round-1.gate.md` records PASS, exit 0, `./round-check.sh`, `Scope: round`, tree unchanged. The saved last 80 lines show no test count. The landing's gate runs the whole suite.

**Tests I ran, all in the foreground:**
- The seven new tests in `tests/test_train.py`, selected by name with `-k`: 7 passed, 257 deselected.
- `tests/test_land.py::test_a_failed_landing_commit_carries_git_s_error`: 1 passed. It covers `_land_commit()`'s move from `CalledProcessError` to a return-code check.
- Two runs with stand-ins patched in memory, both failing as they should: the R6 test with the step memos removed (225 calls), and the R1 and R4 host-check tests with the forget disabled (2 failed).
