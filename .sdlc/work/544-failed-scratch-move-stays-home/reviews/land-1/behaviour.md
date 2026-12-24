VERDICT: PASS

The change does what the intent's Outcome and the person's direction R1 ask. I replayed the committed behaviour records of both original failures through `evidence_problems()`, using the base commit's code and then the change's:

| Record | Base `4af7c04` | With the change |
|---|---|---|
| 540 `reviews/round-1/behaviour.md` (the `cd` home after a failed scratch move) | refused, 1 problem | accepted |
| 542 `reviews/land-1/behaviour.md` (the command going on after its heredoc) | refused, 1 problem | accepted |

I also ran every committed builder report and behaviour reply that has an evidence record, 1080 in all, through both versions. No reply is refused by the change that passed at the base. The only two differences are the rows above.

## Notes

- **Checks:** the change folder has no `checks.md` or `spec.md`, so there was no acceptance check to read. This is Tier 1, so the end-to-end path is the intent's Outcome and Approach, plus R1.
- **Gate:** `build/land-1.gate.md` records a PASS for `./check.sh` on the rebased build. I didn't run the gate or the whole suite again.
- **Named tests:** the seven tests for the two fixes, the existing failed-move-away test and the renamed marks test passed.
- **How the replay works:** it rebuilds each change's worktree in a temporary repo from history and reads the replies as they stood just before each `Close` commit. It stubs `vouched()`, because the temporary repo has no records ledger. The script and the base copy are in a scratch directory, and nothing in the worktree was changed by them.

## Evidence

```
$ uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py <tmp>/tmp.do3iowLGTa/base "$PWD" 540 542
$ uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py "$PWD" "$PWD" 540 542
$ uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py <tmp>/tmp.do3iowLGTa/base "$PWD" > <tmp>/tmp.do3iowLGTa/base.txt
$ uv run --group dev python <tmp>/tmp.do3iowLGTa/replay.py "$PWD" "$PWD" > <tmp>/tmp.do3iowLGTa/head.txt
$ cd <tmp>/tmp.do3iowLGTa; wc -l base.txt head.txt; echo ONLY-BASE; comm -23 <(sort base.txt) <(sort head.txt); echo ONLY-HEAD; comm -13 <(sort base.txt) <(sort head.txt)
$ uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call tests/test_evidence_record.py::test_output_pasted_under_a_heredoc_citation_breaks_nothing tests/test_evidence_record.py::test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_modules.py::test_the_evidence_marks_are_the_factorys
```
