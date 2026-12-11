VERDICT: CHANGES

- CHANGE: [correctness] tests/test_round_tests.py:343: R4's "module-level change" branch has no test that would fail without it. Dropping `loose or` from `.sdlc/round-tests.py:569` leaves every test green: the module-level tests use `app.py`, which has no `main()`, so `not _has_main()` already widens, and `ENTRY` only edits function bodies. In `test_a_process_starting_test_waits_for_an_entry_point`, add a case that changes only a module-level line of `entry.py` (for example, prepend `import os`) and asserts `tests/test_whole.py` is picked.
- CHANGE: [correctness] tests/test_round_tests.py:225: R3's `args=` position has no test. Removing `.sdlc/round-tests.py:511` fails nothing. Add an `ARGV` case that holds the name only as `go(args=["tidy"])`.
- DECISION: [default] D1's caps leave no headroom: `cmd_ready` 24, `render_issue` 8, `folder_ignores` 61 and `_resolve_trunk` 38 equal today's counts. A later change that adds one test file in those sets, such as one that starts a script, would fail `test_the_selection_on_this_repo_is_bounded`. Its round gate would not pick `tests/test_round_tests.py` unless it reached it some other way, so the failure would show at the landing. Keep the caps exact? Assuming yes.
  - OPTION: keep D1's exact caps — any widening of the selection is noticed; an unrelated change can be ejected at the landing and has to raise a number
  - OPTION: add a few files of headroom to each cap — fewer false reds; it loosens D1's numbers, and the spec says to ask first
  - OPTION: assert each count as a share of the test files — grows with the suite; it changes R5's wording
  - WHY: D1 is your answer and loosening a bound is "ask first", so the default leaves it as it is
- DECISION: [default] R6's corpus cannot show a miss. All three cases fail in files that are in `ALWAYS`, so the test passes however narrow the selector is. Land with that, knowing the miss rate is still unmeasured? Assuming yes.
  - OPTION: land as is — the landing's full check still catches every miss; R6 bounds nothing until a failure outside `ALWAYS` is added
  - OPTION: wait for a corpus drawn from more history than 321–335 — might measure something; it changes R6's window and delays the saving
  - WHY: the corpus matches what history holds (I redrew the failing attempts and got the same two), and `notes.md` already says this

## Notes

- NIT: [correctness] .sdlc/round-tests.py:537: deleting a `@command` definition from a script that has `main()` now skips the process-starting tests, because the removed name is no longer in `commands()` or read by anything. Set `starters` in `select()` when a changed name is no longer defined in its script, which widens on doubt, and test it {robustness S med}
- NIT: .sdlc/round-tests.py:259: `callers()` has no user left in the selector or its tests. Delete it; `_reach()` stays for `runners()` {refactor S med}
- NIT: .sdlc/round-tests.py:33: in the module docstring, `(starts_script())` now follows "or that won't parse", so it reads as if it describes parsing. Move it after "starts a script as a process" {docs S low}

**Done well:**
- `select_names()` is the same code the round gate runs, so the tests on this checkout measure the real selector.
- The hop-depth and hub tests are built from the constants, so tuning the constants keeps them meaningful.
- `notes.md` says plainly that the corpus is weak.

**Checked:**
- I read `build/round-1.gate.md`: PASS on `./round-check.sh`.
- I redrew R6's failing gate attempts for 321–335 with git reads. They match `CORPUS`: 322 and 324, both land gates.
- I searched for users of `callers()`.
- I ran no tests. The two missing-test findings come from reading the code and the tests, not from trying the edit.
