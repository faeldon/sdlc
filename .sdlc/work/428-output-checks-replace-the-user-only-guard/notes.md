# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [context] docs/REFERENCE.md:~550: the added sentence "No hook runs before a shell call; *Output checks*, below, say why" is loose. The section below explains why checks replace a hook only by implication. This is wording from this change, not a false statement, so I raised no CHANGE. → nit: 2026-12-18-2
