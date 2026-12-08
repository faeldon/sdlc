VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:115-116: the new text tells a runner to reach the change as `git -C {checkout} diff --name-only {base}`. That command leaves out untracked files, and `scope` runs at `preflight`, before ship commits. A host that copies it would not see a newly added, uncommitted skill, could print an empty scope, and no `Skill evals:` note would be asked for. The plugin's own diff reader, `changed_paths()`, adds `ls-files --others --exclude-standard` for this reason. Edit the end of the bullet to: "reaches the change through `{checkout}`: its diff is `git -C {checkout} diff --name-only {base}` together with the untracked files, `git -C {checkout} ls-files --others --exclude-standard`, since `scope` runs before the change is committed."

## Notes

- NIT: docs/REFERENCE.md:114: "nothing installed in it" could also say that Git LFS files are left as pointers (`GIT_LFS_SKIP_SMUDGE=1`), so a runner can't read LFS fixtures from the base tree {docs S low}
- NIT: docs/REFERENCE.md:123: the reflowed line "So one config means the same thing…" runs well past the width of the lines around it {docs S low}
- NIT: skills/ship/cases.md:15: the edited line is now longer than the file's wrap {docs S low}

**Done well:** The *Your own skills' cases* section drops the old guard and the `[review] sensitive` workaround completely. It states the new boundary plainly, including the one way a host can still run the change's code (a path built on `{checkout}`). The AGENTS.md paragraph changes only what stopped being true and points to `_base_tree()` and REFERENCE.md for the detail.

**Read:**
- The change folder's `intent.md` (preview only), the `spec.md` requirements through to its boundaries, and `decisions.md`.
- The diff of `AGENTS.md`, `docs/REFERENCE.md`, `scripts/sdlc.py` and `skills/ship/cases.md`.
- `AGENTS.md`, and the parts of `docs/REFERENCE.md` and `docs/CONTRIBUTING.md` on cases and commands.
- `README.md`, by grep only, which found nothing about cases.
- The `land-check` lines in `plugins/factory/README.md`, which still hold.
- `changed_paths()` and `_fill()` in `scripts/sdlc.py`.

I did not run the gate or any tests.
