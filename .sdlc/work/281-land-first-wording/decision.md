DECISION: READY

**Why:** All three reviewers returned PASS in round 1. Every place the intent names now points a factory change at `/sdlc-factory:land` first, and `/sdlc:ship` only for a change land refuses. The new test pins that, and the gate record is green. `ready`'s command name and output are unchanged. The only findings are low NITs, and the unticked items in `notes.md` are out of the intent's scope.

**Open items**
- NIT (code reviewer): `tests/test_skills.py:2646` cuts the README bullet with `.split(" - **")[0]`, which is brittle but fails loudly.
- NIT (code reviewer): `plugins/factory/skills/decide/SKILL.md` near line 155 keeps a `/sdlc:ship NNN` pointer for hand rework, which is accurate.
- NIT (docs reviewer): `README.md:171` has a short line left after the reflow.

**Decisions to confirm**
- None. The change folder has no `decisions.md`, so no default or blocking decision is open.

**For the person at ship**
- Look first at the `description` in `plugins/factory/skills/build/SKILL.md` and the new test `test_no_factory_hand_off_says_ready_to_ship` in `tests/test_skills.py`.
- No published interface is touched. `ready`'s help text and docstring changed, but its name and output did not.

- IMPACT: patch — the factory's docs, skill text and `ready`'s help text now point at land first, and nothing anyone receives behaves differently.

**Each undone item's disposition**
- UNDONE: The factory's agent prompts (`agents/builder.md`, `approver.md`, `arbiter.md`, the reviewers) still say a person reads their work "at `/sdlc:ship`", where for most factory changes it is `/sdlc-factory:land`'s question. Not a hand-off, so left out of 281. → seed: Agent prompts say "at /sdlc:ship" where a factory change meets land's question
- UNDONE: The root README's "have the factory build a change and ship it yourself" paragraph, under *Factory and manual*, offers shipping a factory change by hand as a choice, beside 281's "only a change land refuses". Left as is: it describes mixing the two ways, not the factory's hand-off. → dropped: it describes mixing manual and factory ways, not the factory's hand-off, so it is accurate as written.
