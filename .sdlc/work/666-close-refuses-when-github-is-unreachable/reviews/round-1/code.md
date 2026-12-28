VERDICT: PASS

I found no Critical or Required findings. I read the diff and the gate record. I ran no tests myself.

## Notes
- Requirements walked:
  - R1: the one-branch change in `_close_target()` covers `--check` and the two reasons. Its test also asserts the start ref, worktree and branch are untouched.
  - R2: the drop path reaches the same refusal before `record`, and a test covers it.
  - R3: the rerun past the merge refuses, then lands archived once GitHub is back.
  - R4: only target `none` still sets `kept_because`. The existing `none` and `command` tests are unedited.
  - R5: the PR test asserts the `archive:` refusal. Removing the `c.unavailable` line from `_tracker_refusals()` is safe, because `_close_pr()` refuses on the report's refusals first.
  - R6: the landing test checks the recorded stop, an unmoved `main`, and that the folder and worktree are kept.
  - R7: the `checks.md` section covers the skill and REFERENCE wording, so no suite test is needed for it.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, exit 0).
- The builder's note on departing from the spec (hiding `gh` by patching `shutil.which`) holds. The tracker reads `gh` through that same call, and the note explains why a PATH-only test lost `git` on one machine.
- The deliberately weakened wording of the refusal ("points at GitHub" instead of "names github.com") is needed for `test_core_never_calls_gh_itself`.
- NIT: skills/close/SKILL.md:69: "a GitHub close can't reach" is garbled. "a GitHub that close can't reach" would read correctly. {docs S low}
- NIT: tests/test_archive.py:318: `_no_gh` is a copy of the `shutil.which` patch in tests/test_pull_request.py, and the two could share a conftest helper. {tests S low}
- Done well: the change is a subtraction. Target `github` joins the refusal branch the other targets already use, so every path (local, PR, drop, `--check`, factory) gets the refusal with no new code. Each new test was shown to fail when the old condition is put back.
