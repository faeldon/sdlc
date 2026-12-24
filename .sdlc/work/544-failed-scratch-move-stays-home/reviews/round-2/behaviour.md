VERDICT: PASS

The rework does what R1 asks. I ran the 542 shape through `evidence_problems()` with a script of my own:

| Case | Result |
|---|---|
| Citation ran whole | accepted |
| Same, run exited 1 (builder rules) | refused: last run exited 1 |
| Nothing ran it | refused as never ran |
| Line after `EOF` differs from what ran | refused as never ran |
| Only the heredoc part ran, with output pasted under it | accepted |
| Blank line before the run line | accepted |
| Citation inside an indented fence | accepted |

The six named tests for round 1's scratch-directory move and round 2's heredoc change also pass.

## Notes

- **Checks:** the change folder has no `checks.md`, so there was no acceptance check to read. This is Tier 1, so the end-to-end path is the intent's Outcome plus R1.
- **Gate:** `build/round-2.gate.md` records a PASS for `./check.sh --round` (round scope). I didn't run the gate or the whole suite again.
- **542's real reply:** I found no 542 worktree, so I didn't replay its actual `reviews/land-1/behaviour.md`. My script uses a shortened version of its shape. The builder reports replaying the real one with no evidence problems.
- **Known limit:** the builder's report states one, and the code agrees. If only the heredoc part ran and the line cited after it never did, the citation still passes on the heredoc part. Such a line can't be told from pasted output.
- **Machine slots:** my first run of the replay script exited 75 and did not run. The retry ran. The script is in a scratch directory and changes nothing in the worktree.

## Evidence

```
$ uv run --group dev python <tmp>/tmp.SExNHd0SzJ/e2e.py "$PWD/tests"
$ uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call tests/test_evidence_record.py::test_output_pasted_under_a_heredoc_citation_breaks_nothing tests/test_evidence_record.py::test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_modules.py::test_the_evidence_marks_are_the_factorys
```
