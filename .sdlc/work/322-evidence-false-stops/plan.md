---
id: 322
slug: evidence-false-stops
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 322 — The evidence check stops no change for a command that did run · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/evidence.py`: `REFUSED_BEFORE_RUN` and `_refused()` (R1);
  `evidence_problems()` judges `ran` and falls back to `refusals` only for `CITED_REFUSED` (R2,
  R3), through `_refused_why()`, which looks for the citation, or a home-led one's rest, among the
  refused calls with `_expected_run()`; `CWD_RESET` and `_home_calls()` replace `_stayed()` (R6); the docstring's *The judgement*,
  *A `cd` home (305)* and a new *Refused runs* paragraph. Reuses `_expected_run()`,
  `_part_run()`, `_home()`, `_home_cd()`, `_own_checkout()` and `CD_MOVES_RE` unchanged.
- `plugins/factory/scripts/factory.py`: `MEND_CAUSE_NAMES` gains `refused` before `other`;
  `MEND_MARKERS` maps `evidence.CITED_REFUSED` to `refused`, first among the evidence markers (R7).
- `scripts/factory_records.py`: the same `MEND_CAUSE_NAMES` (R7).
- `plugins/factory/agents/builder.md`, `plugins/factory/agents/reviewer-behaviour.md`: the
  response-of-its-own rule, and the refused run's wording (R8).
- `plugins/factory/README.md`: *Shown, not said* names a run the harness refused before it started.
- `tests/test_evidence_record.py`: R1–R6, R8 tests; the mend-marker names test gains
  `CITED_REFUSED`.
- `tests/test_factory_agent.py`: `_stop()` learns `refused`, so the parametrized cause test
  covers it; a `mend_causes` assertion (R7).
- `tests/test_modules.py`: `EVIDENCE_NAMES` adds `REFUSED_BEFORE_RUN`, `_refused`, `CWD_RESET`,
  `_home_calls`, `CITED_REFUSED`, drops `_stayed`.

## Work order

1. **Refused runs (R1, R2, R3, R4, R5).** Tests first: `_refused()` over the two wordings and
   every non-refusal `why`; a stream in 2026-12-08-19's shape (green, then refused twice across
   two runs) read through `session_calls()` → `write_evidence_record()` → `evidence_problems()`;
   refusal-only gives `CITED_REFUSED`; a green run then `no result came` or a timeout still
   gives `CITED_NO_EXIT`; the record's bytes unchanged by judging. Then the code in `evidence.py`.
2. **Where a call ran (R6).** Tests (a)–(e) in a worktree via `_in_tree()`, then `_home_calls()`
   in place of `_stayed()`; 305's two tests unchanged.
3. **The mend's cause (R7).** `_stop("refused")` and the assertion, then both tuples and the
   marker; `test_modules` names.
4. **Prompts and docs (R8).** The phrase test, then `builder.md`, `reviewer-behaviour.md`, the
   README and the docstring.

## Tests

- R1: `test_a_refusal_is_only_the_harness_s_words` — `_refused()` true for the two wordings with
  exit none; false for `no result came`, background, echoed-exit, unsure result, a timeout's first
  line, and for exit 0/1 calls printing the words.
- R2: `test_a_refused_run_is_no_run_for_judging` — the 2026-12-08-19 stream shape; builder clean,
  green→red gives `its last run exited 1`, behaviour clean.
- R3: `test_a_citation_only_refused_says_to_rerun_it_alone` — `CITED_REFUSED`, with the why and
  `in a response of its own`, never `CITED_NEVER_RAN`/`CITED_NO_EXIT`.
- R4: `test_a_run_that_started_with_no_exit_still_counts` — green then `no result came`, green
  then a timeout: `CITED_NO_EXIT`.
- R5: `test_judging_never_rewrites_a_record` — bytes unchanged; `Exit: none (<first line>)`.
- R6: `test_a_cd_home_after_a_trip_elsewhere` — (a)–(e); 305's tests unchanged.
- R7: `test_each_mend_cause_comes_from_its_own_stop[refused]` and
  `test_a_refusal_s_mend_cause_is_refused`; `test_modules` pins the tuples equal.
- R8: `test_the_evidence_prompts_ask_for_a_response_of_its_own`.

## Rollback

`git revert` undoes all of it. Nothing is written outside the repo. A `runs/mend-causes` line
written with `refused` by a run in between reads as `other` after a revert (`factory_records.py`
folds an unknown cause into `other`), so nothing needs undoing by hand.
