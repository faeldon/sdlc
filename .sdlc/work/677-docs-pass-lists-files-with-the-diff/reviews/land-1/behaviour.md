VERDICT: PASS

The docs pass gives the same answer as before, and a `preflight` now lists the checkout's files with fewer git calls. I found nothing to change.

## Notes
- There is no `checks.md` for this change, so I had no acceptance checks to read.
- The spec is Tier 1, so the Approach is the spec. It asks for three things:
  - The checkout's untracked files are listed once.
  - The docs pass gives the same answer.
  - `pull_review.py` and `factory.py`'s `docs_review()` behave as before.
- `_docs_applies()` now tries the conditions that need no file listing first. These are a listed doc among the changed paths, a path outside `tests/`, and a `CLAUDE.md` or `AGENTS.md` above a changed path. Each of them returns "applies", so the order doesn't change the answer.
- The docs-naming condition goes last. It lists only the tracked files, plus the paths the caller's diff already read, which include the untracked ones. Ignored files stay out, because `changed_paths()` already excludes them. A `files=` argument still takes the whole listing, so `pull_review.py` is unaffected.
- I did not run `factory.py`'s copy of the rule, but `tests/test_factory_docs.py` passed (see Evidence).

## Evidence
- I read the diff of `scripts/sdlc.py` and `tests/test_git_reads.py`.
- The gate record `build/round-1.gate.md` is `GATE: PASS`, `Scope: round`.
- I ran only the tests this change rests on. Seven passed:
  - `tests/test_git_reads.py -k "untracked or reads_the_diff_once"`
  - `tests/test_factory_docs.py`
- The new tests pin the git calls on a tests-only diff:
  - One untracked listing and one tracked listing, across three doc cases (none, a doc that doesn't name the test, a doc that does).
  - With a path outside `tests/`, one untracked listing and no tracked one.
  - An untracked doc is read from the diff.
- For the end-to-end path, I ran `sdlc.py preflight 677` against the change. It printed its JSON report normally.
