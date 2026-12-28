VERDICT: PASS

I read the diff, the spec, the gate record and `checks.md`. I ran no tests myself and didn't run the check.

## Notes

**Requirement coverage**
- **R1:** `test_close_with_github_unreachable_refuses_before_its_merge` covers both unreachable reasons (`gh` missing from `PATH`, `origin` off github.com) and both `--check` states.
  - It asserts exit 1 and an `archive:` refusal that names the reason and says "close again".
  - It asserts there is no `kept_because`.
  - It asserts `main`, the start ref, the worktree and the branch are unchanged.
  - Before the fix the close exits 0 and lands, so the test fails without it.
- **R2:** `test_a_drop_with_github_unreachable_refuses_before_its_record` checks that no `record` step ran and that nothing moved.
- **R3:** `test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived` merges by hand with `--ff-only`. It then asserts a refusal with `main` unchanged and the folder still there. A second run with GitHub back lands archived, with `archive` in `done`, `archive.location` set and the folder gone.
- **R4:** The existing tests are untouched (`tests/test_sdlc.py` and `tests/test_adoption.py` aren't in the diff, and the `tests/test_archive.py` edit only adds tests). The default target is still `none`.
- **R5:** `test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal` asserts the `archive:` refusal. It also asserts there is no `kept_because`, and it reuses `_refused`, which I take to check that nothing is pushed or recorded.
- **R6:** `test_a_close_refused_for_an_unreachable_github_stops_the_landing` drives `land --close`. It asserts a stop record carrying the refusal's words, `main` unmoved, and the folder and worktree kept.
- **R7:** The `checks.md` section is a single `sh` block of greps, joined to ignore line wraps with `-z` and `[[:space:]]`. I compared each pattern against the new text in `SKILL.md` and `REFERENCE.md` and each matches. The first grep fails if the old "GitHub can't be reached" wording returns. The pipeline's last stage is `grep -qx 0`, so `set -e` behaves. The check changes no files.

**Test quality**
- The `gh` removal patches `shutil.which` for `gh` only, so `git` stays findable.
- The tests share no state.

**The run**
- The gate record `build/round-1.gate.md` reads `GATE: PASS` for `./check.sh --round --remote`, Scope: round.
- The "7 failed" in the evidence record is the red-first run before the fix. The seven are the new tests: two R1 parameters × `--check`, plus R2, R3 and R5.
- The gate's count line wasn't visible in the part of the record I read.

- NIT: tests/test_pull_request.py:812: the `shutil.which` patch is the same as `_no_gh` in `tests/test_archive.py`, written out a second time {tests S low}
