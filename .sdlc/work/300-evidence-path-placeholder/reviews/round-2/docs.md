VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:351: "cited as `$ <command>`, exactly as it ran it" leaves out the `<path-to-clone>` form the check now accepts. Line 358 already points to the docstring for the check's rules, so adding "paths" to that parenthesis would be enough. {docs S low}

My other round 1 nit, about the `evidence.py` docstring, is fixed. The "Paths (300)" paragraph now matches `_cloned()`: a bare `<path-to-clone>` may stand for the main checkout or this change's own worktree, and a citation that spells out a worktree names only that worktree's runs.

The rework made the change kept last round. The match is now one-way, and `test_a_worktree_citation_borrows_no_other_checkouts_run` covers both the red-worktree-then-green-main case and another change's worktree. I read the tests and didn't run them.

**Done well:**
- The behaviour brief's new sentence, `<path-to-clone>` "for the main checkout's path or your worktree's, and nothing else", is still true after the rework narrowed the match. It also says to cite variables as they ran, which matches the default recorded in D1.
- The docstring states the one-way rule and the negated `pipefail` exception where `AGENTS.md` and the factory README already send readers, so neither needs the text again.

**Read:**
- `intent.md` and `decisions.md`.
- `git status` and `git diff`.
- `_placeholders()` in `factory.py`.
- The evidence passages of `plugins/factory/README.md` and the `evidence.py` docstring.
- A grep of `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the factory README and the factory agents for `<path-to-clone>`, evidence and `pipefail` wording. I found no line in the named docs that this diff makes false.
