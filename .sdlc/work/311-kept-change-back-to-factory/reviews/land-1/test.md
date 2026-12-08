VERDICT: PASS

## Notes

**Conflict resolution.** Against `ae1d52d`, the diffs of `tests/test_land.py` and `tests/test_train.py` only add lines. Main's 313 and 310 sections are intact, and 311's tests follow them under their own heading.

**Interaction with main's 310 git memo.** `_say_fixed()` and `_relanded_by_person()` amend through `subprocess.run` directly, which the memo can't see. I grepped for where the memo is opened: config loading and the `cmd_train()` reading. By my reading, neither amend runs inside either span, since both belong to `land-fix` and `land --close`. I found no problem there.

**Coverage.** Each requirement still has its planned test:

| Requirement | Test |
|---|---|
| R1 | `test_kept_at_landing_reads_the_newest_answered_round` |
| R2 | `test_a_fix_after_a_kept_round_counts_as_tried` |
| R3 | `test_land_check_signals_or_excludes_a_kept_change`, `test_every_signal_has_a_kind` |
| R4 | `test_land_shown_offers_the_kept_lines` |
| R5 | `test_a_kept_landing_round_points_back_to_the_factory` |
| R6 | `test_only_a_kept_change_goes_back_to_the_factory` |
| R7 | `test_a_kept_change_lands_through_a_fix_at_its_next_landing` |
| R8 | `test_a_landing_fix_is_said_in_the_commit` |
| R9, R10 | `test_land_sends_a_kept_change_back_to_its_builder` |

D2's guards and the staged-stray case have their own two tests in `tests/test_train.py`.

**Checks.** The change has no `checks.md`.

**Gate.** `build/land-1.gate.md` records `GATE: PASS` for `./check.sh`: exit 0, tree unchanged. The lines it keeps show no pytest count.

**Run.** I ran `uv run --group dev pytest -q -p no:cacheprovider` in the foreground on the 12 named tests (those in the table, plus the two D2 tests): 12 passed.

**Nits** (carried from earlier rounds):

- NIT: tests/test_land.py:5176: every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer {tests S low}
- NIT: tests/test_land.py:5206: no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass {tests S low}
- NIT: plugins/factory/scripts/landing.py:2253: if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure {robustness S low}
