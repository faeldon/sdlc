---
id: 497
slug: clarified-directions
tier: 2
impact: minor
stage: shipped
created: 2026-12-20
opened: 2026-12-20T09:59Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-36
depends_on:
serves: [O3, O6]
origin: self
---

# 497 — The supervisor may word a direction more clearly, for the person to approve

## Problem

A direction to a running change is recorded only in the person's exact words: the build skill's
*Words for a running change* says to write them "as they gave them … never write words they
didn't give, and never add your own reading of them", and `factory.py tell` writes them as
`- [x] R<n> (person, direction): <words>` in `decisions.md`, with a person's-write row in the
records ledger. The only way round it today is the supervisor drafting text and the person
approving it exactly as shown, which the skill never names, so a supervisor reading the rule
strictly asks the person to reword it themselves.

Spoken directions are often loose, and the builder reads them with no context. On 494 this
session, the person's third direction ended "I'm okay with the tighter version. Show me the
entire thing.": it pointed at a rendering the builder never saw, and silently undid the person's
own R2 ("remove the dashes in front of the subheadings"). Only a fourth direction, drafted by the
supervisor and approved by the person, made it buildable. A loose direction costs a builder round
built on a guess, a blocking decision raised to ask what was meant, or a reviewer's finding later.

The person's words: "I think it's okay if you, as the supervisor, clarify the direction, not
necessarily word for word. I will still need to approve it, anyways, so better if it's clearer
before we gave the instructions."

## Outcome

- When the person gives words for a running change, the supervisor may show a clarified text in
  their place: self-contained, naming what it replaces or builds on (an earlier `R<n>`, a
  requirement), and saying what a rendering or example it refers to looks like. The person
  approves it as shown, corrects it, or keeps their own words; nothing is recorded before that.
- A clarified direction is recorded so anyone reading `decisions.md` can tell it apart from the
  person's own words: drafted by the supervisor, approved by the person, with the person's own
  words kept beside it. The builder is told the clarified text, and can read the person's words.
- The same holds for an answer the person gives to a finding or a decision that needs a sentence
  of context, and for the words of an instruction about the queue (`instruct`).
- Every reader of a person's line (the builder's prompt, `read_ledger()`, `DIRECTION_RE`, the
  board, `factory_records.py`'s copies, the landing) reads a clarified line as the person's
  approved direction, and nothing counts it as the agent's write.

## Adds or removes

It loosens one rule (words only as the person gave them) to allow an approved restatement, and
adds a way to record which text was drafted and which was said. Removing the rule outright would
let the supervisor record its own reading as the person's, which is what the rule guards against;
keeping it strict is what costs the rounds above. The approval step already exists in practice
(494's R1 and R4), so the change mostly names it and records it.

## Affected

- **Area:** the factory's supervisor path: the build skill, `tell`, `instruct`, the ledger readers
- **Files & components:** `plugins/factory/skills/build/SKILL.md` (*Words for a running change*,
  *Words about the queue*, the findings and decisions answers), `plugins/factory/scripts/factory.py`
  (`cmd_tell()`, `cmd_instruct()`, `DIRECTION_RE`, `read_ledger()`, the builder's direction
  prompt), `scripts/factory_records.py`'s copies, `scripts/board.py` where it shows directions,
  `plugins/factory/prompts/orienting.md` (*Recording instructions*), the factory README
- **Downstream:** the builder, which reads directions; the approver and the landing, which show
  them; the retrospective's autonomy counts, which tell the person's writes from an agent's
- **Contracts:** "Nothing public names the agent" is untouched (the ledger is a change's own
  record); the records ledger's person's-write row (`_write_row()`, `person_chain()`,
  `session_edits()`) must still read a clarified write as the person's; the pinned copies of
  ledger parsing in `factory_records.py`

## Constraints

- Nothing is recorded before the person approves the exact text shown; a dismissed or empty
  answer records nothing.
- The person's words still never go on a command line: both texts reach `tell` and `instruct`
  through files, as today.
- A clarified line never loses which text the person said and which the supervisor drafted, and
  the person's own words are kept, not only the clarified text.
- Existing `(person, direction)` lines, and every reader of them, keep working unchanged.
- No agent may clarify or record a direction: `tell` and `instruct` stay refused inside an agent's
  session.

## Open questions

- ~~Where do the person's own words live beside a clarified line?~~ Resolved: on an indented
  `  - CLARIFIED FROM: <their words>` line under it, which no ledger reader matches (spec R1, R5).
- ~~Does the supervisor offer a clarification every time?~~ Resolved: only when the words lean on
  what the builder can't see; otherwise they are recorded as given (spec R10).
- ~~Do answers to blocking decisions get the same clarified form?~~ Resolved: yes, typed answers
  only, never one the script matches by its words (spec R2, R10).
- ~~Does `instruct` keep the person's words as `words`?~~ Resolved: the approved text is `words`,
  the person's words go in an optional `clarified_from` key (spec R6, R7).
