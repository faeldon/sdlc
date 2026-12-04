---
id: 240
slug: spec-failure-metrics
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 240 — The retrospective measures requirement failures, not just spec edits in the person's session · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/factory_records.py`: copies `REVISION_RE`, `RESTART_RE`, `reconsider_section()` from
  `factory.py` (beside `ARCHIVE_RE` and `RECONSIDER`); new `spec_counts(show, listing)` after
  `autonomy_counts()`. It reuses `opening()`, `DECISION_RE`, `reasons()`, `ARCHIVE_RE`,
  `UNTESTABLE_RE`, `SPEC_DRAFT`, `SPEC_SESSIONS` and `COSTS`, the same way `autonomy_counts()` and
  `session_models()` already do.
- `scripts/metrics.py`: new `requirements(text)` and `spec_line(spec, counts, tier)` after
  `runtime_trailer()`; reuses `_model_word()` and `_pairs()`. `parse_trailers()` needs no change:
  a `Sdlc-Spec:` line with no leading name falls through to `out["spec"] = fields`, and
  `_value()` keeps `R7,R9` and a model as text. Docstring: the `Sdlc-Spec` paragraph, and the
  note that `spec_edits` covers only what transcripts show.
- `scripts/closing.py`: a new top-level `_spec_trailer()`, with the try/except, the Tier 2 and
  dropped checks and ` spec=failed` on a raise, which `measure_change()`'s `finish()` calls after
  the runtime line. (Built as its own function rather than inline: inline, `measure_change()`
  went over the 100 lines `test_close_is_a_sequence_of_named_steps` allows.)
- `scripts/retro.py`: new `spec_view(home, changes)` beside `_autonomy()`, using `_records_at()`
  and `_share()`; `report_figures()` and `retro()` gain `spec`; `_lean_out()` drops its `changes`
  without `--metrics`; new `_spec_text()` added to `render_report()`'s `quality` parts; `spec`
  added to the Quality insight bundle.
- `tests/test_modules.py`: the three names added to `RECORD_NAMES`, plus `spec_counts`; new
  `test_reconsider_section_is_the_factorys`.
- `tests/test_metrics.py`: requirements, spec line, no text, round trip, Rework untouched (R2, R4,
  R6, R7).
- `tests/test_retro.py`: `spec_counts` on a fixture (R3), history equals trailer (R8), groups
  (R9), report paragraph (R10).
  `test_retro_prints_each_change_s_numbers_only_when_asked` gains the `spec` block's `changes`,
  the per-change rows `_lean_out()` now drops, as it lists the others.
- `tests/test_archive.py`: close writes the line on Tier 2 only; a raise never stops close (R5).
- `docs/REFERENCE.md` (*Metrics*, *Retrospectives*), `docs/FEATURES.md` (`Sdlc-Spec`) (R11).

## Work order

1. **The copies and the reader.** `REVISION_RE`, `RESTART_RE`, `reconsider_section()` and
   `spec_counts()` in `factory_records.py`, pinned and tested (R1, R3).
2. **The line.** `requirements()` and `spec_line()` in `metrics.py`, with the round trip through
   `parse_trailers()` (R2, R4, R6, R7).
3. **Close writes it.** `finish()` appends it for a Tier 2 change that isn't dropped (R5).
4. **The retrospective reads it.** `spec_view()` from trailer or history, grouped, in `retro()`
   and the report's Quality section (R8–R10).
5. **Docs.** metrics docstring, REFERENCE.md, FEATURES.md (R11).

## Tests

- R1: `test_every_shared_name_is_the_factorys` (existing, now covering the two regexes),
  `test_reconsider_section_is_the_factorys`, `test_the_record_readers_live_in_factory_records`
  (RECORD_NAMES).
- R2: `test_requirements_are_read_from_their_section_alone`.
- R3: `test_spec_counts_reads_a_runs_records`.
- R4: `test_spec_line_counts_what_failed`.
- R5: `test_close_writes_the_spec_line`, `test_a_spec_line_that_fails_never_stops_close`.
- R6: `test_the_spec_line_holds_no_text`.
- R7: `test_spec_line_round_trips`, `test_the_spec_line_leaves_rework_alone`.
- R8: `test_history_gives_what_close_would_have`.
- R9: `test_spec_figures_by_group`.
- R10: `test_the_report_shows_spec_figures`.
- R11: `test_every_fixed_term_has_an_entry` (existing).

## Rollback

`git revert` undoes all of it. What it doesn't undo: the `Sdlc-Spec` lines already written on
`Close` commits. They stay in history, and any reader that doesn't know the key ignores it, as
`parse_trailers()` would put it under `spec` with no one asking. Nothing is published or written
outside the repo.
