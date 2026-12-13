VERDICT: PASS

## Notes

No docs need changing, and there are no nits.

- **Nothing made false:** `_base()` now reads `[git] base` from the main checkout's `.sdlc/config.toml`. No doc I read says the factory takes it from the change's worktree.
- **Existing statements that still hold:**
  - `docs/REFERENCE.md`, *The base branch: `[git] base`*, says a set `git.base` is the base branch, without saying which checkout it is read from.
  - `docs/REFERENCE.md:447-451` says the docs lists come from the base branch's config, never the checkout's. The factory's `_docs_at()` still reads them that way.
- **Nothing new to add:** the rule that a worktree never picks the base branch is stated in `_base()`'s docstring, and the new tests enforce it.
- **Core readers left for later:** `notes.md` records, as an unticked line, that `cmd_context()`'s default base and a few other core readers still use the given checkout's config. That is a matter of code, and I found no doc line it makes false, so I filed no `PREEXISTING` item. I didn't trace how ship's `preflight` derives the `trunk` it passes to the context report.

**Done well:** the new docstring says where the name is read from and why, including the fallback. It puts the rule beside the one function all the callers go through, so no map entry is needed in `AGENTS.md`.

**What I read:**
- **Change folder:** `intent.md`, `notes.md`, `build/round-1.md` and the top of `build/round-1.gate.md` (PASS, round scope). The change is Tier 1, so there is no `spec.md` or `plan.md`.
- **Diff:** `git status` and `git diff` for `plugins/factory/scripts/factory.py` and `tests/test_land.py`.
- **Docs:** `AGENTS.md`, which was loaded in full, and targeted searches and sections of `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`. I did not read those four end to end.
- **Code checked:** the relevant parts of `scripts/sdlc.py` and `factory.py`, using `grep`, `sed` and `find`.
