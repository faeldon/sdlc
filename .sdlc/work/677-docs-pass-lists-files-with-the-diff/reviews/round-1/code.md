VERDICT: PASS

The change meets the Outcome. `_docs_applies()` now asks git only for the tracked files (`ls-files --cached`). It reads untracked docs from the paths `_passes_report()` already holds from the diff reading (`changed`, passed as `diffed`). `--exclude-standard` still keeps ignored files out, since `changed_paths()` applies it. The answer is the same for every diff.

- **Same answer:** the (b) check, the only one that needs the file listing, now runs last. The other rules, (a), (c) and (e), each return None whichever way they are reached. A diff outside `tests/`, or one with a `CLAUDE.md` above a changed path, now settles the pass with no listing at all.
- **Other callers:**
  - `pull_review.py` still passes its own `files`, so it is unchanged.
  - `tests/test_factory_docs.py` calls `_docs_applies()` without `diffed`. I ran it together with the new tests (4 passed).
  - The round gate record `build/round-1.gate.md` is PASS.
- **Tests:**
  - `test_preflight_lists_the_untracked_files_once` pins the git calls on a tests-only diff, over three doc shapes.
  - `test_the_docs_pass_reads_untracked_docs_from_the_diff` pins the untracked-doc case. Both fail without the change.

## Notes
- **Done well:** the docstring says why the check order changed. The call-count test covers both the tests-only and the outside-`tests/` case.
- **Tests run:** `tests/test_git_reads.py -k "untracked or docs_pass"` and `tests/test_factory_docs.py`. I did not run the gate.
- NIT: scripts/sdlc.py:14884: the `any(...)` over `changed` and the parents loop now run before the `files` build, which is the point; a one-line comment is not needed, so none is asked {style S low}
