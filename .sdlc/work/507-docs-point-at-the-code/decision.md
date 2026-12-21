DECISION: READY

**Why:** All three reviewers returned PASS in round 1, and the gate record is PASS. Each of R1 to R12 maps to a new or moved test, or to a `checks.md` section the test reviewer judged sound. The Architecture section is 354 lines, under the 400 cap. The factory paragraph is two blocks of 28 and 18 lines. The invariants section is untouched, and the diff changes only docs and tests. Nothing in the reviews suggests the spec was wrong.

**Open items:** None. All three reviewers passed, and the only findings are low nits (below). No `notes.md` or `decisions.md` exists, so there are no open defaults, no blocking decisions and no undone items.

**Decisions to confirm:** None.

**What the person should see at the landing:**
- SHOWN: The test reviewer's behaviour pass found that a command in the rejection names `tests/test_factory_docs.py::test_the_readme_names_cores_reads_of_the_factory`. That test is defined in `tests/test_modules.py`, so the command as written collects nothing. With the id corrected, all 8 tests passed. — It is a slip in the command's wording only, and the test itself is fine.
- SHOWN: The docs and code reviewers both note that the README's new section keeps bare change-number tags such as `(309, 374)` and `(435)`, copied from `AGENTS.md`. They read like line numbers. — A low nit that can be reworded later.
- SHOWN: The test reviewer's nit: `_fields` in `tests/test_metrics.py` reads only lowercase letters, so a future cause name with an underscore or digit would be missed by the R7 test. — A low nit that can be tightened later.
- SHOWN: R3's name check only sets a floor, because a name that survives doesn't prove its rule did. The docs reviewer read the moved prose against the base's, and the person's read of the new map covers the rest.

**A check only the person runs:**
- PERSON: Read the new map once in a fresh session (`claude --plugin-dir .claude/worktrees/507-docs-point-at-the-code`) and say whether it still reads as a map of the boundaries. The person at the landing runs this.
- PERSON: Read the README's new `### What sdlc reads and writes of the factory's` as a host's maintainer would. The person at the landing runs this.

Both are judgments of readability. The structural parts are already pinned by tests (R1, R2, R4, R9), so neither stands in for a test the repo could run.

**For the person at ship:** Start with the `AGENTS.md` diff, to see that the two factory paragraphs still read as boundaries. Then read the README's new section, then the `docs/REFERENCE.md` lists. No published interface changed. The only change near `docs.policy` is the Architecture map above the invariants, and the invariants section is unchanged byte for byte (R6).

- IMPACT: none — docs and tests only, and nothing anyone receives changes.

**Undone items:** None. There is no `notes.md`.

**Recover:** None needed. The prompt names no irreversible paths.
