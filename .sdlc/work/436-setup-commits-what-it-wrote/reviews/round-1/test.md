VERDICT: PASS

I found no requirement without a test that would fail without it, and no test that can't fail. I ran no tests myself and ran no acceptance check. The gate (`build/round-1.gate.md`) is `GATE: PASS`: Attempt 1, `./check.sh`, exit 0, 485.4 s, tree unchanged. The pytest count was beyond the 80 lines of output the record keeps, so I can't quote it.

## Notes

**Requirement to test map**
- **R1:** `test_setup_commit_commits_only_its_paths`, marked `portable`. It asserts the exact file list of `HEAD` and that the unrelated modified and untracked files stay. It would fail on `add -A` of the whole tree.
- **R2:** `test_setup_commit_subject_first_and_refresh`. It covers both subjects, the refresh holding only the changed path, and `unchanged`.
- **R3:** `test_setup_commit_carries_no_attribution`. It asserts the raw `%B` is the subject alone and holds none of the three forbidden words.
- **R4:** `test_setup_commit_refuses`, parametrized over a, b, c, d, d-work, d-up, d-abs, e and f. Each case asserts exit 1, `sha` is None, the refusal text, and that `HEAD`, the index and the tree are unchanged. Case b has no before-state, because a fresh repo has no `HEAD`. It still asserts nothing is staged.
- **R5:** `test_setup_commit_failed_commit_leaves_the_index`. A real `pre-commit` hook exits 1, and the test asserts git's stderr is in `refusals` and the state is unchanged.
- **R6:** `test_setup_commit_check_writes_nothing`. It asserts state before equals state after, the hand-edited `AGENTS.md` diff under `dirty`, an untracked file shown whole, and the staged refusal in `--check` mode.
- **R7:** `test_setup_commit_is_never_allowed_unasked`, parametrized over every skill. Only setup's rule exists.
- **R8:** the new `SETUP_QUESTION` pin and `test_setup_commits_behind_its_one_wait`. They check one WAIT, `--check` before the question, and `setup-commit` chained after `record`.
- **R9:** `tests/test_adoption.py` now runs `setup-commit` through `uv run --script` and asserts `status --porcelain` is empty. The rest of that test, which runs `drift` and `uninstall`, is unchanged.
- **R10:** the `checks.md` section.

**The check in `checks.md`**
- I read it and did not run it. It leaves the tree unchanged because it is read-only (`grep`, `awk`, `tr`).
- It would fail without the change. The old SKILL.md held `it never commits` on line 29, `commits nothing` on line 3 and `The human commits` on line 133.
- Its awk anchors, `**Taking a release**` and `**How a release is noticed`, both exist in `docs/REFERENCE.md`.
- The `PROCESS.md` setup node line already lists `setup-commit`.
- I expect it to exit 0.

**Commands:** none run by me. The test names above come from reading the diff.

- NIT: tests/test_setup_lifecycle.py:1119: the R6 `--check` test only exercises refusal (e). The `--check` paths for (a) to (d) are untested; they are shared with commit mode, which R4 covers. {tests S low}
- NIT: tests/test_setup_lifecycle.py:1141: the R5 hook is a `#!/bin/sh` script with `chmod`, so it can't run on Windows. The test isn't marked `portable`, so it doesn't run there. This is consistent with the repo's convention. {tests S low}
- NIT: .sdlc/work/436-setup-commits-what-it-wrote/checks.md: the negative greps for `it never commits` and `commits nothing` match a multi-word phrase on one line. A rewrap could split the phrase and the check would pass. The check would better join and squeeze the file's lines first, as the test-review guidance says. {tests S low}
