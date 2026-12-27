VERDICT: PASS

## Notes

Every requirement has a test that fails without it. I ran no tests myself. The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, exit 0, 623s).

| Requirement | Test | Why it can fail |
|---|---|---|
| R1 | `test_land_batch_runs_the_checks_begin_names_after_it` | It asserts exactly one `accept`, in the change's worktree, ordered after `train --begin`. It also makes `_accept_state` call `pytest.fail`, so reading the old rule fails the test. |
| R1 | `test_autopilot_runs_no_paid_or_unlisted_command` | The comparison is flipped, so it now fails if `accept` comes before `--begin`. |
| R2 | `test_land_batch_lands_a_far_behind_change_whose_checks_pass_after_begin` | It asserts no `--stop` and no `--eject`, nothing held, and both changes landed. |
| R3, R4 | `test_a_change_whose_checks_fail_after_begin_leaves_the_train_alone` | It asserts the exact holds, the exact call order, the two eject argvs and no `--stop`. Every recorded call goes through `_named`. |
| R5, R6 | `test_eject_takes_checks_still_due_as_the_fault` | It runs on a real scratch repo and is parametrised over failed, timed out, no attempt and passed. It checks `HEAD` is unchanged, the reason and the `refusal` cause. It also checks `read_land_stop` (`after` is `begin`, the problem ends with the way on) and the one `refusal` row. The `passed` case is still refused. |
| R7 | `test_an_ejected_brought_up_change_offers_its_bring_up_undo` | It compares `moved_undo` with the train state's recorded `moved.undo`. |
| R8 | `test_a_train_whose_every_change_left_on_its_checks_ends_done` | It checks the reading says `done` and `read_train` is `None`. |
| R9 | `test_land_batch_stops_the_train_when_an_eject_is_refused` | It checks `--stop` is called once, `--run` never is, and the holds read as the spec words them. |
| R10 | `test_autopilot_holds_a_check_out_of_time_and_never_reruns_it`, `test_land_batch_skips_a_current_pass` | Both are rewritten for the new order. The first checks the timed-out change gets no `accept` and appears in neither `land-check` nor `--begin`. The second checks the passed change gets no `accept`. |
| R11 | `test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up` | Each refusal must start with its change's name and end with `BRING_UP_WAY`. |
| R12 | the `checks.md` section | See below. |

- **Check in `checks.md` (R12):** `## Autopilot's checks are said to run after --begin` squeezes whitespace before it greps, so a rewrap won't break it. It reads files only and leaves the tree unchanged. I expect it to pass: `docs/REFERENCE.md` now says "autopilot's, after its train begins", and the README says "is checks still due before the commit", which the squeeze joins across the line break. The old phrasings are gone from both `docs/REFERENCE.md` and `factory.py`.
- **Test command:** none run by me. The gate record has no per-test count I could quote.
- **Well covered:** the `Steps` harness now returns an `accept` list from `--begin`, so the end-to-end autopilot tests follow the new order.
