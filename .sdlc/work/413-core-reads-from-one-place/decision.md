DECISION: READY

**Why:** All seven round-1 reviewers returned `VERDICT: PASS` with no Critical or High finding. The gate (`./check.sh`) passed. The diff matches the intent's Approach: `cmd_context()` takes its base from the main checkout's config, `closing._lock_path()` and `board._common_dir()` read the common dir through `sdlc.git_common_dir()`, and the test fixture empties git's global ignore and attributes files. Each of the three outcomes has a test that fails without its fix. There is no `notes.md` and no `decisions.md`, so nothing is left undone and no default is open.

**Open items:** None.

**Decisions to confirm:** None.

**For the person at ship:**
- Look first at `scripts/closing.py: _lock_path()`. It is on `[review] sensitive`. The lock path should be unchanged, in git and in the `.sdlc/lock` fallback outside it.
- Then look at `scripts/sdlc.py: cmd_context()` (the base now comes from `load_config(main_root(root))`) and the `tests/conftest.py` fixture.
- The change touches no published interface.
- No reviewer ran the tests. They rest on the gate record, which is a green `./check.sh`. The behaviour reviewer and the test reviewer both had their shell calls refused when the machine's slots stayed short.
- Security left one nit, which `findings.md` also carries: `tests/test_suite_shape.py:133` asserts `"set" in …` on the `check-attr` output, which is loose. Matching the full `y.txt: marked: set` line would make it exact.

- IMPACT: none — an internal read-path fix and a test-harness isolation change; nothing a user of the previous release receives changes, except that a change can no longer steer its own context review.

No unticked `- [ ]` items, so there are no UNDONE lines.
