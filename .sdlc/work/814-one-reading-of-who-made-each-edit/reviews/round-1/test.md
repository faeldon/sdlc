VERDICT: PASS

I read the diff, the gate record and the new tests. I ran no tests myself, because the gate is the suite's result for this round.

## Notes
- The gate record `build/round-1.gate.md` says `GATE: PASS`. The attempt ran `./check.sh --round --remote` with `Scope: round`, exit 0. I did not check the test count.
- **R1, R2:** `round_edits.py` is in `FACTORY_BOUND` and `FACTORY_NAMES`. `test_round_edits_defines_no_constant`, `test_the_round_edits_docstring_holds_the_rules` and the `round_edits` parametrization of the commit-nothing test are all present.
- **R3, R4:** The existing 780 and 789 tests were kept. `test_a_rounds_file_is_read_the_same_at_either_landing` is parametrized over round kinds.
- **R5:** `test_a_set_aside_rounds_file_put_back_otherwise_is_refused` is new. The "no `STOP-TREE:`, refused as untracked" case sits in `test_land.py`'s `test_a_stopped_round_with_no_snapshot_wrote_nothing` and at `test_land_base.py:2615`. I only grepped for `STOP-TREE` there and did not read those cases through.
- **R6:** `test_a_file_there_before_a_round_opened_is_none_of_its` is parametrized `untouched`/`changed`.
- **R7:** `test_an_untracked_file_after_a_treeless_round_is_refused` covers it.
- **R8:** `test_a_first_landing_reads_the_rounds_once` counts the `round_owners` calls.
- **R9:** `test_a_stopped_rounds_tree_alone_hands_its_file_on` checks three things. The `unreviewed` signal names `made.txt` and the batch is not clear. `--by auto` is refused. The person's landing amends `made.txt` in with round 2.
- **R11:** `test_a_pair_compares_a_done_round_by_what_it_made` is in `test_train_patch.py`.
- **R13:** `test_one_module_says_which_round_made_each_edit` and `test_the_round_edits_guard_finds_a_new_reader` are present. The second builds a scratch module and expects four unlisted readers.
- **R14 (`checks.md`):** Both sections are one `sh` block each.
  - The reviewed-and-named check greps fixed strings in `.sdlc/config.toml` and `CONTRIBUTING.md`. It fails if either line is reverted.
  - The retired-readers check greps for the retired definitions. It fails if any comes back.
  - I did not run them, as the process forbids it.
