VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/landing.py:3797: `unmade_edits()` takes a round's paths from `_patch_item()`. That function drops any path the index no longer tracks and the disk no longer holds (`paths = [p for p in paths if p in tracked or … (root / p).exists()]`). So when a patch round deletes a file with `git rm`, or moves one with `git mv`, the deleted path (or the move's old path) is left out of `made`. `_status_entries(olds=True)` still lists it as `D ` (or as the `R` entry's old path), so the landing names the round's own deletion as "made by none of its patch rounds", and `land`, the train's first step and `land --patched` all refuse it with "remove each", which a deletion can't act on. Before this change, `_amend_patch` amended it in, because an amend commits whatever is staged, so this is a regression for that case. Fix: build `made` from the round's whole diff (`factory.patch_round._patch_diff(root, ask["base"])[1]`), not from `_patch_item()`'s filtered `paths`. Add a test in which a round runs `git rm` on a tracked file outside the folder and the change still lands on the yes.

## Notes

- NIT: plugins/factory/scripts/landing.py:1266: `cat-file --filters` runs each path's smudge filter. Under Git LFS that can reach the network, or fail when the object is missing. A failure reads as `deleted`, so the path then shows as unreviewed. That is the safe direction, but the docstring could say a smudge failure reads as a change. {robustness S low}
- NIT: plugins/factory/README.md:283: the rewrapped line ("with close's two ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes") runs past the file's ~100-column wrap. {style S low}
- NIT: plugins/factory/scripts/train.py:1460: `unmade_edits(tree, folder) != []` is worked out on every reading of a committed change whose `pre` is unset. That means one `git status` plus each unamended round's diff each time. The reading's git-call bound test is in the gate and passed, so this is fine as it is, but a memo would keep the reading cheap if trains grow. {cost S low}
- Done well:
  - `unmade_refusal()` sits in `_land_readiness()` ahead of preflight, signals and any write, so the refusal really comes before anything is committed, stacked or gated.
  - The `[] / None` split means an unreadable status or set of round records refuses rather than passing.
  - Keeping `fixes_unknown` in the train's state between the proposal and the finish follows the shape `released` already uses.
  - The PR test checks that the note disappears in the `waiting` run and comes back at `merged`.
  - Removing `resolve` is clean, and the test that `purpose_of` still reads an old `resolve` row covers the "past runs still read" outcome.
- Spec coverage I checked:
  - **Signal, refusal, and "removing it lands on the same yes":** covered by `test_a_put_back_change_names_an_edit_no_patch_round_made`, run both staged and unstaged.
  - **Train's first step:** covered by `test_a_train_s_first_step_refuses_an_edit_no_round_made`.
  - **`land --patched`:** covered by `test_a_train_s_amend_refuses_an_edit_no_round_made`.
  - **Opening a patch round:** covered by `test_a_patch_round_opening_names_an_edit_no_round_made`.
  - **`fixes_unknown`, all three ways of landing:**
    - The direct `land --close` emits close's JSON as is.
    - Proposal and finish are covered in `test_land_pr.py`.
    - The loop's report is covered in `test_train_gate.py`.
  - **Line endings:** covered by `test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings`.
  - **The builder's `resolve` task removed:** covered by `test_the_builder_s_resolve_task_is_gone`.
  - **Constraints:** the stopped round (634) is handled by the `rounds and …` guard in `_amend_patch`, and `stage: test` returns `[]`.
- How I reviewed it:
  - Read `intent.md`, `decisions.md`, `notes.md`, `build/round-1.md` and `round-1.gate.md` (PASS, `Scope: round`).
  - Read the whole diff with `git diff`, and the surrounding code: `_land_readiness`, `_patch_item`, `_patch_diff`, `_status_entries`, the end of `cmd_land_close`, `_run_steps`, and `closing.py`'s `fixes_unknown`.
  - I ran no tests. The CHANGE above comes from reading how `_patch_item`'s `ls-files` and existence filter treat a staged deletion against `_status_entries(olds=True)`.
