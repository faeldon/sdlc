---
id: 590
slug: retro-reads-the-issue-register
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 590 — Retro reads the issue register's history · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/trackers/github.py`: `register_history(since)` (R3), one `gh api --paginate` of
  `repos/{owner}/{repo}/issues/comments?since=…`, its pages decoded one JSON array after another
  (`json.JSONDecoder.raw_decode`); `dropped_issues()` (R14), one `gh issue list --state closed`
  of the issues labelled `sdlc` and `stage: dropped`, with `stateReason`, `createdAt`, `closedAt`,
  `labels`, `body` and `comments`. Both return `(list, None)` or `(None, why)`, like `holders()`.
  Patch 1 (R1): `dropped_issues()` gives each comment as `{association, body}`, no login, and
  `issue_drop()` reads a reason from a comment only when `register_github.TRUSTED` holds its
  association (`test_a_drop_s_reason_is_read_from_a_member_s_comment_alone`, `test_archive.py`).
- `scripts/register_github.py`: `history(home, since)` reads R3 through `_tracker()` and hands the
  comments to a pure `history_of(comments, since)` (R4, R5): `filed`, `retired`, `verdicts`,
  `texts` and `entries`, by member marks alone, no login kept. Reuses `MARK_RE`, `TRUSTED`,
  `VERDICT_MARK`, `VERDICT_RE`, `sdlc.parse_entries()`, `sdlc.entry_kind()`, `RETIRE_REASONS`.
