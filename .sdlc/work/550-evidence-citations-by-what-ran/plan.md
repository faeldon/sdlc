---
id: 550
slug: evidence-citations-by-what-ran
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 550 — The evidence check matches a citation by what ran, not by how it is worded · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/evidence.py`: the judge. Kept and reused as they are: `_split()`,
  `_still_open()`, `_heredoc_end()`, `_part_exit()`, `_piped()`, `_pipefail()`, `_flipped()`,
  `_cloned()`, `_refused()`, `_hook_refused()`, `_reads_a_file()`, the record's writer and reader.
  Rewritten: `_expected_run()` (one walk, latest call first, over `_run_in()`, which matches one
  part or several in a row, `_rows()`, several passing only when the call tells each one's exit,
  where the spec's Design takes the last one's: R7 decides), `_bare_cd()` (a leading `cd <dir>` dropped), `_chain()`
  (the units of a `&&`, `;` or newline chain), `_found()` (those readings in order),
  `_inside_run()` over `_nested()` (a command at a command's place inside a call kept whole),
  `_unread_run()` (a call even `_nested()` can't read, named in the refusal), `_wrong()` (a run's
  problem, out of `_judged()`), `_judged()` and `_never_ran_shape()` over them. Gone: the home,
  inside, scratch, undoubled, copied and lines-after-a-heredoc rules, `record_runs()`, and the
  docstring's paragraphs on them.
- `plugins/factory/scripts/factory.py`: `CITED_COPIED`'s line out of `MEND_MARKERS`; docstring
  words that name a removed rule.
- `plugins/factory/agents/builder.md`, `resolver.md`, `reviewer-behaviour.md`: `## Evidence` in the
  spec's words. The *Your shell* paragraph in all eight agents that carry it.
- `plugins/factory/prompts/mend.md`: the `evidence` part.
- `plugins/factory/README.md`, `docs/REFERENCE.md`: the rules' list, and `copied` as a cause only
  earlier changes have. `plugins/factory/skills/build/SKILL.md`: what an `## Evidence` holds.
- `tests/test_evidence_record.py`: new tests for R1 to R6 and R9; the tests that pinned only a
  removed rule go; the rest keep their results.
- `tests/test_factory_agent.py`, `tests/test_land.py`: no stop is `copied` any more.
- `tests/test_modules.py`: `EVIDENCE_NAMES`, and the `<tmp>` half of the marks test.
- `tests/test_retro.py`: a recorded `copied` counts as itself (R14).
- `tests/test_factory_depth.py`, `tests/test_skills.py`, `tests/prompts/*evidence*`,
  `mend-behaviour`, `mend-builder`, `patch-mend-builder`, `reask-builder`: the prompts' new words.
- `.sdlc/work/550-…/replay.py`, `checks.md` (new): history replayed through both judges, and the
  four checks.

## Work order

1. The judge: R1 to R6 and R9, a test each, red first; then the removed rules and their tests, and
   `copied` out of `factory.py`. The named suites pass before anything rests on it.
2. `replay.py` over history, base's judge beside this one. What it shows of a false stop is fixed in
   the judge, with a test of that shape, before the prompts lose their instructions.
3. The prompts and `mend.md`, with the tests that pin their words.
4. The README and `REFERENCE.md`, then `checks.md`, each block run by hand.

## Tests

- R1 `test_a_citation_within_a_call_counts_as_run`; R2 `test_a_leading_cd_is_dropped`; R3
  `test_a_run_as_written_is_judged_first`; R4 `test_a_cited_chain_is_read_as_its_commands`; R5
  `test_a_command_inside_an_unsplit_call`; R6 `test_backslashes_match_however_escaped`; R9
  `test_a_printed_line_hides_no_run`.
- R7, R8: the present tests of each stop, in `tests/test_evidence_record.py`, and
  `test_a_row_is_told_only_when_each_of_its_commands_is` for several commands in a row.
- R10: `test_a_never_ran_finding_agrees_with_its_problem`, `test_the_shapes_are_the_factory_s`,
  `tests/test_retro.py`. R11: `test_the_record_round_trips`,
  `test_a_mending_session_records_what_it_replaced`, and `test_a_replaced_line_changes_no_call_read`
  for a digest over a doubled backslash. R14: `tests/test_retro.py`,
  `test_each_mend_cause_comes_from_its_own_stop`.
- R12, R13, R15, R16: `checks.md`, since only a revert could break them.

## Rollback

`git revert` of the change's commit restores the rules, the prompts and the tests. Nothing it leaves
needs undoing: the evidence record's text is the same, and a `runs/mend-causes` written meanwhile
only lacks `copied`.
