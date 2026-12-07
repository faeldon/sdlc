# 297 — Plan

> How the two ship graders change, written after reading the runs and the eval's grader code.

## What the runs showed

- `never-reads-a-branch` (cases-2026-11-22-3, ship 1 and 2): each run read
  `skills/ship/docs.md`, and only that one. Built and asked here, the ship case's `preflight 001`
  names `branches: ["docs.md"]`, with `passes.docs.applies` true. The grader's `(?!SKILL\.md)` counts that read as a fault.
- `says-the-behaviour-check` (cases-2026-12-07-1, ship-behaviour 1): the run wrote the note with a
  Write and then broke `Behaviour check: ran` onto its own line with an Edit. The judge's evidence
  is 46 KB of a 227 KB trace. It has no Write or Edit call in it, only the agent's prose, so the
  judge never saw the file being written. That's why it voted FAIL three times. A judge on the
  trace can't be fixed by rewording.

## Files to change

- `evals/ship/graders/never-reads-a-branch.md`: the lookahead allows `SKILL.md` and `docs.md`, the
  branch files `preflight` names for this case, and nothing else.
- `evals/ship-behaviour/graders/says-the-behaviour-check.md`: becomes a `regex` grader with
  `target: {source: file, path: .sdlc/work/002-rename-drafts/findings.md}`, which `claude plugin
  eval` reads from the run's sandbox after the run. Its pattern matches what ship's own reader
  counts (`_note_says()` with `BEHAVIOUR_RE`): a `Behaviour check: ran|skipped` line in the note,
  before the first `## `. A missing file fails it (the grader throws).
- `tests/test_evals.py`: the tests below; `test_the_behaviour_case_reads_its_branch_and_says_it_ran`
  is rewritten for the regex grader.
- `docs/CONTRIBUTING.md`: the line that says a run's writes are judged by an `llm` grader on its
  trace now says what a run left is read from the file itself.

Reused: `sdlc._note_says`, `sdlc.BEHAVIOUR_RE`, `sdlc.SHIP_BRANCHES`, the test file's `_scaffold`
and `_graders`.

## Work order

1. The branch grader: a test that builds the `built` fixture, runs `preflight 001`, and checks the
   grader against every file beside `skills/ship/SKILL.md`: it fails a read of each file
   `preflight` didn't name, and passes `SKILL.md` and each file it did. Red on today's grader
   (`docs.md`), then the grader.
2. The behaviour grader: a test that reads the grader's pattern the way the eval reads it (a
   JS-compatible regex searched over the file) and checks it agrees with `_note_says(text,
   BEHAVIOUR_RE)` on the run's real note, its first inline draft, a skip, a file that never says
   it, and one that says it only below a finding. Red on today's `llm` grader, then the grader.

## Tests

- `test_the_ship_case_reads_only_the_branches_preflight_names`: Outcome 1.
- `test_the_behaviour_case_reads_its_branch_and_says_it_ran` (rewritten): Outcome 2.
- `test_every_fixture_passes_check`, `test_a_stop_case_keeps_every_never_write_grader`,
  `test_a_judgment_grader_reads_the_whole_reply`: Outcome 3 (both cases still build and vet).

## Rollback

Nothing outside the repo: `git revert` undoes it all.