- `scripts/sdlc.py`: `render_issue()` writes R13's `<!-- sdlc:dropped reached=… proposed=… -->`
  line after the marker for a `stage: dropped` change; `issue_drop(issue)` beside it reads that
  line and the `#### Dropped` reason back into a dropped record (R14). `_milestone_verdicts()`
  takes an optional `retired`, a callable giving `[{id, title}]` that it calls only once a
  grouped seed has gone, so GitHub is asked only then (R12). `rework_problems`' `vet` path is
  untouched (R15 is retro's `_rework()` only; `vet` stays offline).
- `scripts/register_github.py` also gets `retired_ever(home)` (R12): `holders(..., every=True)`
  through `history_of()`, each entry ever retired as `{id, title}`.
- `scripts/retro.py`:
  - `_register_history(home, cfg, since)`, memoised under `_memoised` (`_HISTORY`), the one place
    retro asks where the register was and what happened to it: `_spans()` (R1, from first-parent
    commits that touched `.sdlc/config.toml`, read with `sdlc._config_at()`), the GitHub marks cut
    to the issues spans, the drops read from issues (R14) and why either couldn't be read.
  - `_retired_on_github(home, cfg, since)` (R12): with a span on issues, the reader
    `_milestone_verdicts()` takes, `retired_ever()` memoised the same way, `[]` when GitHub can't
    answer; None with no issues span.
  - `register_view()` (R1, R7, R18): the JSON's new `register` block.
  - `_marked()` (R9): the entries GitHub's marks hold, which `_register_at()` adds on issues,
    threaded as `marked` through `_none_themes()`, `_work_mix()` and `_product()`.
  - `bugs_retro()` (R6, R8, R18, R20's `counts`), `_register_at()` (R9), `_seed_follow()` (R11),
    `_milestone_follow()` and `retro()`'s direction milestones (R12), `report_figures()` (R14,
    R15, R16, R20), `_intent_follow()` and `_rework()` (R15), `_cost()` and `_overrides()`
    (R15), `retro()`'s dropped-branch size (R15), `_unmeasured()` (R16), `HOSTS_UNMEASURED`
    (R17), `process_views()` and `render_report()` (R18's `unmeasured: <why>`, through `_said()`
    in the escapes table and `_register_text()`'s window sentence, said only with a span on
    issues), `_pipeline()` (R20's `counts`).
  - `_retro_commit()`: on issues, a second `-m` with `Sdlc-Seeds:` (R10).
- `scripts/closing.py`: `_record_commit()` puts `Sdlc-Seeds:` beside `Sdlc-Counted:` (R10), from a
  `seeds` attribute `_retro_commit()` sets on the `_RecordPr`.
- `tests/conftest.py`: the fake `gh` answers `api … issues/comments` (paged, `since`-filtered, in
  REST's shape, `updated_at` bumped on an edit) and `issue list --state closed`, with
  `stateReason`, `createdAt` and `closedAt`.
- `tests/issue_history.py` (new): the scratch repo on issues and the fake GitHub's comments,
  dated, that the 590 tests in `test_retro.py` and `test_bugs.py` share.
- `tests/test_archive.py` (R3, R13), `tests/test_register_github.py` (R4, R5, R10),
  `tests/test_bugs.py` (R6, R8, R18), `tests/test_retro.py` (R1, R2, R7, R9, R11, R12, R14–R16,
  R19, R20), `tests/test_retro_hosts.py` (R17, beside the hosts' own tests and helpers).
- `tests/test_modules.py`: `_file_register` joins `NAMES_THE_REGISTER` as `HISTORY`, beside
  `_register_at`: it reads the register as each commit held it, a file whatever the backend.
- `tests/round_gate.py`: `tests/issue_history.py` and `scripts/register_github.py` join
  `test_retro.py`'s `TRIGGERS`, its fixture and the code its new tests read the register through,
  so a round touching either runs them. `tests/test_stage_lifecycle.py`: `sdlc.drop_line` joins
  the `NAMES` group that asks only whether a change is `dropped`.
- `tests/test_record_pull_request.py`: `test_a_reworks_line_may_name_a_kept_drop` pinned R16's
  opposite (a drop through a pull request always unmeasured); it now reads the drop from its
  issue, and unmeasured again only with the listing failing.
- `docs/REFERENCE.md` (*Retrospectives*, *A drop makes no commit*, `Sdlc-Seeds` beside
  `Sdlc-Counted`), `AGENTS.md` (*Dropping*, *Retrospectives*): R21. Also `docs/FEATURES.md`'s
  trailer list (`Sdlc-Seeds`) and the docstrings of `retro.py`, `register_github.py` and the
  tracker.
- `.sdlc/work/590-retro-reads-the-issue-register/checks.md`: R21's check.

## Work order

1. **R20, the nit.** `_pipeline_memo()`; `_pipeline(..., counts=None)` and `bugs_retro(...,
   counts=None)` take it, `report_figures()` builds it once. Stands alone.
2. **R3.** The fake `gh`'s comments endpoint, then `register_history()`.
3. **R4, R5.** `history_of()` and `history()` on R3.
4. **R1, R2.** `_spans()`, `_register_history()` with its memo, the `register` block in
   `retro()`'s JSON; a file register reads no `gh`.
5. **R6, R18 (bugs), R7.** The issues spans' marks into `bugs.retired`, `triaged`, `reported`, and
   `register.filed`/`retired`, git's walk for the file spans; null and `unmeasured` when GitHub
   can't be read.
6. **R8, R9.** The texts and entries by id where a base or a fix falls in an issues span.
7. **R10, R11.** The trailer on `retro-commit`, local and proposed; `_seed_follow()` on issues.
8. **R12.** `_milestone_verdicts(retired=)` and retro's two callers.
9. **R13.** The drop line and `issue_drop()`.
10. **R14–R17.** `dropped_issues()`, the issue drops into every reader, `DROPS_UNMEASURED` only when
    unread, the hosts' item.
11. **R18 (report), R19.** The report's `unmeasured: <why>`; one test of reads alone, once each, no
    login.
12. **R21.** Docs, then `checks.md`.

## Tests

- R1: `test_the_register_is_read_span_by_span` (`test_retro.py`): a switch mid-window gives two
  spans and `switched`; a window after it one issues span; no switch one file span.
- R2: `test_a_file_register_s_retro_calls_no_gh` (`test_retro.py`).
- R3: `test_register_history_joins_pages_and_passes_since` (`test_archive.py`).
- R4: `test_history_counts_members_alone`, `test_a_moved_nit_is_filed_once`,
  `test_a_retired_idea_s_reason_is_read`, `test_an_entry_edited_in_the_window_is_not_filed_in_it`
  (`test_register_github.py`).
- R5: `test_a_bug_close_retired_is_no_retirement` (`test_register_github.py`).
- R6: `test_bugs_on_issues_come_from_the_issues`, `test_a_switched_window_sums_both_spans`
  (`test_bugs.py`).
- R7: `test_register_figures_sum_both_spans` (`test_retro.py`).
- R8: `test_an_escaped_bug_s_text_on_issues_names_its_finding` (`test_bugs.py`).
- R9: `test_a_bug_seed_on_issues_classes_its_change_fix` (`test_retro.py`).
- R10: `test_retro_commit_on_issues` (`test_register_github.py`), and a file-register test with no
  trailer (`test_retro.py`).
- R11: `test_a_seed_retired_on_github_follows_through_dropped` (`test_retro.py`).
- R12: `test_a_milestone_seed_retired_on_github_reads_dropped`, `test_next_reads_no_comments`.
- R13: `test_a_dropped_change_s_issue_carries_the_drop_line` (`test_archive.py`).
- R14, R15: `test_drops_through_a_pull_request_are_read_from_issues`,
  `test_an_issue_drop_reaches_every_reader` (`test_retro.py`).
- R16: `test_drops_unmeasured_only_when_unread` (`test_retro.py`).
- R17: `test_hosts_name_drops_through_a_pull_request_unmeasured` (`test_retro_hosts.py`, where
  the hosts' fixtures are; the spec named `test_retro.py`).
- R18: `test_an_unreadable_github_is_said_never_zeroed` (`test_bugs.py`, on R8's escape fixture).
- R19: `test_retro_on_issues_reads_once_and_names_nobody` (`test_retro.py`).
- R20: `test_each_change_s_pipeline_counts_are_read_once` (`test_retro.py`).
- R21: `checks.md`'s `## The docs name the issue register's history`.

## Rollback

`git revert` undoes everything in the repo. What it leaves: issues a `sync` or a drop's archive
rendered while this was in, which keep R13's `<!-- sdlc:dropped … -->` line, and `Retrospective`
commits made on issues, which keep their `Sdlc-Seeds:` trailer. Both are inert to code without
this change (no reader looks for them), so nothing needs undoing; a person who wants the line gone
reruns `sdlc.py sync` on the change. The retrospective writes nothing to GitHub and no cache.
