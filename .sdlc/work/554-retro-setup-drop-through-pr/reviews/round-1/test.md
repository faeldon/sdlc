VERDICT: PASS

Every requirement has a test that would fail without it, and I found nothing to change. I ran no test myself. The gate's record is `build/round-1.gate.md`, and shell calls failed with exit 75 (slots short) on every retry, so I read the tests and the gate record only.

## Notes

- **Gate:** Attempt 1 failed with `7 failed, 8691 passed, 88 skipped`. One of the failures was `Sdlc-Counted` missing from the feature map, and another was `test_modules.py::test_each_override_is_passed_where_it_is_set`. Attempt 2 is `Verdict: PASS` on `./check.sh --round` (`Scope: round`).
- **R1:** `test_a_local_commit_is_as_it_was` runs for land unset and `"local"`. It checks the commit's parents and message, that no `fetch`, `ls-remote`, `push` or `commit-tree` ran, that `gh` was never called, and that `sdlc-records.json` is absent.
- **R2–R7, R9–R17:** the 49 tests in `tests/test_record_pull_request.py` cover these, most of them parametrized per kind (retro and setup). Examples:
  - proposing the first time, and two clones never sharing a branch
  - the leased push reaching only a record's branch
  - the checkout restored, and a stop at each step losing nothing
  - refusals changing nothing, and `--check` writing nothing
  - what a yes covers, a second record being refused, and a closed one beginning afresh
  - a moved base, a conflict and a foreign commit
  - the register replayed by entry, another retrospective landing first, and merge-shape finishing
- **R8:** `tests/test_record_lifecycle.py` has 8 tests, and the existing lifecycle and stage tests were adjusted.
- **R18–R20:** `test_the_window_starts_where_the_last_one_counted_to`, the counted-line test with bad values, `test_every_reader_of_the_window_starts_there`, `test_two_over_one_window_are_read_as_one` (which includes a second clone reading the same figures) and the teammate-list test.
- **R21–R23:** the drop tests cover:
  - no commit, push or pull request, and the reason landing on the issue
  - a failing `comment`, `close`, `edit` or `view` leaving the worktree and branch in place
  - stops before and after each drop step, never leaving the last commit unreachable
  - checkout being refused for a kept drop
  - the retrospective's `unmeasured` entry and its report text
- **R24:** `test_status_says_what_one_in_flight_waits_on` runs over every state and checks `readiness`'s `proposal`.
- **R25:** `tests/test_skills.py` carries the skill checks, with 68 lines changed.
- **`checks.md`:**
  - *Its limits* is a sound check. It reads `docs/REFERENCE.md` and fails if the section names setup, a retrospective or a drop, or lacks the new names.
  - *pr-check* runs in a scratch repo and leaves the tree unchanged. As its own text says, it can't fail unless a change adds a mention, so it guards against regression only.
- NIT: checks.md `## pr-check`: the final `grep -qiE 'retro|setup|drop'` runs over the whole JSON, so a future unrelated prerequisite wording containing "setup" would fail it; match the three commands' own phrases instead {tests S low}
