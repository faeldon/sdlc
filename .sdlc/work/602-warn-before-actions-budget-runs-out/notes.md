# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: plugins/factory/scripts/factory.py:14609: `_spike_drop_branch()` still takes `state['base']` from `state.json` and passes it to `git log` as `f"{state['base']}..{branch}"`. If someone edits a `base` to begin with `-`, for example `--output=<path>`, git reads it as an option and writes a file. R17 is guarding against exactly that kind of `state.json` edit, but this change doesn't touch the base. Fix: check `base` against a full hex object id before using it, or put `--end-of-options` before the range. → seed: 2026-12-26-49
