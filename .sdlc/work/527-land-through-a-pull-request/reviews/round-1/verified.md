- KEPT: code: C1: scripts/closing.py:2906: finishing a merged change never compares the local branch tip with the proposed commit. `git reset --keep <sha>^` drops work shipped after the proposal, then the worktree and branch are removed. `--unrecorded` is stopped only after the worktree is gone.
- KEPT: code: C2: scripts/closing.py:3083: the preview lists only what the move to the remote's base deletes. Files the change itself stops tracking are never named, and the finishing run that deletes them asks nothing.
- KEPT: security: C3: scripts/closing.py:2906: commits made on the local branch after the proposal are silently lost when the earlier head merges (same defect as C1, so one fix answers both).
- KEPT: security: C4: scripts/closing.py:2859: the finishing run compares the deploy and cleanup only with what it read itself, never with the record's `approved`. A fetch between `--check` and the run lets a command no yes covered run.
- KEPT: test: C5: tests/test_pull_request.py:945: no test would fail if a moved-base refresh measured the change again instead of keeping the first `Close`'s trailers.
- KEPT: test: C6: tests/test_pull_request.py:1408: only a changed deploy is tested as asking again, never a changed cleanup command.
- KEPT: test: C7: tests/test_pull_request.py:1358: nothing tests the deletions in the PR-mode preview, `deletes`, or `deletes.unknown`.
- KEPT: ui: C8: scripts/board.html:518: `#d-links` has no style, so the issue and pull request buttons are added with no space between them and touch.
- KEPT: ux: C9: scripts/sdlc.py:4970: a proposed change reads `waiting on review` with no command. Close with no number and status's recommendation both pick by the `→ /sdlc:close` line, so both skip it even after it has merged.
- KEPT: docs: C10: docs/REFERENCE.md:1100: the `Landing` description leaves out that a change with a pull request shows what it waits on and its URL, not `→ /sdlc:close NNN`.
- KEPT: docs: C11: docs/REFERENCE.md:171: the deploy record's "from the `Close` commit" and line 160's "after the push" are wrong through a pull request, where the record is written after the merge. AGENTS.md:176 needs the same qualification.

## Notes

- **What I ran:** only read-only commands (`git status`, `git diff --stat`, `grep`, `sed`, `cat`). I ran no tests and didn't run the gate. `build/round-1.gate.md` records a PASS for `./check.sh --round`.
- **C1 and C3:** I confirmed these by reading the code. `_covered()` is true for `merged`, and nothing in `_finish()` or `_step_shape()` reads the local tip. I didn't rerun the security reviewer's reproduction.
- **C4:** `_plans()` runs before the fetch and resolves `_landed_on()` only if the merged commit is already held locally. An outside fetch therefore changes both sides of the comparison. A fix must still let the run after a re-asked question proceed, as `test_a_changed_deploy_is_asked_again` expects.
- **C5:** I didn't repeat the reviewer's mutation. The existing assertion compares the whole message and relies on a second measurement matching the first. A run of that test with `_kept_trailers` replaced would settle it.
- **C9:** R26 asks for `waiting on review`, so the fix should keep those words and add the step after them. It will also need the pinned text in `tests/test_proposal_lifecycle.py` (`SAID`) updated, and possibly the board and pull request tests.
