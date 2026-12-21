---
id: 514
slug: tests-502-left
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 514 — The tests 502 left: a seed's preview, the docs reviewer's prompt, and the board's page-text tests · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `seed_preview()` takes `sensitive=()` as a keyword and
  passes it to `build_preview()`; `cmd_seed_start()` binds `_sensitive(main, base)` to a local
  once and gives it to `seed_question()`, `run_digest()` and `seed_preview()`.
- `tests/test_factory_seed.py`: `test_a_seeds_preview_names_the_docs_round_its_question_names`,
  parametrized over a sensitive base, no list, and equal rounds (R1, R2). Reuses `_seeded()`,
  `_run()` and `cmd_seed_start`.
- `tests/test_factory_docs.py`: `test_the_docs_reviewers_session_prompt_names_its_docs`,
  parametrized over the four reviewing tasks and a `code` case (R3, R4). Reuses `_change()`,
  `_docs_on_main()`, `_build_report()` and a stand-in `factory._claude`, as
  `tests/test_machine.py` does. The three non-`review` tasks stand in for `_task()`, as that
  file's `_agent_task()` does.
- `tests/test_board.py`: the 58 tests R5's rule takes, listed in `notes.md`. As built: 33
  rewritten, 13 kept as contract, 11 kept outside the harness, and one removed
  (`test_rounds_are_labelled_b_and_landings_l`, which two existing node tests pin). Rewrites use
  `_run_cards()` alone, with the file's helpers (`_text`, `_nodes`, `_labels`, `CARD`, `_track`,
  `ROUND_ONE`). Ten new `@needs_node` tests take a portable test's page tail, so its Python
  part stays on Windows (R9). Where an existing node test already ran the code, the tail was
  dropped and its row names that test (`in:`). `needs_node` moves to the top of the file, so the
  tests above its old place can use it.
- `.sdlc/work/514-tests-502-left/notes.md` (new): the `## Board page-text tests` table and the
  one `- [ ]` line for the tests left outside the harness (R5–R8, R11).
- `.sdlc/work/514-tests-502-left/checks.md` (new): `## Every board page-text test has a verdict`
  and `## The board's page is unchanged` (R5–R11).
- Docs: none. Nothing a doc restates changes. The 210 contract is already written in
  `build_preview()`'s docstring, and `seed_preview()`'s docstring gains the `sensitive` it now
  passes on.

## Work order

1. **The seed's preview (R1, R2).** Write the parametrized test and see the sensitive case fail
   on the preview. Then add the keyword and the call, see it green, and prove it by deleting the
   `sensitive=` argument.
2. **The docs reviewer's prompt (R3, R4).** Write the test, which should be green at once because
   the code already holds. Prove it by deleting `prompt += docs_prompt(root, base)`, where all
   four docs cases go red, and by narrowing `reviewing` to `("review",)`, where three go red.
3. **The board, cards section.** Badges (gate, rebasing, autopilot mark, gate-ran), card meta
   (acceptance, shipping, mending, machine wait), the action row and ICONS, what a card says it
   needs, the decision pill.
4. **The board, progress and rounds.** STEP_WORDS and the bar (`stepCell`, `progressNotes`), an
   early stop, a landing's notes (train place, wait, unattended, base moves), round labels, the
   arbitrate cell, `shownAs`.
5. **The board, bands and strips.** The autopilot band, the seeds view and seed card, the gate
   queue, the instructions band, the deploy card and drawer, the machine strip's node tests
   whose page reads were text checks.
6. **Verdicts and checks.** `notes.md`'s table and the `- [ ]` line, then `checks.md`. Run each
   R7 mutation one at a time: one edit to `scripts/board.html`, that one test run red on its
   assertion, the page put back. A runner in `/tmp`, outside the tree, applies each edit,
   restores the page byte for byte in a `finally`, and checks it unchanged at the end. R10's
   check proves it from the tree. R6's check counts a call to one of the file's helpers that
   runs the harness (`_strips()`) as a call to it.

Each step ends with its tests green by name, and the file's node tests run as a group.

## Tests

- R1, R2: `tests/test_factory_seed.py::test_a_seeds_preview_names_the_docs_round_its_question_names[sensitive|none|equal]`.
- R3, R4: `tests/test_factory_docs.py::test_the_docs_reviewers_session_prompt_names_its_docs[review|land-review|reask|land-reask|code]`.
- R5–R9, R11: `checks.md`'s `## Every board page-text test has a verdict`. It reads the base
  file at `"$SDLC_BASE"` and the change's file with `ast`, and `notes.md`'s table.
- R6, R7 (each rewrite's behaviour): the rewritten tests in `tests/test_board.py`, each red on
  its recorded mutation.
- R10: `checks.md`'s `## The board's page is unchanged`, `git diff --quiet "$SDLC_BASE" --
  scripts/board.html`.

## Rollback

`git revert` undoes all of it: one keyword and one call in `factory.py`, the rest tests and this
folder. Nothing is written outside the repo, and no record or format changes. The mutation
runner in `/tmp` is not part of the change, and it leaves `scripts/board.html` as it found it,
which R10 checks.
