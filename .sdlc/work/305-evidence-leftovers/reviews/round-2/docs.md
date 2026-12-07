VERDICT: PASS

## Notes

No nits. The round 1 docs review kept no docs change, and the rework made none of the four named docs false.

- **Symlink marking** (`factory.py`, `factory_records.py`): `docs/REFERENCE.md:894-896` and the factory README still describe what gets written as `<path-to-clone>`. The rework only makes that true for paths reached through a link too. The rule is in both `placeholders` docstrings and in `_through_links()`.
- **Narrower `cd` rule** (`evidence.py`): the module docstring now says a worktree session that ran `cd` to the main checkout has left home. `plugins/factory/README.md:365-367` and `AGENTS.md:381-385` point to that docstring, so neither needs the text again.
- **Round 1's pre-existing item** (`skills/ship/factory.md:20`) was already filed, so I haven't raised it again.

**Done well:** the new docstrings explain why, not just what: git names the main checkout resolved, and a recorded bare `<path-to-clone>` means the main checkout alone.

**Read:** `intent.md`, `decisions.md`, the round 1 docs review, `build/round-2.md`, `git status`, and the diff of `docs/REFERENCE.md`, `evidence.py`, `factory.py` and `factory_records.py`. I grepped `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for evidence, placeholder, symlink and `cd` wording. I didn't read the reworked test files' diffs, since they make no doc claim, and I didn't run the gate.
