`/sdlc-factory:instruct` is built and its named tests pass. The four slices are done, nothing is committed, and there are no open decisions.

## Slices

1. **The skill.** `plugins/factory/skills/instruct/SKILL.md` has one WAIT with four question forms. I added its `SKILL_RUNS` class in `scripts/retro.py` and its entries in `docs/FEATURES.md` and `docs/PROCESS.md`.
2. **One place for the rules.** *Words about the queue* in `words.md` now tells the supervisor to read the skill whole and follow it in place. It keeps only the `--list` read.
3. **The board.** The panel's heading and `aria-label` are *Your instructions*.
4. **The prose.** I updated `AGENTS.md`, the factory README, `docs/REFERENCE.md`, `orienting.md` and three comments in `factory.py`. No code in `factory.py` changed.

Reading the code settled three things in the skill's text:
- **Leftover files:** `Write` refuses to replace a file the session hasn't read, so Step 3 reads any leftover file first.
- **Changing a line:** `instruct --set` can replace a check or a name but never clear one. The skill offers a close and a new line instead.
- **Where files go:** the skill says where the main checkout is when the session is in a worktree.

## Tests and their broken runs

Each break made the named test fail on its assertion, and I then put the code back.

- **R1:** changed the preview clause; `test_every_wait_names_its_preview[sdlc-factory:instruct]` went red.
- **R2:** added `Edit` to the tools; `test_instruct_can_run_only_config_and_instruct` went red.
- **R3:** told the skill to `Write` in Step 1; `test_instruct_writes_nothing_before_its_wait` went red.
- **R4:** dropped `rank` from the preview; `test_instruct_previews_every_part_of_the_line` went red.
- **R5:** reworded the close question; `test_instruct_asks_four_questions_and_no_other` went red.
- **R6:** two breaks.
  - Removed the "leave empty" rule; `test_instruct_writes_every_file_the_command_reads` went red.
  - Made `--set` take an empty name; `test_an_empty_file_sets_nothing_and_refuses_nothing` went red. That test was green when written, because the script already behaved this way.
- **R7:** put `<words>` on a command line; `test_instruct_runs_each_form_and_puts_no_words_on_a_command_line` went red.
- **R8:** removed "stop there"; `test_instruct_with_no_words_lists_and_stops` went red.
- **R9:** removed "The ledger line alone stops nothing"; `test_instruct_names_the_step_that_acts` went red.
- **R10:** put a `--close` command back in `words.md`; `test_only_the_instruct_skill_says_how_an_instruction_is_recorded` went red.
- **R11:** lengthened build's `SKILL.md` to 51,007 bytes; the budget test went red. The file is unchanged in this diff.
- **R12:** restored the old title and label; `test_the_focus_panel_shows_a_row_a_line` and `test_the_bands_keep_their_place` went red.
- **R13:** removed the `WAIT:` node and the `SKILL_RUNS` entry; `test_the_process_map_holds_every_stage_skill_and_wait` and `test_every_skill_says_where_it_runs` went red.
- **R14:** proved by the `checks.md` section, which failed before the docs changed and passes now.
- **R15:** stored an empty name as given; the existing `test_instruct_keeps_the_name_as_given` went red. No existing test in `test_supervisor.py` or `test_status.py` was edited.

The spec's seven test modules gave 1381 passed and 87 skipped. After that run I only re-wrapped one docstring in `test_board.py`, then reran its two changed tests. The repo-wide invariant modules gave 417 passed. I didn't run the full suite. A few early runs used four test workers, over this session's share of one core.

`plan.md` was written before the code and still matches it. `notes.md` has one line, on `--set` being unable to clear a check or a name.

- PERSON: in a session started with `claude --plugin-dir <worktree>/plugins/factory` and the `sdlc` of the same version, run `/sdlc-factory:instruct land 527 alone first`: `no` leaves `instruct --list` as it was, `yes` adds one line matching the preview, the maintainer
- PERSON: in the same session, run `/sdlc-factory:instruct` with no words (lists, asks nothing), then `--rank` and `--close` on a line (each asks first), the maintainer
- PERSON: tell a supervisor session *land 527 alone first* in plain words and check it asks the same question in place, the maintainer
- PERSON: open the board with a line open and check *Your instructions* sits above the Machine strip, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py tests/test_supervisor.py tests/test_status.py tests/test_board.py tests/test_feature_map.py tests/test_surface.py tests/test_factory_docs.py
$ uv run --group dev pytest -q tests/test_board.py::test_the_focus_panel_shows_a_row_a_line tests/test_board.py::test_the_bands_keep_their_place
$ uv run --group dev pytest -q tests/test_nothing_local.py tests/test_modules.py tests/test_evals.py tests/test_defaults.py tests/test_output_checks.py
$ uv run --group dev pytest -q tests/test_retro.py -k "factory_skills or prose"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ claude plugin validate --strict plugins/factory
$ uv run --quiet --script scripts/sdlc.py accept 531
$ ! git grep -n -i "Focus priorities" -- docs plugins scripts AGENTS.md README.md
$ git grep -n "sdlc-factory:instruct" -- AGENTS.md README.md docs plugins/factory scripts
$ git grep -n "and .decide.\|, .decide. and" -- AGENTS.md README.md docs plugins/factory
```
