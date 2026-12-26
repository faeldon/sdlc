---
id: 585
slug: triage-adopts-the-filed-issue
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 585 — Triage on the issue register adopts the filed issue, never copies it · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/trackers/github.py`: a new read-only `issue(number)` (one `issue view`, shaped by
  `_holder()`, plus `author`); `mark(..., label=True)`; a helper `_kept(issue, change)` that
  `sync()`, `archive()` and `_give_back()` build their body from; `sync()` skips the retitle when
  the body holds `keep_from`.
- `scripts/register_github.py`: `FILED_MARK`; `_Run.holder()` adopts the entry's first `Issue:`
  number when R1's test passes (`adopt:<id>:<N>` under `once()`, labels before the post); `view()`
  falls back to the first member's entry comment for `seeds`, and names a seed-labelled idea or
  bug holder with neither as a problem; `adopt()` checks `seen["seeds"]` and splices the filer's
  body below `FILED_MARK`; `return_body()`; `give_back()` uses it.
- `scripts/sdlc.py`: `recorded_issues()` gives an adopted issue R5's comment and `"label": False`,
  and the `Split from` wording "on this issue"; `mark_issues()` passes `label=` and passes over a
  told adopted issue; `_tracker_change()` sets `keep_from` on the issues register and takes
  `seed_body` from `return_body()`; `_closes_report()` adds `filed` / `filed_unread`.
- `plugins/factory/scripts/factory.py`: `cmd_open_seed()` leaves the change's own number off
  `closes:`, blanking the line when nothing is left.
- `plugins/factory/scripts/autopilot.py`: `opened_intent()` leaves `number` off `closes:` (it is
  handed every issue and the number, so the filter sits where both are known and is testable pure).
- `plugins/factory/scripts/landing.py`: the `issue` signal also on preflight's `closes.filed` or
  `closes.filed_unread`.
- `skills/triage/SKILL.md`: opening paragraph, Step 4's issues question, Step 5's issues note.
- `skills/intent/SKILL.md`: the `closes:` sentence after `new` leaves off the number `new` took.
- `docs/REFERENCE.md`: the table row for an idea's or bug's issue, and *Issues people file*.
- `docs/CONTRIBUTING.md`: *Writing a tracker* names `issue()`, `mark()`'s `label=` and
  `keep_from`.
- Tests: `tests/test_register_github.py` (R1–R7, R9, R11's preflight field, R13, and R5 replacing
  `test_triage_on_issues`'s separate-holder assertion), `tests/test_archive.py` (R8, R12's
  `triaged` label), `tests/test_intake.py` (R6), `tests/test_factory_seed.py` (R10),
  `tests/test_autopilot.py` (R10), `tests/test_land.py` (R11).
- `.sdlc/work/585-triage-adopts-the-filed-issue/checks.md` (new): R10's and R14's sections.

As built, beside the list above:

- `register_github.py`: adoption is its own `_Run.filed()`, which `holder()` calls before it would
  open an issue; `adoptable()` (with `NOT_ADOPTED`) is R1's test, and also refuses an issue holding
  a retired, moved or notes mark, not only an entry. A rerun whose `adopt:<id>:<N>` key is recorded
  skips the test, since its own label now puts N in the view. `filed_text()` reads what is below
  `FILED_MARK`; `_given_body()` is the body a drop gives back (the filer's below the mark, an
  adopted issue's own body once given back, else `seed_body()`), used by `give_back()` and
  `return_body(root, number, ident, entry)`; `filed_by_someone(root, number)` is R11's reader.
- The tracker's `_body(issue, change)` builds the rendered body plus `_kept()`'s text, for
  `sync()` and `archive()`; `_give_back()` and `_archive_seed()` needed no change, since core now
  hands them the filer's body as `seed_body`.
- `opened_intent()` filters out its own `number` itself rather than at its call site: it already
  holds both, and the filter is tested as a pure function.
- Also edited: `tests/test_modules.py` (the new names core calls), `plugins/factory/README.md`
  (autopilot's issue seed gets the `issue` signal through `filed`), the module docstring of
  `register_github.py`, and `skills/intent/SKILL.md`'s note on `--seed`.

Round 1's rework (security's kept change: `filed` must not rest on text the filer can edit):

- `register_github.filed_from_itself(entry, number)`: whether the member's entry, which the filer
  can't edit, names its own holder first on `Issue:`. `filed_by_someone()` is true on that, or on
  the body's `FILED_MARK`; `adopt()` splices the mark on that alone, so a planted
  `<!-- sdlc:seed:<id> -->` changes nothing.
- `view()` takes an idea's or a bug's seed id from its member's entry, and from the body only
  while no entry is posted (a stopped run's), so a planted marker can't take another seed's id. A
  disagreeing marker is no `problems()` line: `_renames()` edits only the entry's id.
- `factory.record_own_issue(root, folder, number)` appends the change's own number to the ledger's
  `closes` record when `open-seed` or autopilot's `open_seed()` opens a change on it, so
  `intent_closes()`, and the landing's `issue` signal with it, names it whatever a branch edits.
- Tests: `test_a_filed_own_issue_stays_filed_whatever_its_body`,
  `test_a_planted_seed_marker_still_gets_the_filed_mark`,
  `test_a_planted_seed_marker_takes_no_other_seed`,
  `test_a_seed_on_its_own_issue_records_it_in_the_ledger`, and the ledger and signal asserts added
  to `test_open_seed_leaves_the_taken_issue_off_closes`.

Round 2's rework (security: a filer closing their own issue cleared `filed`; docs: the
REFERENCE sentence on `filed`):

- `filed_by_someone()` answers None, not False, when the issue isn't open in the register, and
  `_closes_report()` turns that into `filed_unread` ("#N isn't open in the register…") for a change
  taking a seed (`idea:` or `fixes:`), so it errs towards the `issue` signal.
- `factory.record_filed_issue(root, folder)`: for a change taking a seed, with the register on
  issues and its own number not yet in the ledger, asks `sdlc.py closes` and, on `filed`, records
  the number with `record_own_issue()`. Called beside `record_closes()` in `cmd_start` and in
  `cmd_agent`'s first-run record, inside the same refusal, so a change opened by hand with
  `/sdlc:intent` keeps its number once the filer closes the issue.
- REFERENCE's *Issues people file*: the entry decides, the body's mark only adds to it, and
  `filed_unread` with its reason; the factory README's ledger paragraph names `start` and the
  agent's first run.
- Tests: `test_a_closed_own_issue_is_filed_unread`,
  `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal` (in `test_register_github.py`,
  since every module `test_land.py` loads must be one of its round-gate triggers),
  `test_an_agent_run_records_a_filed_own_issue_without_start` (`tests/test_factory_decisions.py`).

Patch round 1 (the person's answers to D5 and D6):

- D5: `record_filed_issue()` also records the number when `closes` says `filed_unread` with
  `NOT_OPEN_UNREAD` ("isn't open in the register", core's words), so an issue its filer closed
  before `start` keeps the `issue` signal once a branch drops the intent's `idea:` line. Test:
  `test_an_own_issue_closed_before_start_keeps_its_signal`; REFERENCE's *Issues people file* and
  the factory README's ledger paragraph say so.
- D6: `view(holders, adopted)` never reads a body's seed marker on an issue an `adopt:<id>:<N>` key
  in `REGISTER_SENDS` names (`adopting(home)`); such an issue with no entry yet is a `problems()`
  line the rerun ends. Every reader that has a root passes it. Test:
  `test_a_pending_adoption_ignores_a_planted_seed_marker`.

Patch round 2 (the landing train, stacked on 587, which took `landed` out of `_Run.once()`):
`_Run.filed()` calls `once(key, call)`, and reads the fresh view before it writes, as 587's steps
do: a stopped run's kind label that landed records the `adopt:` key done, with no second edit.

## Work order

1. **Adopt on write (R1, R2, R3).** Tracker `issue()`; `_Run.holder()` adopting N; tests for the
   adopted path, each non-adoptable case, and a stop after each write.
2. **Read it back (R4).** `view()`'s fallback and the problem line; `holder_of()`/`seed_of()`
   follow.
3. **Tell it once (R5, R12).** `recorded_issues()`, `mark(label=)`, `mark_issues()`'s pass-over;
   rewrite `test_triage_on_issues`'s holder assertion; the file register's `triaged` test.
4. **Never offered again (R6).** Intake from a teammate's clone with empty caches.
5. **Take it up (R7).** `adopt()` on an adopted issue, `FILED_MARK` splice.
6. **Keep the filer's text (R8, R13).** `keep_from` from `_tracker_change()`; the tracker's
   `_kept()` in `sync()` and `archive()`; no retitle.
7. **Give it back (R9).** `return_body()`, `give_back()`, `_give_back()` and `_archive_seed()`.
8. **`closes:` (R10).** open-seed, autopilot, the intent skill's sentence and its check.
9. **The landing's signal (R11).** `_closes_report()`'s `filed`/`filed_unread`; `landing.py`.
10. **Words (R14).** Triage skill, REFERENCE, CONTRIBUTING, checks; the docs' lists searched.

## Tests

- R1 `test_an_idea_filed_from_an_issue_is_held_on_it`; R2
  `test_an_entry_whose_issue_cant_be_adopted_opens_its_own` (parametrized: closed, `sdlc`, `landed`,
  holds an entry, no `Issue:` line, unreadable); R3 `test_an_adoption_stopped_part_way_finishes_once`.
- R4 `test_an_adopted_issue_is_read_as_its_seed`, `test_a_seed_label_with_no_entry_is_a_problem`.
- R5 `test_triage_tells_an_adopted_issue_once`, and `test_triage_on_issues` reworded.
- R6 `test_intake_never_offers_an_adopted_issue` (`tests/test_intake.py`).
- R7 `test_a_change_takes_an_adopted_issue`.
- R8 `test_sync_and_close_keep_the_filed_text` (`tests/test_archive.py`).
- R9 `test_a_dropped_change_gives_the_filed_issue_back`.
- R10 `test_open_seed_leaves_the_taken_issue_off_closes`,
  `test_opened_intent_leaves_its_own_issue_off_closes`, checks.md
  `intent-leaves-its-own-issue-off-closes`.
- R11 `test_preflight_names_a_filed_own_issue`, `test_a_filed_own_issue_is_an_issue_signal`,
  `test_a_closed_own_issue_is_filed_unread`,
  `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal`,
  `test_an_agent_run_records_a_filed_own_issue_without_start`.
- R12 `test_the_file_register_still_labels_triaged`, and the existing file-register tests unchanged.
- R13 `test_sync_keeps_a_filed_issue_s_title`.
- R14 checks.md `triage-says-it-adopts`, `reference-names-the-filed-issue`,
  `contributing-names-the-tracker-calls`.

## Rollback

`git revert` undoes the code. It doesn't undo what a host's GitHub already holds: issues adopted
while it was in (a filer's issue carrying a seed label and an entry comment), and change issues
whose body was spliced below `<!-- sdlc:filed -->`. After a revert, `view()` no longer reads an
adopted issue's seed from its comment, so each such issue reads as a nits-less seed holder with no
seed id: its entry is still read (entries come from comments), but `adopt()` refuses it ("isn't
marked as <id>'s issue"). To undo by hand, per issue: `gh issue edit <N> --remove-label sdlc:idea`
(or `sdlc:bug`) and retire the entry with `/sdlc:idea --retire <id>`, then file it again, which
opens a plugin issue as before. A spliced change issue keeps the filer's text below the mark;
`sync` after a revert rewrites it whole, losing that text from the body (GitHub's edit history keeps
it): restore with `gh issue edit <N> --body-file <saved>` before syncing.
