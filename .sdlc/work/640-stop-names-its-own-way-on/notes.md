# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: plugins/factory/scripts/train.py:1030: the `undo` text `git -C {tree} reset --keep {head}` doesn't quote the worktree path either, so a pasted command breaks when the path contains spaces. Quote it the same way as the nit above. → nit: 2026-12-28-2
