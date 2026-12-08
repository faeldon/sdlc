VERDICT: CHANGES

- CHANGE: [correctness] scripts/sdlc.py:4522: on Windows, `_kill_group()`'s fallback `pipe.close()` blocks instead of giving up. `communicate()` there reads each pipe in a thread, and closing a file another thread is reading waits for that read to end. I reproduced the blocking close with a thread on a pipe on macOS: it waited until the writer closed. So a process that `taskkill /T` misses (for example one left behind by an `sh` that had already exited) still holds the 60 s limit open for as long as it lives, which is what R8 and 2026-12-08-24 set out to stop. Close the pipes only where `os.name != "nt"`; on Windows just return and leave the daemon reader threads. Add a test where the fake `Proc` has pipe objects and the Windows path never calls `close()` on them.
- CHANGE: [correctness] scripts/sdlc.py:4550: only `TimeoutExpired` kills the scope. `subprocess.run`, which this replaces, also killed the child on `KeyboardInterrupt` or any other exception. Now the scope is in its own session, so a Ctrl-C or a group SIGINT no longer reaches it. An interrupted `preflight` leaves it running with no time limit, while `_base_tree()` deletes its working directory. Add `except BaseException: _kill_group(proc); raise` after the timeout branch, with a test where `communicate` raises `KeyboardInterrupt` and the group is killed.
- CHANGE: [contract] scripts/sdlc.py:10543: the comment above `READ_ONLY` still says `preflight` runs a host's `[cases] scope` "from the change's checkout, so code the change can edit runs with no prompt". This change makes that false, and it is the comment that justifies running a host command unprompted. Rewrite it to say the scope runs from a fresh checkout of the base branch's tip (`_base_tree()`, 325), with the change's checkout passed as `{checkout}`.

## Notes

- NIT: scripts/sdlc.py:4475: `tempfile.mkdtemp()` and `tree.mkdir()` can raise `OSError` (temp folder full or unwritable), which would end `preflight` in a traceback instead of an `unread` scope with a reason {robustness S low}
- NIT: tests/test_host_cases.py:311: where symlinks can't be made, the whole test skips, including the `cd` case, which needs no symlink; parametrize the two as R3 says {tests S low}

**Done well**
- Reading the config and building the tree from one resolved commit closes the gap if the base branch moves between the two.
- The throwaway-index checkout adds no worktree and needs no lock.
- The module-import tests exercise the actual hole, an edited imported file, not just an edited entry script.
- A command without `{checkout}` fails with its reason and never reads as an empty scope.

**What I checked**
- The gate record `build/round-1.gate.md` is PASS (`Scope: round`).
- I ran `uv run --group dev pytest tests/test_host_cases.py -q -k "timed_out or base_tree or without_checkout or symlink"`: 13 passed.
- I ran a short Python script confirming that closing a pipe blocks while another thread reads it, and printed CPython's `_readerthread`. I did not run anything on Windows.
- D1 to D3 are open defaults, and I reviewed against them; I raise no new decision.
