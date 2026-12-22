- KEPT: code: C1: scripts/sdlc.py (`_run_worktree_setup`): a setup that times out gets a `⚠` line without the end of its output, which R17 asks for, though `_communicate_whole()` puts it on the exception. The "times out" test row asserts none of it.
- KEPT: security: C2: scripts/sdlc.py:3368: `checkout` calls `_write_state()` in a tree taken from the remote, and `write_text()` follows a committed `.sdlc/last-id.tmp` symlink, so a pushed branch can overwrite a file outside the repo.
- KEPT: test: C3: tests/test_checkout.py:310: both `000` and `009` are committed before the change is numbered, so the counter is below the change's number in both rows, and R18's "above" row is missing.
- KEPT: docs: C4: docs/REFERENCE.md:133: the list of commands `sdlc.py` runs itself through `sh -c` leaves out `commands.worktree_setup`, which `checkout` now runs that way.

## Notes

I settled all four by reading the code, the spec, the tests and `docs/REFERENCE.md`, plus `git status`, `git diff --stat` and greps. I ran no tests.

- **Gate:** `build/round-1.gate.md` records a PASS for `./check.sh --round` (round scope).
- **C2:** I didn't rerun the reviewer's reproduction, because it writes files. The code shows the path: `_write_state()` calls `write_text()` on the fixed temp name, and `_make_checkout()` calls it when the branch's counter is missing or low under local numbering. `_write_state()` is older code, but this change is what points it at content from the remote, so it isn't pre-existing.
- **C3:** this follows from the order in the test. The counter is committed, then `_pushed()` runs `cmd_new`, which takes the next number.
- **Outside these four:** D2 in `decisions.md` (whether `drop` also refuses an unreadable pull request) is still unticked, with the build going ahead on "refuse". I didn't judge it, since no change raises it.
