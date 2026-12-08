# 319 — A card under Designing shows its spec step and how long it has run · plan

> Tier 1, written because its Approach reaches four files: the files, the order, the tests, and
> what a revert wouldn't undo.

## Files to change

- `scripts/factory_records.py`: a new `spec_running(folder, now)`, the time the newest
  spec-writer session started (`runs/spec-writer.sessions`' mtime) while it has no
  `runs/costs.jsonl` row and is younger than `AGENT_TIMEOUT`, else None. The rule
  `seed_draft()`'s `specifying` state applied to a seed's folder, now said once: `seed_draft()`
  calls it. A revision resumes the one session and appends no id, so it also reads running
  while `decisions.md` holds a `(person, revise)` line (`REVISION_RE`) newer than
  `runs/spec-draft.md` and younger than `AGENT_TIMEOUT`, timed from its mtime. Reuses
  `SPEC_SESSIONS`, `COSTS`, `LEDGER_FILE`, `_json_rows()`.
- `scripts/board.py`: `_spec_progress(entry, folder, now)`, called first in `_progress()` (after a
  mend, a stop and a landing) for a card at `plan` or `design` whose `spec.md` is missing or a
  scaffold and that has a spec-writer session: a one-step `spec` track, `current` with its
  elapsed time and `running` while `spec_running()` says so, `paused` (the page's
  `waiting on you:`) labelled `spec draft` once `runs/spec-draft.md` is in; None otherwise, so
  the card falls through to today's reading, and always once `runs/step.md` exists (an upgraded
  run's spec keeps its paused build track, 112 R13). Kind `spec`, so no plan hint is read for
  it. `next_action()` gives a `spec` track its own step: wait while it runs (or
  `/sdlc-factory:spec NNN` if its session ended), answer in that session once the draft waits.
- `scripts/board.html`: nothing; `progressRow()` already says a `paused` step as
  `waiting on you:` and a `running` elapsed time as `… so far · running`, all by `textContent`.
- `tests/test_board.py`: the new test, and `test_a_run_without_a_record_has_no_track` moved to a
  returned session with no draft (it asserted today's blank card for a running spec-writer).
- `tests/fixtures/board/changes/`: `015-draft-filters` (spec-writer running) and
  `016-draft-folders` (draft waiting), so the UI and UX reviewers' shots show both.

## Work order

1. The spec step, running and waiting, read from the records (`spec_running()`,
   `_spec_progress()`), with its test first.
2. The fixture's two cards, and the fixture test's assertion that both states are there.

## Tests

- `test_a_designing_card_shows_its_spec_step`: running (elapsed from the sessions file's mtime,
  `running`), waiting once the draft is in (`paused`, no elapsed), a running revision over an
  old draft reads running, and a returned session with no draft, a stale one (past
  `AGENT_TIMEOUT`), a filled `spec.md` and a `build` card each read as today.
- The same test, round 2: a revision (one id with its cost row, the revise line newer than the
  draft) runs, timed from the line; a revised draft newer than the line, or a line past
  `AGENT_TIMEOUT`, waits; each state's `next:` step.
- `test_an_upgraded_runs_spec_keeps_its_paused_track`: `STEP: spec` at `plan`, a scaffold spec
  and a spec-writer session, running and with its draft in: the track reads as without them.
- `PRECEDENCE` in `tests/test_board.py`: `spec running` and `spec waits`, below a factory build.
- `test_a_run_without_a_record_has_no_track`: a returned spec-writer session, no draft: no track.
- `test_the_board_fixture_shows_every_card_state`: a spec step running and one waiting.

## Rollback

Nothing outside the repo: the board writes nothing. `git revert` undoes it all.
