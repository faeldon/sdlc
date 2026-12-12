VERDICT: PASS

The diff changes only three test files. It adds no command, flag, key, path or behaviour, and no doc names the helpers it touches. I grepped the four docs for `EVIDENCE`, `_rows` and `PASS_LINES` and found no match. The one hit, `docs/REFERENCE.md:1576`, is the word "rows" in unrelated prose.

## Notes
- No NITs.
- **Done well:** the diff reuses the shared `EVIDENCE` helper instead of keeping a copy. The new `closes`-row test pins the `_rows()` fix, and the `docs` case is added to the existing parametrized pass test.
- **Read:** `intent.md`, the full `git diff`, and `AGENTS.md`. I searched `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` with grep only; I did not read them in full. No `CLAUDE.md` or `AGENTS.md` exists above the changed paths beyond the root one. I did not read `spec.md` or `plan.md`; a Tier 1 change has neither, and the diff was enough to judge.
