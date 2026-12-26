DECISION: READY

**Why:** Both reviewers returned PASS with no CHANGE lines, and the round-1 gate is green. The wording now says close retires the entry, in the guide, template, idea skill, refusals and the `docs/REFERENCE.md` sentence. The prompts carry the extended gate clause. `docs/REFERENCE.md` wasn't in the intent, but `plan.md` records the edit, and it matches the new refusal text. There is no `decisions.md`, so there are no open defaults or blocking decisions.

**Open items:** none.

**Decisions to confirm:** none.

- SHOWN: The docs reviewer didn't read the other reviewer prompts, the arbiter, `skills/idea/SKILL.md` or `.sdlc/setup.json`. The code reviewer's and builder's reports cover them, and `checks.md` checks that the clause is in every prompt. — That is the part of the change whose coverage rests on the builder's checks and the code review.
- SHOWN: The docs nit on `docs/REFERENCE.md:1199` says the sentence is long and could be split. It was weighed low value and left as it is. — It is wording only and is not filed.

**For the person at ship:**
- Look first at the two refusal strings in `scripts/sdlc.py`'s `cmd_inbox_commit()` and the strings in `tests/test_bugs.py` that pin them.
- Then look at `templates/inbox.md`, the only path in `[review] irreversible`.
- No published interface is touched. The refusal text is a message, not a contract.

- IMPACT: none — only wording changed (docs, refusal messages, prompt clauses). No behaviour, config key or template heading the script reads has changed.

- RECOVER: templates/inbox.md: fix forward: `git revert` the change's commit, which restores the old note in the template. A host's copy of the register is never rewritten from the template, so the revert only changes new registers. Hosts that already have a register keep whatever note they have.

There is no `notes.md` in the change folder, so there are no `- UNDONE:` items to dispose of.
