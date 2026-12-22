VERDICT: CHANGES

- CHANGE: tests/test_checkout.py:264: no test needs the new link match in `_read_proposal()`. In both linked rows the pull request is still open, so replacing `ours` with `answer["state"] == "open"` would leave them green. The link only matters once the pull request is merged or closed with a head other than the recorded `pushed`, and that is the D3 case this round changed (the builder's report: "No test in the suite covers this"). Add a test: check out on the second machine with the link, `drop` there while the pull request is open, refresh it from the first machine with `pr._yes(root, …)` after the base moves, `pr._merge` it, then close on the second. Assert exit 1, the "landed and isn't a drop" refusal, and that no drop is recorded. It fails without the link match, because the head differs and the merged answer is discarded.

## Notes

- **Kept changes:** both are made. The docs bullet under *Its limits* needs no test.
- **New tests:** `test_a_pull_request_a_teammate_pushed_to_is_still_the_change_s` covers both the linked and unlinked rows. It would fail without the fix, since no `pr.number` would be reported.
- **Skipped test:** `test_a_teammate_s_commit_is_folded_from_here_too` is skipped here because 533 isn't in this tree, so the fold question and the missing `--force-with-lease` are unproven in this worktree. The builder reports all 77 checkout tests passing in a scratch copy of `main`; I did not rerun that. It should run once the change sits on 533.
- **`checks.md`:** I expect both sections to pass, and I ran neither.
  - *The docs name checkout* fails if the sentences are removed.
  - *No existing test was edited* holds, since `tests/test_checkout.py` is new in this change.
- **Gate:** `build/patch-1.gate.md` records `Verdict: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`. Its kept tail shows no test count.
- **My run:** `uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_checkout.py -k "teammate" -rs` gave 2 passed, 2 skipped (`needs 533, which folds them`).
- NIT: tests/test_checkout.py:277: the `skipif` on `_sort_fixups` is dead once this sits on 533, and would silently skip the test again if that function were renamed; remove it at landing {tests S med}
- NIT: scripts/closing.py:2250: I found no test where an unlinked entry meets a merged or closed pull request with another head and must ignore it, which is the negative side of the rewritten condition {tests S low}
