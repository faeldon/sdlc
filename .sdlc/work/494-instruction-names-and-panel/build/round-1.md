I've built 494, and the work is uncommitted in its worktree. Instructions can now carry a short name, `status` and the board show it, and the board's instructions sit in a *Focus priorities* panel of their own. The 7 named board, status and pin tests, the whole of `test_supervisor.py` and `test_status.py`, and the docs-reading suites pass. I didn't run the full gate; the script's gate runs it next.

## Slices

`plan.md` is written. Its rollback note now says what an older reader does with a `set` row that holds only a name: it skips that row as a problem and still reads the line.

1. **The ledger's name** (`factory.py`, with core's pinned copies in `factory_records.py`):
   - A new file, `.sdlc/reports/instruction-name.md`, holds the name. `instruct` reads it, stores it as `name` on the line, and removes the file.
   - `instruct --set` gives a line a new name the same way, and the latest one wins.
   - A `name` that isn't text or empty is reported as a problem row. A line with no name reads `name: null`.
   - `--list` and `instruct`'s output now include `name`.
2. **status**: `status --json` gives each line's `name`. In *Your instructions*, a named line leads with its name, and every line of the person's words goes indented beneath it. A line with no name prints as before.
3. **The board**:
   - The panel's `id="instructions"` sits under the autopilot band and above the Machine strip. It is headed `Focus priorities · N` and uses the page's own colours (`--ready-bg` behind it, an `--accent` left border).
   - Each line is one `details` row. Its summary is the id, the rank when ranked, and the name (or the words, cut to one line).
   - Opened, a row shows the person's words, what it names, an old line's condition, pointers and stale mark, and how to check.
   - Every node is still built by `h()`, and the old `.queue-strip` styles are gone.
4. **The words**:
   - `orienting.md`: **Focus priorities**, items led by their names, and the supervisor drafts, shows and records a name.
   - The build skill's *Words about the queue*: draft the name, show it, write it to the name file. `--set` takes a new name the same way, and the supervisor says back the `name` that `instruct` reports.
   - The factory README, `docs/REFERENCE.md` and `board.py`'s docstring describe the name file, the `name` field and the panel.

## Tests

New:
- `test_instruct_keeps_the_name_as_given`
- `test_set_gives_a_line_a_new_name`
- `test_a_line_with_no_name_reads_as_before`
- `test_status_leads_with_the_name`
- `test_the_focus_panel_shows_a_row_a_line`, which runs the panel code under node
- a ledger text with names in `INSTRUCTION_TEXTS`, so the pin test also compares core's copy on names

Updated:
- `test_the_bands_keep_their_place` checks the new order and the panel's colour.
- `test_list_prints_open_lines_and_writes_nothing` adds `name` to the expected keys.

Two acceptance checks in `checks.md` cover the prose edits: the **Focus priorities** heading, and the build skill's name-file step.

**Each test proved it can fail.** I broke the code with an edit, saw the test go red on its assertion, put the code back and reran it green:
- **`instruct` stores the name:** storing `"name": None` instead of the name sent `test_instruct_keeps_the_name_as_given` red (`None == 'Land 288 alone'`).
- **`--set` gives a name:** dropping the name from what `--set` records sent `test_set_gives_a_line_a_new_name` red, refused with "nothing to set".
- **A later name wins, and core's copy matches:** taking `name` out of `instruction_state()`'s fold sent `test_set_gives_a_line_a_new_name` and `test_the_instruction_readers_are_the_factorys` red.
- **A bad `name` is a problem row:** dropping `name` from the type check sent `test_a_line_with_no_name_reads_as_before` red, because the bad row was kept.
- **status leads with the name:** going back to the words in `instruction_line()` sent `test_status_leads_with_the_name` red, because the named line was missing.
- **The panel shows the name:** a summary showing `i.words` sent `test_the_focus_panel_shows_a_row_a_line` red.
- **The panel sits above the Machine strip:** moving it back below sent `test_the_bands_keep_their_place` red on the order.
- **The two prose edits:** the `checks.md` checks prove these, so I didn't break them.

**Runs:** the 7 named board, status and pin tests with both whole files, 60 passed. `test_skills.py`, `test_prompts.py`, `test_feature_map.py` and `test_nothing_local.py`, 698 passed. An earlier run of six test files, taken before the docs edits, gave 1466 passed and 68 skipped. ruff passes on `scripts`, `plugins/factory/scripts` and `tests`.

**Docs that restate the lists:** I searched for the old key lists, "band", `queue-strip` and the old **Focus.** heading. Every remaining place is brought in line, and the negated search finds nothing left.

`notes.md` has one open line: `instruct --hook` still prints each line's words rather than its name, which the intent didn't cover.

- DECISION: [default: spec] Put the *Focus priorities* panel above the Machine strip, right under the autopilot band? Going ahead with that unless told otherwise.
  - OPTION: above the Machine strip — reads first as the focus; the order test changes
  - OPTION: where the instructions were, below the Machine strip — keeps the old order; the focus reads after the machine's state
  - WHY: the intent says "above the queue strip". The instructions' own strip is the thing being replaced, so the strip it means must be the Machine strip.
- DECISION: [default: spec] Keep the name optional, so `instruct` never refuses a line for lacking one, and a line with none shows its words? Going ahead with optional.
  - OPTION: optional — old lines and an unnamed new one read as before; some rows show long words
  - OPTION: required for a new line — every new row fits on one line; `instruct` gains a refusal
  - WHY: the intent's open question leans optional, and old lines have no name anyway.
