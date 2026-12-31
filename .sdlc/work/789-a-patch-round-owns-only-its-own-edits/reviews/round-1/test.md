VERDICT: PASS

The gate record `build/round-1.gate.md` is green (`Scope: round`, exit 0). I didn't re-run the suite, and I ran no named test myself. I read the code and tests and checked them against the spec.

## Requirement-to-test map

- **R1, R2:** `tests/test_patch_round.py::test_every_done_patch_round_records_its_tree` and `::test_a_stopped_round_records_its_tree_when_git_can_write_it`.
  - The R1 test forces `worktree_tree` to return `None` and asserts the `done` is refused and neither the done nor the snapshot record exists. It then asserts the exact `DONE-TREE:` line.
  - The R2 test covers both the stop with a tree and the stop without one, and checks each is vouched.
- **R3:** `test_an_edit_after_a_round_to_a_file_it_never_changed_is_none_of_its`.
- **R4:** `test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree`.
- **R5:** `test_a_path_a_later_round_changed_lands_with_that_round`.
- **R6:** `test_a_later_round_takes_in_a_stopped_rounds_edits`.
- **R7:** `test_a_stopped_rounds_edit_not_taken_in_is_refused`.
- **R8:** `test_a_round_recorded_before_its_tree_reads_as_before` and `test_a_round_tree_git_cant_read_is_never_clean`. The second is parametrised over a done round and a stopped round, and asserts the batch isn't clear, `land` refuses and HEAD is unmoved.
- **R9:** `test_no_batch_clears_itself_over_an_edit_its_rounds_dont_own`. It runs once per signal (`unmade`, `after`, `taken`) and asserts the added signals are all kind `unreviewed` and that an `auto` landing leaves HEAD unmoved.
  - `test_a_batch_with_its_rounds_own_edits_alone_is_clear` is the control, so the signal itself is what's measured.
- **R10:** `test_a_converted_line_ending_is_no_edit_after_a_round`.
- **R11:** `tests/test_train_patch.py` has new tests (+53 lines). The builder reports `-k takes_in_the_stopped` giving 2 passed.
- **R12:** the new `checks.md` section.

The builder's report says it broke each requirement's code on purpose and watched the matching test go red. That shows the tests can fail.

## Checks

I ran no check. The one section, *A round's ownership in the README*, is a set of README greps and leaves the tree unchanged.
- It would fail on a README revert, since the phrases it greps are new.
- The `-z` greps use `[[:space:]]+`, so a rewrap of the prose doesn't break them.
- The `-F` greps are on short, fixed table cells and the records-list entry, so they are brittle only if someone deliberately rewords those.

## Notes

- NIT: `.sdlc/work/789-a-patch-round-owns-only-its-own-edits/notes.md`: `land-check` reads ownership twice when it has a path to name; the builder left this as an open `- [ ]` line {refactor S low}
- The builder's `- DECISION: [default: spec]` (take in a stopped round's edits only when the stop comes after every round already amended into the commit) is not blocking. I judged it a reasonable narrowing and found no test gap in it.
- The tests that need a real git repo carry `needs_uv`. I didn't check whether they could be skipped, but the gate's passing count includes them.
