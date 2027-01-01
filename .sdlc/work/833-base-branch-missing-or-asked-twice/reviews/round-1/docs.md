VERDICT: PASS

I found no CHANGE lines. The diff changes no user-visible behavior, so none of the four docs I read says anything false after it.

- **`retro` with no base branch:** `docs/REFERENCE.md` (around lines 3458–3480) already says each workaround count is "null with its reason when the window has no commit". The `retro.py` fix makes the code do what that text says, so the doc needs no edit.
- **Base-branch detection:** `AGENTS.md:94` describes `_resolve_trunk()` only as detecting `main`, else `origin/HEAD`'s branch. The new per-repo cache doesn't change that, and its detail belongs in the function docstrings, which the diff updated.
- **Other docs:** `README.md` and `docs/CONTRIBUTING.md` have no lines about `_TRUNKS`, `_checkouts()` or `_docs_lists_at()`, so nothing in them went stale. The intent adds no setting, command or printed output, so nothing new needs a `[context]` line.

## Notes
- NIT: docs: none worth raising.
- Done well: the docstrings of `_resolve_trunk()`, `_trunk_key()`, `_checkouts()`, `_docs_lists_at()` and `_copy_only()` were updated to match the new behavior, including why the cache is keyed per repo and why the board clears it.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (grepped for the changed names and read the workarounds section), the change's `intent.md`, and the diff of `scripts/`. I didn't read the tests' diffs. Stale lines: none, as the prompt said.
