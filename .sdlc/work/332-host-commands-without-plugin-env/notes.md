# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [correctness] scripts/closing.py:791: the scripts' own git calls (this commit loop, ship's commit, `rebase --continue`, the push) still inherit the plugin's environment. A host's git hook that calls a bare `python` therefore still gets the plugin's interpreter. The spec's R4 covers only `_sh(...)` children, so this is for a later change: give the git calls that fire hooks `host_env()`. → bug: 2026-12-11-2
