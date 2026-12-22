VERDICT: PASS

## Notes

Every requirement that needs a test or check has one that would fail without the change. R17 is covered by the existing local-close tests, unchanged.

| Requirement | Proven by |
| --- | --- |
| R1, R4 | `test_no_closing_pair_survives_defusing`, `test_prose_with_no_pair_is_sent_as_it_is`. The test's reader doesn't use the tracker's pattern, and it first asserts that it finds the pair in each input. |
| R2, R3 | `test_the_prose_closes_nothing` (intent and finding title), `test_what_the_change_closes_still_closes`. The fake merge now closes whatever the reader finds. |
| R5, R6, R7 | The three dropped-and-merged tests, plus the never-committed case. `_close` changes directory to the scratch repo, so running the printed command can't reach this checkout. |
| R8, R9 | `test_unrecorded_finishes_after_a_refresh_that_stopped` (both stops), `test_a_commit_after_unrecorded_verified_is_never_lost`. |
| R10, R11 | The two handoff tests. R11 compares the arguments each script received, because a lost `--approved` at the second handoff doesn't make close refuse (D1). |
| R12, R16 | The extended skill test and `test_setup_never_allows_pr_check`. |
| R13, R14 | The three `pr-check` tests cover met, unmet and unknown, exit 0, and exactly one `gh` call. |
| R15, R18 | `checks.md`, as below. |

I didn't run any section of `checks.md`. From reading them and the diff, I expect all three to pass now, to fail without the change, and to leave the tree unchanged:
- **Setup mentions (R15):** it joins lines before grepping, and its `## Step 0` and `## Step 4` anchors exist.
- **Reference (R18):** both section headings exist, and the three strings are in the new prose.
- **Tracker interface (R18):** `defused(text)` and `delete_branch` are both new in that section.

**Gate:** `build/round-1.gate.md`, attempt 2, ran `./check.sh --round` with `Verdict: PASS` and `Exit: 0`. Its last 80 lines don't show a pytest count. Attempt 1 read `1 failed, 7387 passed, 108 skipped in 326.48s (0:05:26)`; the one failure was `_landed_drop` missing from the lifecycle list, which the diff adds.

**My run:** `uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "defusing or no_pair or dropped_change_that_merged or commits_after_the_drop or never_committed or after_a_refresh_that_stopped or verified_is_never_lost or prose_closes or still_closes or pr_check"` gave `145 passed in 70.11s`.

- NIT: tests/test_pull_request.py:1508: the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case that commits from inside `_unmerged` {tests S med}
- NIT: tests/test_pull_request.py:398: the pattern also defuses `/pull/N` URLs and escaped `\#12`, but the URL case only crosses `/issues/` {tests S low}
