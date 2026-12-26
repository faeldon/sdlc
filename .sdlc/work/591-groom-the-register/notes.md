# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: scripts/sdlc.py:832: `_resolve_trunk()` accepts any `git.base` string, so an option-shaped value (for example `--output=<file>` on `git log`/`git diff`) reaches every git call that passes `trunk` positionally. Refuse a base that `git check-ref-format --branch` rejects, or that starts with `-`, as a config problem. → seed: 2026-12-26-48
