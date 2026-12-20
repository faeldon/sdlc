# 494 — Plan

> Tier 1, written because the Approach reaches across the factory, core, the board and three docs.

## Files to change

- `plugins/factory/scripts/factory.py`: `INSTRUCTION_NAME_FILE` beside `INSTRUCTION_CHECK_FILE`;
  `read_instructions()` takes an optional `name` (text or null) on a `line` or `set` row, and a
  `set` row holding only a `name` sets something; `instruction_state()` folds `name` like `check`;
  `open_instructions()` keys gain `name`; `cmd_instruct()` and `cmd_instruct_set()` read the name
  file through `_instruction_text()`, store it, and remove it with `_remove_read()`; `--set`'s
  "nothing to set" names the name file too. The ledger's comment block says so.
- `scripts/factory_records.py`: the same edit to its pinned copies (`read_instructions()`,
  `instruction_state()`).
- `scripts/sdlc.py`: `instructions()` keys gain `name`; `instruction_line()` leads with the name
  when there is one, the words then indented beneath, every line of them.
- `scripts/board.html`: `instructionsBand()` becomes a panel, `#instructions` moved above the
  Machine strip (`#gate-queue`), class `focus-panel`, its own colours from the page's variables;
  headed `Focus priorities · N`; each line a `details` row, summary id, `#rank`, name (or words,
  one line, ellipsed); body the words, what it names, an old line's condition and pointers, stale,
  and how to check. All by `h()`.
- `tests/test_board.py::test_the_bands_keep_their_place`: the new order.
- `plugins/factory/prompts/orienting.md`: **Focus priorities**, its example leading with names;
  *How to check* / *Recording instructions* mention the name.
- `plugins/factory/skills/build/SKILL.md` *Words about the queue*: draft a name, show it, `Write`
  it to `.sdlc/reports/instruction-name.md`; `--set` gives a new name the same way.
- `plugins/factory/README.md`, `docs/REFERENCE.md`, `scripts/board.py`'s docstring: the name file,
  the `name` field, the panel.

Reuse: `_instruction_text()`, `_remove_read()`, `append_instruction()`, the board's `h()` and
`_run_cards()` in the tests.

## Work order

1. **The ledger's name** (factory.py + factory_records.py together): `instruct` and `--set` store
   it, the readers fold it. Tests in `tests/test_supervisor.py`; the pin's texts in
   `tests/test_modules.py` gain name rows.
2. **status**: `name` in `--json`, the text line leads with it (`tests/test_status.py`).
3. **The board's panel** (`tests/test_board.py`, run under node via `_run_cards()`).
4. **The words**: orienting.md, build SKILL.md, README, REFERENCE, board.py docstring.

## Tests

- `test_instruct_keeps_the_name_as_given` (supervisor): `instruct` reads, stores and removes the
  name file; none → `name: null`.
- `test_set_gives_a_line_a_new_name` (supervisor): `--set` with the name file alone appends a
  `set` row with `name`, the latest wins, the file removed.
- `test_an_old_line_reads_with_no_name` (supervisor): a pre-494 row reads `name: null`; a
  wrongly typed `name` is a problem.
- the pin texts (modules): name rows, good and wrongly typed.
- `test_status_leads_with_the_name` (status): JSON `name`; the text line leads with it.
- `test_the_focus_panel_rows` (board): heading, one `details` per line, summary id/rank/name or
  words, body words/names/check.

## Rollback

The ledger is in the git common dir, outside git's undo. After a revert, an older reader ignores
a `name` on a `line` row or beside a rank or check, but reports a `set` row that holds only a
`name` as a problem row (`not a line, close or set row`), skipped, the line still read. Nothing
needs undoing; a person who minds the problem line can leave it, since the ledger is append-only.

## Round 2: the person's directions (R1 to R4)

`orienting.md`'s *The update* rewritten to their layout: bold capitals section lines with `---`
between them, no checkboxes; Focus priorities one line per ranked instruction (name, rank,
progress) and one small "counts read" line in place of `(counted)` (*Counted and read* too);
Where things stand as two bold-bulleted groups, In progress and Blocked, items nested, no blank
line between; Next for you numbered, sub-steps 2.1, each leading with its command in code; the
example marked as one possible rendering. A third `checks.md` section proves it.

## Acceptance checks

The two prose edits (orienting.md's **Focus priorities**, the build skill's name file) are proved
by `checks.md`, not the suite.
