I've read the intent, the diff, the builder's report and the gate record. The gate is green, with exit 0 at `./check.sh --round --remote`. The evidence record's commands all exit 0, which matches the report. Here is my review.

VERDICT: PASS

No requirement is left without a test. The builder broke each fix on purpose and saw the matching test fail, which the evidence record supports.

- R1 and R2 (an edit stays in the signal, and a reviewed round clears a path only on reviewed content): `test_a_reviewed_patch_round_clears_only_what_it_changed_on_reviewed_content` covers a reviewed round on another file, a round that opened on the edit, an unreadable opening tree, and a round that opened on reviewed content.
- R3 (the same rule on a change a train put back): `test_a_put_back_change_keeps_an_edit_a_reviewed_round_opened_on` covers it. The last case of `test_a_put_back_changes_unreviewed_patch_is_a_signal` is changed on purpose, as the intent says.
- R4 and R5 (a split file's edit is let through, and any other edit is still refused): `test_a_split_files_conflict_carries_the_edit_to_where_its_lines_went` runs twice, once with each side doing the split. It checks that `carried == ["new.txt"]`, that `README.md` (changed but nothing moved to it) is refused, and that `braces.txt` (only brackets) is refused. The `train-resolve-split` prompt case and its recorded copy cover the prompt.
- R6 (the third failed gate stops the round): `test_a_patch_round_stops_at_its_third_red_gate_whatever_its_fixes_say` covers a person's round and a train's, with nine words in `.fixes`.
- I ran no tests myself. This is Tier 1 and has no `checks.md`, so there are no acceptance checks to judge.

## Notes

- Test run: the gate record shows a green round check (`./check.sh --round --remote`, 491s). I read its result and did not rerun anything.
- Not tested, and I didn't raise it as a change: `_review_reach()` skips a round whose ask record is missing or whose snapshot isn't vouched, and no test covers either case. The unreadable-opening-tree test exercises the same "clears nothing" `continue`.
- NIT: plugins/factory/scripts/landing.py: no test covers a round whose snapshot isn't vouched, or whose ask record is missing, in `_review_reach()`. {tests S low}
- NIT: plugins/factory/scripts/factory.py: `SPLIT_LINES_MIN = 3` is a magic threshold. It is pinned by tests but has no boundary test at exactly 2 lines versus 3. {tests S low}
