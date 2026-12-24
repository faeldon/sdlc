# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] Three more places say ship takes a seed's or a bug's entry out of the register, when close → seed: 2026-12-25-2
  does, in its `Close` commit: `guide/process.md` (*Seeds*, "`sdlc.py ship` deletes the entry its
  `idea:` names"), `templates/inbox.md` ("that change's commit deletes the entry") and
  `skills/idea/SKILL.md` with the refusals `inbox-commit` prints ("its change removes it at ship").
  R23 names three files and none of these; the guide needs `sdlc.py record`, and `templates/` is
  `[review] irreversible`.
- [x] `skills/idea/SKILL.md` Step 4 still names a retag in its preview ("for a retag, the heading and → nit: 2026-12-25-3
  lines as they become"), though only `/sdlc:bug` retags: the words can go.

- [x] pre-existing: docs/REFERENCE.md:1230: it says ship deletes each nit taken in, but close does that in the `Close` commit. → nit: 2026-12-25-4
- [x] pre-existing: [context] docs/REFERENCE.md:1230: it says a change's `idea:` seeds and taken-in nits are deleted by ship ("and ship deletes each"). Close deletes them, in the `Close` commit. `notes.md`'s unticked line lists other places with the same error but not this one. → dropped: the same line and fault as the item above; its nit covers it.
