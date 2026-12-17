- KEPT: code: C1: scripts/guard.py:415: joining backslash-newlines before the line split also joins one that ends a comment, so the run on the next line is read as comment text and allowed, though HEAD refuses it and bash runs it
- KEPT: code: C2: scripts/guard.py:415: reading each physical line alone misreads a quoted string that spans lines, so a run between two such strings is scanned as quoted text and allowed, though HEAD refuses it and bash runs it
- KEPT: docs: C3: docs/REFERENCE.md:569: "a line the guard can't parse is refused only where it runs a step in the plain form" is made false by this change for a quoted shell heredoc's unparsed line, so document that case (in line with however C1 and C2 are fixed)
- KEPT: docs: C4: AGENTS.md:332: the list of what core reads of the factory's files leaves out `CLAUDE_SEEN`, which this change makes `machine_use()` read for `status`

## Notes

- I ran `run_steps()` in memory under the project's Python on four bodies, once from `git show HEAD:scripts/guard.py` and once from the working copy. All four give `['new']` at HEAD and `[]` with the diff: C1's body as quoted, the comment before the run with the prose last, C1's trailing-comment shape, and C2's body.
- I also fed bash those bodies with the run replaced by `echo RAN`. It printed `RAN` for the comment-first, trailing-comment and C2 bodies before hitting the unterminated apostrophe. With C1's body as quoted (the prose first), bash runs nothing, since the apostrophe opens a quote that never closes. So the regression tests should include a shape with the prose last, which bash does run. HEAD refuses both orders, so both should stay refused.
- D1's premise that "every run is still refused" doesn't hold for these shapes, and neither does the intent's constraint that the guard never allows what it refuses today.
- C3 and C4 are on files the diff doesn't touch, but this change is what makes each text wrong or incomplete, so neither is pre-existing.
- I did not run the gate or any `checks.md` commands.
