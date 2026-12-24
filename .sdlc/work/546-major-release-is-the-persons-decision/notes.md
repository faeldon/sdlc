# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [context] docs/REFERENCE.md:1027: it says `sdlc.py ship` deletes a fixed bug's register entry with the fix. Ship edits nothing in the register and only reports "close retires bug …"; `/sdlc:close` deletes the entry in the `Close` commit, as REFERENCE.md:976-982 already says. The edit is to replace "`sdlc.py ship` deletes it with the fix, and `/sdlc:close` writes" with "`/sdlc:close` deletes it in the `Close` commit and writes". → nit: 2026-12-24-11
