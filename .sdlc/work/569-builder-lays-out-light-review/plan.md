---
id: 569
slug: builder-lays-out-light-review
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 569 — Let the builder lay out its own review at light depth · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/run_records.py`: `SKIP_REVIEW_RE` and `skipped_reviews(text)` (R1), read through
  `unfenced_lines()`; `PANEL_SKIP_RE`/`PANEL_UNREAD_RE` and `read_panel(text)` for the record;
  `SKIPPED_RE` and `read_step()`'s `skipped` (R10); `pipeline_counts()`'s `skipped` (R15).
- `plugins/factory/scripts/factory.py`:
  - `skippable_reviewers(cfg, tier)` beside `light_reviewers()`; `light_fields(cfg, tier)`, the
    one builder of `start`'s `light` (with `skippable`), replacing the three copies in
    `_run_fields()`, `cmd_start()` and the seed's start (R13); `base_config(root)`, the base
    branch's `factory.toml` over the defaults, which `_run_fields()` now reads through.
  - `panel_path()`, `panel_text()`, `record_panel()` (vouched, R2), called from `cmd_agent()` for
    `--task build` alone.
  - `panel_reading()` and `_apply_panel()`, called in `_rounds_at_depth()` after each `depth()`
    (R3–R9), the floor read from `base_config()`.
  - `skips_clause()` in `run_clauses()`, and `build_preview()`, name the skippable reviewers (R13).
  - `skip_part()`: `_task()`'s build prompts (first, restart, upgraded) end with the `skip` part
    when the base branch lists sensitive paths and anything is skippable (R14).
  - `step_text()` writes `SKIPPED:` lines; `_record_mend()` keeps them (R10).
  - `depth()`'s docstring: `beyond` is against the panel before skips (R8).
- `plugins/factory/scripts/run_state.py`: `loop_state()` emits `panel` (R10).
- `plugins/factory/scripts/landing.py`: `unskipped(run)`, the run's reviewers with the skips put
  back, for `land_verdict()`'s resolved-conflict branch (R9), here since only the landing calls it
  (`tests/test_modules.py`); `skipped_reviewers(folder)`, the skips that stood as the run's last
  reading (`runs/step.md`) recorded them, which `land_parts()` carries as `skipped` and
  `land_blocks()` prints as the `Review:` line (R12). Reading the step record, not a fresh
  `_rounds_at_depth()`, keeps `land-check` within the train's git bound
  (`tests/test_train.py::test_the_step_memos_change_no_step`), and the line is display alone.
- `plugins/factory/prompts/build.md`: a `skip` part (R14).
- `scripts/board.py`: the review step's label and `title` (R11); `scripts/board.html`: the
  current round's review cell shows the step's `title` before the verdicts (textContent).
- `scripts/retro.py`: `PANELS`, `_panel()`, `by_panel` beside `by_approval`, `_panel_text()` (R15).
- Docs (R16): `plugins/factory/agents/builder.md` (*What you return*), the factory README
  (`[light]`'s comment, *Depth follows risk*, *What it leaves in the change's folder* with the
  panel record's row and `runs/step.md`'s `SKIPPED:`, *Why these defaults*),
  `plugins/factory/skills/build/SKILL.md`'s quoted details; and `docs/REFERENCE.md`'s board rows
  and `window.by_panel`, which restate the lists this extends.
- Tests: `tests/test_run_records.py` (new, R1), `tests/test_factory_depth.py` (R3–R9, R13
  questions and digest, R14 prompt through `agent`), `tests/test_factory_agent.py` (R2),
  `tests/test_board.py` (R10 pin and mend, R11), `tests/test_land.py` (R12),
  `tests/test_retro.py` (R15), `tests/test_skills.py` (R13's SKILL.md pin), and
  `tests/test_prompts.py`, whose fixture stubs the sensitive list and whose new `build-skip`
  golden case (`tests/prompts/build-skip.txt`) renders the `skip` part.
- `.sdlc/work/569-builder-lays-out-light-review/checks.md` (new): R16's token checks.

## Work order

1. **The parser** (R1): `skipped_reviews()` in `run_records.py`, its tests. Nothing reads it yet.
2. **The record** (R2): `record_panel()` from `cmd_agent --task build`; a test through `agent`
   with a stand-in session, and a rework's skip lines writing nothing.
3. **The panel** (R3–R8): `panel_reading()` in `_rounds_at_depth()`; `verdicts`' `missing` and
   `panel`, each case of R4–R8 tested with a vouched record written by `record_panel()`.
4. **The other rounds** (R9): answered round, docs round, the landing's resolved conflict.
5. **The step record and the board** (R10, R11): `SKIPPED:` written, read, kept on a mend; the
   board's label and title.
6. **The landing's shown text** (R12).
7. **The question, the digest and the prompt** (R13, R14): `light_fields()`, `run_clauses()`,
   `build_preview()`, the `skip` prompt part; the pinned questions updated.
8. **The retrospective** (R15): `pipeline_counts()`'s `skipped`, `by_panel` and its rows.
9. **The prose** (R16): builder.md, README, SKILL.md, and `checks.md`.

## Tests

- R1: `tests/test_run_records.py`: each accepted shape (backticks, case, the three separators,
  order), a fenced example not read, each bad shape (no reason, unknown reviewer, a reviewer
  twice) unreadable with no pairs kept.
- R2: `tests/test_factory_agent.py`: `agent --task build` writes `build/round-1.panel.md`,
  vouched, holding the skips; a rework's report with skip lines writes no record.
- R3: `tests/test_factory_depth.py`: Tier 2, default config, `tests/` diff (no docs reviewer),
  round-1 skips `behaviour` and `test`: `missing == ["code"]`, complete once `code` replied.
- R4: skipping `code` and `behaviour` keeps `code` (refused, `in [light] reviewers`) and skips
  `behaviour`; a skip of `docs` is refused `joins by its own rule`; with `[light] reviewers =
  ["code", "behaviour"]` on the base branch, a skip of `behaviour` is refused.
- R5: one test per case (no record, unvouched, `UNREAD:`, nothing skippable), reviewers equal
  today's and `panel.why` naming the case.
- R6: a sensitive path touched with round 1 skipping `behaviour`: every full reviewer expected.
- R7: round 2's skip of `test` is never read; after a restart, the restart round's record decides.
- R8: a light run with a skip stays light through round 2; a round that ran `security` is beyond.
- R9: an answered round narrows from the skipped panel; a docs round is `docs` alone; the
  landing's resolved conflict expects the skipped reviewer back.
- R10: the step record pin in `tests/test_board.py` carries `skipped`; `_record_mend()` keeps it.
- R11: `tests/test_board.py`: the label with skips and the title, and today's label without.
- R12: `tests/test_land.py`: the `Review:` line, its absence, and `clear` unchanged.
- R13: expected questions updated, a host's `[light] reviewers` case; SKILL.md pin; a digest test
  that differs on `light.skippable`.
- R14: `agent`'s build prompt with and without skippable reviewers.
- R15: `tests/test_retro.py`: one change of each `PANELS` class, each row.
- R16: `checks.md`, one section per file.

## Rollback

`git revert` undoes it all. A run under way when it lands keeps its `build/round-<N>.panel.md`
records and its `SKIPPED:` lines, which the reverted code never reads: harmless. Approvals given
before the revert read as changed again (the digest loses `light.skippable`), so a held run asks
once more; nothing to undo by hand.

## Deviations from the spec

- R15's `skipped` in `pipeline_counts()`: the panel record says a run's builder reached the panel
  (None without one); the skips that *stood* come from the run's last `runs/step.md` `SKIPPED:`
  lines, since the record holds refused skips too and the retrospective can't rebuild the floor.
- R4: a skip of a reviewer that is in no list the run expects (`security` at light depth, `test`
  at Tier 1) is refused too, `not in the light panel`, so nothing the builder writes goes unshown.
  And every skip is refused, `the run's light panel lacks the base branch's floor`, while the
  run's own light panel (read from the change's config) lacks a reviewer of the base branch's
  `[light] reviewers` (round 1's kept security change): otherwise a change that set its own list
  to `["behaviour"]` could skip `behaviour` and leave its rounds with no reviewer.
- R1: `- SKIP REVIEW: none` (or `n/a`) is read as no line, as `- UNTESTABLE: none` is, never as
  an unreadable list; and a reason with no separator after the reviewer is unreadable too, so a
  word the reviewer's name runs into is never taken as one.
- R13: the build preview's light line names the skippable reviewers too (`less any of behaviour
  its builder skips`), so the dialog's preview and its details never disagree.

## Patch round 1

- D8: `factory.py`'s `_base_panel()`, called from `_load_config()` on every path (no file in the
  checkout, one that won't parse, one that reads), sets `reviewers` and `[light]` to the base
  branch's `factory.toml` as `[models]` is, and warns when this checkout's differ; `rounds` stays
  the checkout's. Tests that set either in the checkout alone now commit it on the base too
  (`_on_base()`, moved to `tests/factory_helpers.py`); the new
  `test_a_change_s_own_factory_toml_never_narrows_its_review_panel` pins both depths. The round-2
  floor guard in `panel_reading()` stays, tested by handing it such a config directly.
- D9: `tests/test_board.py`'s `test_the_review_cell_s_hover_leads_with_what_the_builder_skipped`
  renders the round's review cell through node; the board check leaves the person's steps.
