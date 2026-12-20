---
id: 494
slug: instruction-names-and-panel
tier: 1
impact: minor
stage: shipped
created: 2026-12-20
opened: 2026-12-20T09:09Z
updated: 2026-12-20
shipped: 2026-12-20
idea: 2026-12-20-33
depends_on:
serves: [O3]
origin: self
---

# 494 — The person's instructions get a short name, a panel of their own, and "Focus priorities"

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The board shows the person's open instructions as one run-on line in the queue strip
(`instructionsBand()` in `scripts/board.html`). The id, the rank, the person's whole words, the ids
the instruction names and its conditions all sit on that line in the strip's muted colour. One
instruction already wraps across two lines, and nothing sets it apart as the current focus. The
person's words are exact but long ("Okay, as a standing instruction, can you start building some of
the newer milestone goals. Until we complete them."), and there is nothing shorter to show in their
place. `status`'s *Your instructions* section and the supervisor's update show the same long words.
The update's first part is headed just "Focus" (`plugins/factory/prompts/orienting.md`, *The
update*), and the person asked for "Focus priorities".

## Outcome

- Each instruction can carry a short descriptive name that fits on one line (S1: "Build the newer
  milestones"). The person's exact words stay in the ledger as they are.
  - The supervisor drafts the name when it records an instruction, shows it beside the words as it
    shows the how-to-check words, and records it only as shown.
  - `instruct` reads the name from its own file beside `instruction.md` and stores it on the line
    row. `instruct --set` gives a line a new name the same way, the latest winning, as it does a
    rank or a check, so S1 can be named now.
  - A line with no name (every line written before this change) still reads, and shows its words as
    before.
- The board shows the open instructions in a panel of their own above the queue strip, coloured
  apart from it, headed as the focus. Each line is one row: its id, its rank, and its name (or its
  words when it has none). The person's words, what it names and its how-to-check words show when
  the row is opened. Every node is still built by `h()`.
- `status --json`'s `instructions` gives each line's `name` (null with none). `status`'s
  *Your instructions* lines lead with the name when there is one.
- `orienting.md`'s update calls its first part **Focus priorities**, and each item there leads with
  the instruction's name. The build skill's *Words about the queue* says the supervisor drafts the
  name, shows it, and writes it to the name file.
- Old ledger rows read exactly as they do today. `test_modules.py`'s pins on core's copy of the
  ledger reader still hold, with the copy taking the name too.

- **Moves O3:** the person reads where their focus stands at a glance, on the board and in the
  update, without asking the supervisor to restate it.

## Adds or removes

It adds one optional field to an instruction line, a file for it, a `name` in `status`'s JSON, and
a panel in place of the instructions' part of the queue strip. It also renames one heading.
Shortening the person's words in place would lose what they actually said, which the ledger exists
to keep, so the name is added beside them.

## Affected

- **Area:** the supervisor ledger, `status`, the board, the supervisor's prompt and the build skill.
- **Files & components:** `plugins/factory/scripts/factory.py` (`cmd_instruct()`,
  `cmd_instruct_set()`, a name file beside `INSTRUCTION_CHECK_FILE`, `read_instructions()` and
  `instruction_state()`); `scripts/factory_records.py`'s pinned copies of them; `scripts/sdlc.py`
  (`instructions()`, `status`'s *Your instructions*); `scripts/board.html` (`instructionsBand()`
  and its CSS); `plugins/factory/prompts/orienting.md`;
  `plugins/factory/skills/build/SKILL.md`'s *Words about the queue*; the factory README and
  `docs/REFERENCE.md` where they describe `instruct` and the board's instructions; the tests that
  cover each.
- **Downstream:** the person reading the board and the update, and `status --json`'s readers. The
  new key is additive, and a line without it reads as before.
- **Contracts:** the board builds every node with `textContent`, through `h()`; core's copies of
  the factory's ledger parsing are pinned (`tests/test_modules.py`); `instruct` never takes the
  person's words on a command line, and the name comes through a file in the same way.

## Constraints

- The ledger stays append-only. A name is a field on a `line` row or a `set` row, never a
  rewrite.
- `instruct` still refuses inside an agent's session, as it does now.
- The board stays read-only, and the panel changes nothing it reads.

## Open questions

- Is the name required for a new instruction, or optional, with the words shown where it's
  missing? The lean is optional, so `instruct` never refuses a line for lacking one.

## Approach

Add an `INSTRUCTION_NAME_FILE` (`.sdlc/reports/instruction-name.md`) beside the check file.
`cmd_instruct()` and `cmd_instruct_set()` read it as they read the check, store it as `name` on the
row, and remove the file once read. `instruction_state()` folds a `set` row's `name` like its
`check`. Move core's pinned copies in `scripts/factory_records.py` in the same edit, so the pin
test passes, then give `sdlc.py`'s `instructions()` the `name` field.

On the board, replace the instructions' part of `instructionsBand()` with a panel element of its
own, in a colour set apart from the queue strip and using the page's existing colour variables. Each
line is a `details` row whose summary is id, rank and name (or words), and whose body holds the
words, names and check. Lead `status`'s text lines with the name.

Rename **Focus** to **Focus priorities** in `orienting.md`, examples included, and add the name to
the build skill's *Words about the queue* steps. Then update the factory README and REFERENCE
wherever they describe `instruct`'s files or the board's instructions.
