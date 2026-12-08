- KEPT: code: C1: scripts/sdlc.py `_kill_group()`: on Windows, the fallback `pipe.close()` waits on a pipe that `communicate()`'s reader thread is still reading, so the wait after a timeout isn't bounded. Close the pipes only off Windows, and test that the Windows path never calls `close()`.
- KEPT: code: C2: scripts/sdlc.py `_host_scope()`: only `TimeoutExpired` kills the scope. A `KeyboardInterrupt` or other exception now leaves it running in its own group while its tree is removed. Kill the group, re-raise, and test it.
- KEPT: code: C3: scripts/sdlc.py, comment above `READ_ONLY`: it still says the scope runs from the change's checkout as code the change can edit. Rewrite it to say it runs from the base tip's tree, with `{checkout}` passed in.
- KEPT: test: C4: tests/test_host_cases.py: the main checkout is clean at the base tip, so a write to its real index wouldn't change `_state()`. Stage a file in `h.root` before the snapshot in both tree-removal tests.
- KEPT: docs: C5: docs/REFERENCE.md, `cases` placeholder bullet: the example `git diff --name-only {base}` misses untracked files, and `scope` runs before the commit, so a host copying it could miss a new skill and print an empty scope. Add `ls-files --others --exclude-standard`.

## Notes

- **What I read:** `intent.md`, `spec.md`, `plan.md`, the round's gate record (PASS, `./round-check.sh`, round scope), the diff of `scripts/sdlc.py`, `docs/REFERENCE.md` and `tests/test_host_cases.py`, the `READ_ONLY` comment and `changed_paths()`. I did not run the gate or any test.
- **C1:** I ran a small pipe-and-thread script on macOS, and `close()` waited the full 3 s until the writer closed. I also read CPython's Windows `_readerthread`, which calls `fh.read()` on that same file object. I haven't run it on Windows.
- **C1 and the spec:** the spec's Design says to close the pipes if the second wait times out. Skipping that on Windows departs from the Design text, but it is what R8's bounded wait needs.
- **C2:** I read `subprocess.run`, which kills the child on any exception, including `KeyboardInterrupt`.
- **C4:** settled by reading. I didn't drop `GIT_INDEX_FILE` and rerun the tests, since that would mean editing a file.
- **C5:** the spec's Design gives the same one-command example, so the gap starts there. R11 doesn't require that wording, so fixing the doc breaks no requirement.
