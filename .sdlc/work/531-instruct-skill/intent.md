---
id: 531
slug: instruct-skill
tier: 2
impact: minor
stage: shipped
created: 2026-12-22
opened: 2026-12-22T12:57Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-27
depends_on:
serves: [O6]
origin: self
---

# 531 — An instruct skill records the person's queue instructions behind one question

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The person's instructions about the factory's queue (*land 527 alone first*, *hold 530 until we've
read 527's design*) are kept in the supervisor ledger in the git common dir by `factory.py
instruct` (`cmd_instruct()`, `cmd_instruct_set()`, `--close`). Nothing a person can type reaches
it. The only way in is to say the words to a supervisor session that has read the build skill's
side file `plugins/factory/skills/build/words.md`, whose *Words about the queue* section tells it
how to record them. On 2026-12-22 the person had to ask "how do I give instruction in sdlc, is that
a skill?": nothing in the `/` menu says instructions exist.

The supervisor also drafts two parts of each line itself: the short name the board and the update
show in place of the words, and the how-to-check words that later decide how the line is judged.
`words.md` has it show them and write them "as shown", with no question asked. So the part of the
record that says when an instruction is met is the supervisor's wording, recorded on the person's
silence.

Where the lines are shown disagrees on their name. `/sdlc:status` lists them under *Your
instructions*. The board titles the same list *Focus priorities* (`instructionsBand()` in
`scripts/board.html`), though it holds standing instructions with no rank as well as ranked ones,
so it reads as though only the ranked lines are there.

## Outcome

- `/sdlc-factory:instruct <words>` records a queue instruction. It drafts the line's short name,
  its how-to-check words, its rank when the person gave one, and the change numbers and seed ids it
  names, then asks one question whose preview is the line exactly as it will be recorded. Only a
  yes writes it, through `factory.py instruct` as today. `edit it` changes any part and asks again.
- The same skill re-ranks or unranks a line, renames it, gives it new how-to-check words, and
  closes it, each behind its own yes, through `instruct --set` and `instruct --close`.
  `/sdlc-factory:instruct` with no words lists the open lines and writes nothing.
- An instruction that needs a hold or a direction still has it recorded first, through `hold` or
  `tell`, as today: the skill names that step and never takes another route to it.
- The rules for recording an instruction live in the skill alone. `words.md`'s *Words about the
  queue* points to it, so words said to a supervisor follow the same rules and ask the same
  question, and an instruction is never recorded with name or check words the person hasn't seen
  and said yes to.
- The board's instructions panel is titled *Your instructions*, the name `status` gives the list.
- **Moves O6:** the person sets the factory's priorities from a command they can find, and every
  part of an instruction that later decides a pick or a check is one they approved.

## Adds or removes

It adds one writing skill to the factory, with one WAIT, and moves the recording rules out of
`words.md` into it, so the rules stay in one place rather than two. Nothing in `factory.py`'s
ledger changes: `instruct`, `--set`, `--close` and `--list` already do every write. The board's
change is one title. No removal underneath would do it instead: the gap is that there is no
command for the person to run, and no question before the drafted parts are recorded.

## Affected

- **Area:** the factory plugin's skills, and the board's page.
- **Files & components:** a new `plugins/factory/skills/instruct/SKILL.md`;
  `plugins/factory/skills/build/words.md` (*Words about the queue*) and `build/SKILL.md`, which
  name it; `scripts/board.html` (`instructionsBand()`'s heading); `plugins/factory/README.md`
  (*Your instructions about the queue*), `AGENTS.md` and `docs/FEATURES.md`, which list the
  factory's writing skills and the board's panel; `plugins/factory/prompts/orienting.md` where it
  says how instructions are kept; `tests/test_skills.py`, which lists every skill that writes.
- **Downstream:** the person, who gets a command and a question; the supervisor session, which
  follows the skill's rules when it is told an instruction in plain words; the board and `status`,
  which read the same ledger, unchanged.
- **Contracts:** a new skill's WAIT, which the process doc makes always Tier 2; skills that write
  have exactly one WAIT heading, asked in a dialog with its preview (`tests/test_skills.py`); the
  skill's bash runs `factory.py` literally as `uv run --quiet --script
  "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py`, each command with its own `Bash(...)` rule; and
  `instruct` stays refused inside an agent's session, as `tell` is.

## Constraints

- The ledger's format and `factory.py instruct`'s refusals don't change: lines already recorded
  read as before, on the board, in `status` and in `instruct --list`.
- The person's words go on no command line, only their files under `.sdlc/reports/`, as now.
- Plain words to the supervisor keep working: the skill is a way in, never the only one.
- The ledger records and never acts: nothing in the skill holds, starts or stops a run but
  through `hold` and `tell`.

## Open questions

- ~~Does a re-rank or a close, which change no words, need a question of its own, or is the
  person's typed command enough consent for those two?~~ Resolved: each gets its own question
  (spec R5).
- ~~When the supervisor is told an instruction in plain words mid-conversation, does it ask the
  skill's question in place, or point the person to `/sdlc-factory:instruct`?~~ Resolved: it asks
  in place, reading the skill and following it (spec R10, Design *Plain words*).
- ~~Should *Your instructions* on the board still mark the ranked lines apart from the standing
  ones, as the update's FOCUS PRIORITIES does?~~ Resolved: it already does, each ranked row
  showing its `#<rank>` and coming first; only the title changes (spec R12).
