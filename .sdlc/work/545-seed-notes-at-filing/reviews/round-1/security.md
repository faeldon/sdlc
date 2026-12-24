VERDICT: PASS

No Critical or High finding.

## Notes

**Low and Info**

- NIT: plugins/factory/scripts/factory.py:13016: `open-seed` now runs `shutil.copyfile` onto the worktree's `.sdlc/reports/notes.md` without unlinking it first, as the old `unlink` and `move` did. If the base branch ever tracked that path as a symlink, the notes would be written through it to a file outside the worktree. It needs a hostile commit already on the base branch, so it isn't practically exploitable. Fix: `target.unlink(missing_ok=True)` before the copy, which keeps the rerun behaviour. {robustness S med}
- NIT: skills/idea/SKILL.md:159: the notes "may hold what the public entry can't", with nothing said about credentials. They are plain text, and the spec-writer's session reads them later. Fix: add "never a password, token or key" here and in `skills/bug/SKILL.md`. {docs S med}

**Trust boundaries checked**

- **Ids that become paths.** Each filed-notes path is `<id>.md`.
  - Ids from an intent's `idea:` and `fixes:` lines go through `seeds_named()`, which keeps only `ENTRY_ID_RE` matches.
  - Ids from the register and from a seed folder's `entry.md` come from heading patterns that allow only a date and a count.
  - `--notes` is refused for any id the commit doesn't file.
  - I found no way for a crafted intent, title or heading to reach a path outside the notes folder.
- **Private text reaching git.**
  - Core's writes (`inbox-commit --notes`, `take-notes`, `drop`) first make `.sdlc/reports/` ignore itself, then ask `git check-ignore`. That also fails for a tracked file.
  - `open-seed` makes the folder ignore itself but doesn't check for a tracked target, as before this change. The next spec run refuses one through `notes_refusal()`.
  - `inbox-commit` still commits the register alone, by an explicit path.
  - Nothing in the diff sends notes to an issue. The intent, spec and spec-writer texts each say to carry nothing private into a committed file.
- **Deletion.** Notes have no copy in history, so I read each removal.
  - Every removal names its ids; none sweeps the folder.
  - A retirement removes them only after its commit succeeds.
  - Close removes them only for ids the landed intent names that are gone from the committed register, and does nothing when that register can't be read. The drop path doesn't reach this step.
  - `take-notes` and `open-seed` write the destination first, then remove the source.
  - `drop` puts notes back before its stamp, and a failure there refuses the drop.
- **Permissions.** `take-notes` is granted only in `/sdlc:intent`, by a narrow rule. The notes are shown before the yes and written after it.
- **Whose word it is.** The source line in each file, with the spec-writer's changed prompt, keeps a supervisor's own reading from being taken as the person's decision.
- **Dependencies and secrets.** The diff's script changes add no dependency, and I saw no secret in the parts I read.

**What I ran**

- I read `spec.md`, most of `intent.md`, and the diffs of `scripts`, `plugins/factory`, `skills`, `docs` and `AGENTS.md`. I did not read the test files' diff.
- The gate record `build/round-1.gate.md` says PASS, exit 0, scope `round`. The part I read shows no test count.
- `uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_bugs.py tests/test_register_lands.py -k "notes" 2>&1 | tail -15`: 48 passed. Its first try exited 75 for lack of slots.
