VERDICT: PASS

No doc this diff made false, and the diff adds nothing a reader would need and couldn't find quickly.

- The behaviour change is narrow. At landing, an untracked path the base branch's committed `.gitignore` files ignore is left in the worktree with `--leave`. It is neither counted as a stray nor staged. This applies in `_ship_args()` and in `_amend_record()`.
- `plugins/factory/skills/land/SKILL.md` already says this, in the `land --close` step description.
- `docs/REFERENCE.md:1209` describes ship by hand refusing an untracked file outside the folder. That is a separate path, and the diff doesn't change it.
- `plugins/factory/README.md:812` lists `build/land-<n>.untracked`. It now omits ignored paths, but the README's line is generic and still holds.
- `AGENTS.md`'s `git_env` and `GIT_DIR` override claims are unaffected. `tests/test_modules.py` pins the new override.

## Notes
- NIT: `plugins/factory/README.md`:812: `build/land-<n>.untracked` could say ignored paths are omitted. {docs S low}
- Done well: the `SKILL.md` edit puts the behaviour in one place and names both places it applies, the ship and the record's amend.
- I read `AGENTS.md`, `docs/REFERENCE.md` (by grep), `docs/CONTRIBUTING.md` (by grep), `plugins/factory/README.md` (by grep) and the diff. I did not read `intent.md`, `spec.md`, `plan.md` or `README.md`. My first shell call, which would have read `intent.md`, didn't run because the machine's slots stayed short.
