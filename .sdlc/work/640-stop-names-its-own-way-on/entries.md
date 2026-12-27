# 640-stop-names-its-own-way-on — entries

## [2026-12-28-2] [nit] quote the worktree path in the printed `undo` and way-on commands

Left undone by 640-stop-names-its-own-way-on, filed as a nit when it landed: pre-existing: plugins/factory/scripts/train.py:1030: the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces. Quote it the same way as the nit above.
See .sdlc/work/640-stop-names-its-own-way-on/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: low
Raised by: 640-stop-names-its-own-way-on
