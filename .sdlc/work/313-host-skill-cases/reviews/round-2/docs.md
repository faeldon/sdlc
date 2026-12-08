VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:207: the list of what the landing question shows (failed, hit the sandbox, skipped), and the matching parenthetical in the risk-signal list at line 194, leave out the host run that is `inconclusive`, which the rework now shows and signals; add it to both (docs/REFERENCE.md already says it, so nothing here misleads a host). {docs S low}

**Done well**
- All three kept docs changes were made:
  - `docs/REFERENCE.md` now says `{out}` already holds `run-cases`' own `scope.json` and nothing else, which matches `_case_run_dir()` and `_run_host_cases()`.
  - `skills/ship/SKILL.md`'s `cases` bullet now covers both `evals/` and a host's `[cases]`, including `unread`.
  - `plugins/factory/skills/land/SKILL.md` now treats an `unread` scope as due, in the field list, Step 1 and the later bullet.
- Last round's nit is fixed: `### Your own skills' cases` now comes after the general `sh -c` paragraphs.
- The new `inconclusive` wording in `docs/REFERENCE.md` and the land skill matches `_case_inconclusive()`, `_cases_shown()` and `_cases_signals()` in `landing.py`.

**Read:** `git status`, the diff of the docs, skills and `landing.py`, `decisions.md`, the relevant parts of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and `plugins/factory/README.md`, and `_run_host_cases()` and `_case_run_dir()` in `scripts/sdlc.py`. I also grepped the root `README.md` for the cases and found no mention. I didn't run the gate or any tests.