- DECISION: [default: spec] List the unranked (standing) instructions in the panel too, under the *Focus priorities* heading, after the ranked ones? Going ahead with every open line.
  - OPTION: every open line — nothing the board showed before goes missing; the heading is loose for the standing ones
  - OPTION: ranked lines only — the heading is exact; the standing ones leave the board
  - WHY: the intent says the panel shows "the open instructions", and today's board shows them all.
- PERSON: look at the board's *Focus priorities* panel with an open instruction, in the light and the dark theme, and confirm it reads as set apart from the Machine strip, the maintainer
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py::test_the_instruction_readers_are_the_factorys tests/test_board.py::test_the_focus_panel_shows_a_row_a_line tests/test_board.py::test_the_bands_keep_their_place tests/test_board.py::test_the_state_lists_the_persons_open_instructions tests/test_board.py::test_the_state_lists_ranked_instructions_first
$ uv run --group dev pytest -q -n 2 tests/test_skills.py tests/test_prompts.py tests/test_feature_map.py tests/test_nothing_local.py
$ uv run --group dev ruff check scripts plugins/factory/scripts tests && uv run --group dev ruff format --check scripts plugins/factory/scripts tests
$ grep -q '^\*\*Focus priorities\.\*\*' plugins/factory/prompts/orienting.md && grep -qx 'Focus priorities' plugins/factory/prompts/orienting.md && ! grep -q '^\*\*Focus\.\*\*' plugins/factory/prompts/orienting.md
$ grep -qF '.sdlc/reports/instruction-name.md' plugins/factory/skills/build/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'Draft a short name too'
$ ! git grep -n "queue-strip\|your instructions:\|board in a band\|\*\*Focus\.\*\*" -- docs README.md plugins scripts tests
```

I rewrote the supervisor's update in `plugins/factory/prompts/orienting.md` to your R1–R4. The prompt, skill and no-local-names tests pass (685), and all three checks in `checks.md` pass on this tree. I didn't run the full suite; the gate runs it on this round.

## What the update is now

- **Layout:** each part opens with a bold line in capitals (**FOCUS PRIORITIES**, **WHERE THINGS STAND**, **NEXT FOR YOU**), with a `---` rule between parts. There are no `###` headings and no checkboxes, and each part's content fits what's being reported: a change, a seed, a task or a step. The capitals and the `---` rule were my choice of the separators R1 suggested; they match the layout you set earlier in the session.
- **Focus priorities:** one line per ranked instruction: its id, its short name (or its words if it has none), its rank, then how far along it is. That's a count or a percentage where the parts can be counted (`3 of 8 landed, 38%`), or a short description where they can't. The per-item `(counted)` is gone; one small line under the part says when the counts were read and what was read elsewhere. The *Counted and read* section says the same.
- **Where things stand:** only two groups, **In progress** and **Blocked**. Each is a dashed bullet with a bold label, its items nested under it, and no blank line between the groups (R4 over R2).
  - A landing goes under In progress, and its item says so.
  - Anything that needs you, is waiting or has stalled goes under Blocked, with the blocker named first.
  - Each item says what it is, which focus item it serves (or none), and where it is or what it waits on.
  - A group with no items is left out.
- **Next for you:** numbered 1, 2, 3, so you can say "do 2", with sub-steps indented as 2.1, 2.2. Each step leads with its exact command or answer in code, then a few words of why, and `!` still marks a command only you can run.
- **Example and the one-line case:** the example is labelled "one possible rendering, not a template", and "nothing changed" is still one line. The *Claude Code's own features* section no longer says checkboxes render *Next for you*.

## Records

- `checks.md`: the Focus priorities check now looks for the **FOCUS PRIORITIES** line. A new third section checks R1–R4: no checkboxes, no `(counted)`, the `---` rule, the two bold groups, a `2.1.` sub-step, and the numbered-list rule.
- `plan.md`: a new section records this round.
- `notes.md`: unchanged.

I raised no new decisions.

- BUILT: R1: the update's three parts rewritten as directed, with no checkboxes, one "counts read" line in place of `(counted)`, a numbered Next for you with 2.1 sub-steps, and the example labelled as one possible rendering
- BUILT: R2: less white space, with bold lines in capitals and a `---` rule in place of `###` headings
- BUILT: R3: Where things stand cut to In progress (landings included) and Blocked (needs you, waiting, stalled), with no blank line between them
- BUILT: R4: each group a dashed bullet with a bold label and its items nested under it
- UNTESTABLE: none

## Evidence

```
$ grep -q '^\*\*Focus priorities\.\*\*' plugins/factory/prompts/orienting.md && grep -qx '\*\*FOCUS PRIORITIES\*\*' plugins/factory/prompts/orienting.md && ! grep -q '^\*\*Focus\.\*\*' plugins/factory/prompts/orienting.md
$ f=plugins/factory/prompts/orienting.md && ! grep -qF -- '- [ ]' "$f" && ! grep -qF -- '- [x]' "$f" && ! grep -qF '(counted)' "$f" && grep -qx -- '---' "$f" && grep -qx -- '- \*\*In progress\*\*' "$f" && grep -qx -- '- \*\*Blocked\*\*' "$f" && grep -q '^   2\.1\. ' "$f" && tr -s '[:space:]' ' ' < "$f" | grep -qF 'never checkboxes, so the person can say "do 2"'
$ uv run --group dev pytest -q -n 2 tests/test_prompts.py tests/test_skills.py tests/test_nothing_local.py
$ ! git grep -nF -e '`(counted)`' -e 'checkboxes render' -e 'shown ticked once' -- plugins docs README.md
```
