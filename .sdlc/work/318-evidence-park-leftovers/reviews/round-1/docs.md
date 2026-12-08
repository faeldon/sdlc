VERDICT: PASS

## Notes

No nits. The four named docs still hold after this diff, and the change adds nothing a reader needs that the docstrings don't already say.

- **Symlinked checkout paths:** none of the named docs describes how a path is resolved. `docs/REFERENCE.md`'s account of `<path-to-clone>` in the hand gate's record is still true, and so is `plugins/factory/README.md`'s note about paths filed as marks. `_placeholders()`'s docstring ("each other absolute path that resolves under it, through a symlink, is marked too") also still holds.
- **Park notes:** `docs/REFERENCE.md` says each busy value has its control characters dropped when written, which is unchanged. The new dropping when `NOTE` lines are read is stated in both `read_park()` docstrings.
- **Tampered note:** the change only adds a test, so no doc is affected.

**Done well:** both copies of `_through_links()` and `read_park()` have docstrings updated in step with the code, including the `..` exception and the example (`.venv/bin/python`) that explains why only the leading part is resolved.

**Read:**
- **Change folder:** `intent.md`, `plan.md` and the first line of the round-1 gate record (`GATE: PASS`). There is no `spec.md`, as this is Tier 1, and no `decisions.md`.
- **Diff:** `git status`, and `git diff` over `plugins`, `scripts` and `tests`.
- **Docs:** `AGENTS.md` as loaded. I searched `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for the affected terms and read the matching passages, not each file end to end.
- **Docstrings:** the related ones in `evidence.py` and `factory.py`.
