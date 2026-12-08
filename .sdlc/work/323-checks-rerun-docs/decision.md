DECISION: READY

**Why**

All the outcomes in the intent are in the files, and the change is only docs, one docstring and the setup record. All three round 2 reviewers returned `VERDICT: PASS`, and both rerun sentences follow your D1 answer ("qualify both"). The round gate is green at round scope; the full `./check.sh` the intent asks for has no record here, so it rests on the landing's gate.

**Open items**

- No `CHANGE` is unresolved.
- Minor, not in `notes.md` (code reviewer, round 2; recorded as F11 in `findings.md`): `guide/process.md:294` says the checks run again once the train moves the change "onto those landing ahead of it". That is narrower than the code, which also reruns them when only the base branch moved.

**Decisions to confirm**

None. D1 is ticked with your answer, and there are no open defaults.

**For the person at ship**

- Look first at `guide/process.md:292-295`, which every host reads, including the F11 phrase above.
- The guide's checks block is host-facing. You approved the edit in the intent's Affected and Approach sections, and its qualified wording in D1.
- The land skill's fullest question is also covered by the intent's Approach. The added "filed as bugs" wording falls under its Outcome that the copy reads as `land_question()` words it.
- The skill's copy still omits the script's ", not counting an unread scope's unknown cap" variant. The behaviour reviewer noted that the intent doesn't ask for it.

**Release impact**

- IMPACT: patch — the process guide, feature map, land skill and one docstring now describe existing behaviour correctly, and no behaviour changes.

**Undone items**

The first three items are the same fault in `templates/checks.md`, so it is filed once. The fourth is already fixed.

- UNDONE: `templates/checks.md`'s note says the landing reruns every check before it commits, through `factory.py accept` for a factory change. It leaves out that a factory landing skips that run for checks the build's `precheck` already passed on the change as it stands, and reruns them once the train moves the change. Round 1's reviewers found this as pre-existing. It is outside this change's files, and every change's `checks.md` copies the note. → dropped: the same fault is filed as a bug from the `pre-existing: [correctness]` item
- UNDONE: pre-existing: [correctness] templates/checks.md:4: "The landing reruns every one from the checkout root before it commits (… `factory.py accept` for a factory change)" also leaves out that a factory landing skips the pre-commit run for checks `precheck` already passed, and that it runs them again as stacked. → bug: low: templates/checks.md: The checks.md note doesn't say when a factory landing reruns the checks
- UNDONE: pre-existing: [context] templates/checks.md:4: the note says the landing reruns every check before it commits, including through `factory.py accept` for a factory change. A factory landing doesn't rerun, before the commit, a check that `precheck` already passed on the build as it stands. → dropped: duplicate of the `templates/checks.md` bug filed from the item above
- UNDONE: pre-existing: [context] plugins/factory/skills/land/SKILL.md:146: the "fullest form" of the question says "its undone notes carried or dropped". When a batch has a proposed bug, `land_question()` says "its undone notes carried, filed as bugs or dropped". This also falls short of the intent's outcome that the copy reads as `land_question()` words it, and it is a few words in a line this change already edits. → dropped: fixed in round 2, and the change's land-skill check looks for the new wording
