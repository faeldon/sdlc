VERDICT: PASS

## Notes

No nits.

**Done well**
- The diff changes tests only, so no command, flag, key, path, default or behaviour that the docs describe has changed. `AGENTS.md:407`, that every git call gets `git_env()` with the call's own values over it, still holds, and the new test checks more of it.
- The docstring of `test_each_override_is_passed_where_it_is_set` says what a passed override may be (a wrapper's parameter, or a local bound once and only passed). The `_editor_fails` fixtures say why the editor is set to fail. A contributor who trips either one finds the reason where they are, so `AGENTS.md` needs no new line.

**What I read**
- **Change files:** `intent.md`, `plan.md` and `notes.md`. A Tier 1 change has no `spec.md`, and there is no `decisions.md`.
- **Diff:** `git status` and `git diff`.
- **Docs:** I grepped `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_LFS`, `git_env`, `overrides`, `test_modules`, `test_resolve` and `test_train`. `AGENTS.md` was also in my context in full. I did not read the other three end to end.
- **Nested instruction files:** a `find` showed no `CLAUDE.md` or `AGENTS.md` in a directory above the changed `tests/` paths other than the root one and `.claude/CLAUDE.md`, which imports it.
