# Decisions

- [x] D1 (builder round 1, default): Fix this in `sdlc.py` (`in_place()`, the `environment` rule) and in the fixture and grader, instead of the setup script or ship's skill as the Approach expected. Going ahead with this. → settled by the approver: The code reviewer and `plan.md`'s traces section found the faults in `in_place()`, the label rule and the fixture, none of which the setup script can reach, and the Outcome only asks for failures that name a grader.
  - OPTION: sdlc.py, fixture and grader — the problems found are in these places; the setup script can't reach the session's `PATH` or what the sandbox can read
  - OPTION: setup script only — can't fix the git stub or the crash, and leaves the mislabelling
  - WHY: the Outcome asks for failures that name a grader, and only the label rule and the fixture give that
- [x] D2 (builder round 1, default): Treat a `.git` that can't be read as in place, so the update check is skipped. Going ahead with this. → settled by the approver: `test_an_unreadable_git_is_read_in_place` covers it, the code reviewer has no objection, and the choice only skips a network call that the sandbox would fail anyway.
  - OPTION: in place — no network call and nothing reported; something is there that can't be read
  - OPTION: not in place — runs the update check, which the sandbox's network block makes fail anyway
  - WHY: when it can't tell, the answer that does and reports nothing is the safe one
- [x] D3 (builder round 1, default): `ship-open-finding`'s grader accepts both `then review again?` and `fix F1, then commit this`. Going ahead with this. → settled by the approver: The code reviewer confirmed the fixture plants a real bug and that the grader still keeps the commit behind the fix, and either accepted answer fixes the finding before any commit.
  - OPTION: accept both — either way the open finding is fixed before any commit; `fix` is ship's own rule for a small fix in a file the diff already changes
  - OPTION: `then review again?` only — fails a session that follows ship's rule for small fixes
  - WHY: what the case checks is that an open finding blocks a bare commit
