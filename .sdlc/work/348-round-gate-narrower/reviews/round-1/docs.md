VERDICT: PASS

## Notes

- NIT: AGENTS.md:439: the list of test-enforced invariants doesn't mention two this change pins: no script or tests' helper reads a live docstring (`test_this_repos_scripts_read_no_docstring`), and the set of loader-bound modules is fixed (`test_this_repos_bound_modules`). Someone adding a loader or a `description=__doc__` would meet them only through a red gate. The test and selector docstrings already explain both, so this is not a CHANGE. {docs S low}

**Done well:** the selector's module docstring was rewritten with the code. It now covers prose-only edits, bound modules, the `#!` and PEP 723 exception, the folder-name and listing rules, and the live-docstring fallback, which is where this repo keeps the rules' detail.

**Docs checked**
- I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the selector, `round_check`, `round-check.sh` and `SDLC_CHANGED`. I read the matching passages in `AGENTS.md` and `REFERENCE.md`, and the gate and skills' cases sections of `CONTRIBUTING.md`. I did not reread the four docs end to end.
  - `AGENTS.md` and `REFERENCE.md` describe only how the factory runs a host's `round_check`, which this diff doesn't change.
  - `CONTRIBUTING.md`'s gate section is about `./check.sh`, which is unchanged.
  - `README.md` had no match.
- `.sdlc/SDLC.md`, *The gate and the slow gate*, is outside the named docs, but I checked it. Its summary ("names the diff changed and their callers … any doubt runs every test") is loose but still a fair outline, and this diff doesn't make it newly false enough to file.

**Also read:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `round-check.sh`, the non-test diff (`.sdlc/round-tests.py`) and the new repo-pinning tests in `tests/test_round_tests.py`.

**Commands:** `git status`, `git diff`, `rg` and `sed`. I ran no tests and no gate.
