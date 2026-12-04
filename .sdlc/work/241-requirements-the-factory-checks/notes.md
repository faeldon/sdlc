# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: plugins/factory/scripts/factory.py:1107: the run never checks the builder's own edits under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's `→ decided:` answer itself. Snapshotting the hashes of `decisions.md` and `spec.md` before each agent run, and treating an agent's change to either as a stop, would close it. → seed: 2026-12-04-5
