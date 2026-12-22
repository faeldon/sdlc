- KEPT: code: C1: scripts/closing.py:2362: `_read_fixups()` ignores a failed fetch, both in the run (2362) and in `--check` (2370-2374). A proposed change whose branch can't be fetched is then reported as "Somebody rewrote", with a `--force-with-lease` command that could force away a teammate's fixup. Check the return code in both places, refuse with the fetch error and no hand-push command, and add a test.
- KEPT: security: C2: scripts/closing.py:2692: `_credited()` writes a fixup author's name unescaped, so a `\r`, U+2028 or similar inside it starts a new line for `parse_trailers()`. That forges `Sdlc-*` trailers on the change's commit, and scripts/sdlc.py:9130-9132 reads `landed` and `findings` from that commit. Collapse whitespace in author, email and subject in `_read_commit()`, and test that the parsed trailers don't change.
- KEPT: security: C3: scripts/closing.py:2407: the `.sdlc/work/` refusal compares case-sensitively, so a fixup under `.SDLC/work/…` passes it. On a filesystem that ignores case, that can overwrite the change's folder or the register, which R6 says is refused. Compare casefolded and add the test case.
- KEPT: test: C4: .sdlc/work/533-fold-teammate-fixups/checks.md:21: `grep -qi "fold"` matches "folder", so the fold half of R17 is unproven. The file is new in this change, so this isn't a pre-existing problem. Match whole words.
- KEPT: docs: C5: skills/close/pull-request.md:16: it says `--check` "writes and fetches nothing", but `--check` now fetches a teammate's commits into a temporary folder. The `_close_pr()` docstring at scripts/closing.py:2122 says the same ("not even a fetch"). Fix both.

## Notes

- **What I ran:** only reads of the code, spec, checks and gate record (PASS, `--round` scope). I ran no tests and no `checks.md` commands.
- **C1:** settled by reading. A failed fetch leaves the tip's objects missing, so each `merge-base` call returns None, `rows` is empty and the "rewrote" branch is taken.
- **C2:** `splitlines()` breaks on all six separators the change names, and `_git_said()` decodes bytes without translating newlines. I didn't build a commit to confirm git keeps them in an author name, since that writes objects. The security reviewer reports doing it, and the R7 test with the separators added would settle it.
- **C3:** settled by reading the comparison. I didn't reproduce the overwrite the reviewer describes.
- **C4:** at HEAD, `grep -ci fold` hits 64 lines of `docs/REFERENCE.md` and 1 of `pull-request.md`, and `grep -ciw fold` hits none in either. The `Co-authored-by` half of the check can still fail.
- **C4 and `untouched`:** the script lists it there, apparently because the change folder is untracked. The file exists only as part of this change.
- **Line numbers:** C1's cited line 2162 and C5's 2122 don't quite match the file. The code for C1 is at 2362 and 2370-2374.
