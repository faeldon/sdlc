# 301 — Plan

> How the change is built, written after reading the code: the files it touches, the order of
> its slices, the test each requirement gets, and what a revert would leave behind.

## Files to change

- `plugins/factory/scripts/factory.py`: beside `preamble()` and `_disagrees()`, add
  `unanswered(path, regex)` (the reply exists and holds no line `regex` reads at all: the missing
  verdict, or a `DECISION:` run onto a line of prose) and `verdict_unread(path)` (`preamble()` or
  `unanswered(path, VERDICT_RE)`), and `verdict_told(path)`, the mend words for it: the `verdict`
  part when lines disagree, `no-verdict` otherwise. `verdict_mend()` asks `verdict_unread()`, so the
  mend resumes the reviewer's own session as the disagreeing case does; the `mend` task's reviewer
  branch and `_reask_prompt()`'s say `verdict_told()`. The approver's `mend` says `no-decision`
  when `decision.md` holds no `DECISION:` line, `decision` otherwise. `cmd_verdicts`'s docstring
  names the new cases.
- `plugins/factory/scripts/run_state.py`: `loop_state()` puts a last-round reviewer reply on
  `mendable` when `verdict_unread()` (not `preamble()` alone), and the approver when
  `decision_preamble()` or `unanswered(decision.md, DECISION_RE)`, so the existing
  `mend` → `reask` → `hand` ladder takes both. `preamble()` and `decision_preamble()` keep their
  meaning.
- `plugins/factory/prompts/mend.md`: two parts, `no-verdict` and `no-decision`, each saying what
  the script found and asking for one answer line first; `PROMPT_PARTS` declares them.
- The mend cause needs nothing: the problems are today's `_no_verdict()` and `NO_DECISION` text,
  which `MEND_MARKERS` already maps to `verdict-lines` and `decision-lines`.
- `plugins/factory/scripts/landing.py` (round 2, D1 decided `add it here`): `land_verdict()`
  puts a landing reply on `mendable` when `factory.verdict_unread()`, not `preamble()` alone, so a
  landing reply with no `VERDICT:` line takes the same `mend` → `reask` → stop ladder;
  `cmd_land_verdicts`'s docstring says so.
- `factory.py`'s landing tasks: `land-mend` and `land-reask` ask `verdict_unread()` and say
  `verdict_told()`, and `agent` resumes the reviewer for a `land-mend` when `verdict_unread()`.
- `WAYS_WHY["mend"]` (finding F1) names a reply with no answer line the script reads; the two
  board fixtures' `stopped.md` carry the same sentence.

## Work order

1. A reviewer reply with no verdict line: `verdicts` reads `mend` for its role, `agent --task mend`
   resumes it with the `no-verdict` words, then `reask`, then `hand`.
2. An approver reply with no decision line (the late `DECISION:` run onto prose): the same ladder,
   the `no-decision` words.
3. Golden prompts for the two new parts.
4. (Round 2) A landing reply with no verdict line: `land-verdicts` reads `mend`, `land-mend`
   resumes the reviewer with the `no-verdict` words, `land-reask` asks afresh with them, then the
   round stops naming `/sdlc:ship`.

## Tests

- `tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed`
  — outcome 1 and 4 for the reviewer: `mend`, the prompt's words and resume, `reask`, `hand`.
- `tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed`
  — the same for the approver, with the 300 shape (`Prose. DECISION: READY`).
- `test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver`'s last lines asserted
  today's `rerun` for no decision line: now `mend`. `test_a_verdict_after_prose_is_read` and
  `test_a_second_reply_never_replaces_the_verdict` pinned `rerun` for a reviewer reply with no
  verdict: now `mend` too.
- `tests/test_prompts.py` golden cases `mend-no-verdict` and `mend-no-decision`, which
  `test_every_prompt_part_is_rendered` requires.
- `tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped`
  — outcomes 1, 2 and 4 for the landing (round 2). `test_a_landing_verdict_that_disagrees_is_mended`'s
  last lines pinned today's `stop` for a landing reply with no verdict: now `mend`.
- Outcome 3 (a missing file is still `missing`, other stops keep their way) is held by the existing
  suite: `unanswered()` is False for a missing file.

## Rollback

Nothing outside git: `git revert` undoes it.
