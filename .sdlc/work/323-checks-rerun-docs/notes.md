# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] `templates/checks.md`'s note says the landing reruns every check before it commits, through → dropped: the same fault is filed as a bug from the `pre-existing: [correctness]` item
  `factory.py accept` for a factory change. It leaves out that a factory landing skips that run
  for checks the build's `precheck` already passed on the change as it stands, and reruns them
  once the train moves the change. Round 1's reviewers found this as pre-existing. It is outside
  this change's files, and every change's `checks.md` copies the note.

- [x] pre-existing: [correctness] templates/checks.md:4: "The landing reruns every one from the checkout root before it commits (… `factory.py accept` for a factory change)" also leaves out that a factory landing skips the pre-commit run for checks `precheck` already passed, and that it runs them again as stacked. → bug: 2026-12-08-37
- [x] pre-existing: [context] templates/checks.md:4: the note says the landing reruns every check before it commits, including through `factory.py accept` for a factory change. A factory landing doesn't rerun, before the commit, a check that `precheck` already passed on the build as it stands. → dropped: duplicate of the `templates/checks.md` bug filed from the item above
- [x] pre-existing: [context] plugins/factory/skills/land/SKILL.md:146: the "fullest form" of the question says "its undone notes carried or dropped". When a batch has a proposed bug, `land_question()` says "its undone notes carried, filed as bugs or dropped". This also falls short of the intent's outcome that the copy reads as `land_question()` words it, and it is a few words in a line this change already edits. → dropped: fixed in round 2, and the change's land-skill check looks for the new wording
