DECISION: READY

**Why:** All three intent outcomes have code. The build adds `seed_command()`, which the seed row, the theme group and the nits lines all use. `test_status_names_build_only_where_seed_takes_it` pins it to `cmd_seed()`'s refusals. Round 1 is all PASS (code, docs and behaviour) with a green gate record, and the reviewers found no Critical or High finding. What is left is two NITs and two caveats written in `notes.md`.

**Open items:**
- NIT, code reviewer: `scripts/sdlc.py:8013`. The fix line in the `command` field is a plain sentence, not a runnable command.
- NIT, docs reviewer: `docs/REFERENCE.md:650` has a badly wrapped long line.
- NIT, docs reviewer: `skills/idea/SKILL.md:21` has a rewrapped line longer than the lines around it.

**Decisions to confirm:**
- CONFIRM: D1: The build shows only `/sdlc-factory:build <ids>`, with no "or `/sdlc:intent` by hand" beside it. The intent's Outcome ("names the one command") and Approach support this. The reviewers raised no objection. The person's yes at the landing is enough, since intent is still reachable and documented.
- CONFIRM: D2: The nits line stays `/sdlc:intent pay down the [<theme>] nits` with the factory on, because build takes ids and that line names none. Round 1's code review accepted this. The person's yes at the landing is enough.
- CONFIRM: D3: `status` names build from any checkout, though build's seed path runs only from the main checkout. The command text is the same everywhere and the person runs it where build says. Behaviour review called this a judgment call, not a failure. The person's yes at the landing is enough.

**For the person at ship:**
- Look first at `seed_command()` in `scripts/sdlc.py` (around line 8013). Check what the board shows for the fix-line `command` value.
- Then read the rewording in `skills/{status,idea,bug,triage}/SKILL.md`, README, `docs/REFERENCE.md` and `docs/PROCESS.md`.
- `status --json`'s `command` field keeps its meaning and only its value changes. The intent's *Affected* section names this, so it is already approved.

- IMPACT: patch — `status` and the board now recommend a better command for a seed when the factory is on, and nothing anyone has to do changes.

**Undone items:**
- UNDONE: `seed_command()` copies only the refusals of `cmd_seed()` that hang on the seed itself (a register id, a `#N` `Issue:` line, an ignored `.sdlc/work/`). A seed already held by another lead's draft folder under `.sdlc/reports/seeds/` is still named for build, which refuses it with "build it there"; reading those folders from core would be a new copy of a factory record. → seed: status: don't name build for a seed another lead's draft folder already holds
- UNDONE: A theme's group command takes its ideas only, as it did; build now takes bugs and nits in a group too, so a theme could offer them all as one change. → seed: status: let a theme's group command take its bugs and nits too
