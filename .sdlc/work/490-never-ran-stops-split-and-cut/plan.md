---
id: 490
slug: never-ran-stops-split-and-cut
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 490 — Find why the behaviour check and the builder stop as "never ran", and cut the commonest cause · plan

> Written by the builder after reading the code, against the approved spec. Read by the reviewers
> beside the spec.

## Files to change

- `plugins/factory/scripts/evidence.py`: the loop body of `evidence_problems()` becomes
  `_judged()`, one item per problem (`{"text", "never_ran"}`); `evidence_problems()` keeps its
  texts, `never_ran_findings()` (new) its never-ran entries. A citation's per-run words move to one
  nested `said()`, and its lookup with the undoubled retry to one nested `found()`, so a chain's
  parts reuse both. New: `SHAPE_*` constants, `_never_ran_shape()` (with `_ran_as_cited()`, a
  `2>&1` left out), `_and_chain()` (the `&&`-only parts of a citation, R8; a chain led by a `cd`
  home judges its parts as run at home, and one holding any other move, `MOVES`, is never read
  as its parts), and `_ran_in()` reading such a chain as its parts (R10). Docstring: R8's reading and R6's shapes (R14). Reuses `_split()`, `_ran_in()`,
  `_expected_run()`, `_home_cd()`, `_undoubled()`, `_shown()`, `LEADING_CD_RE` as they are.
- `plugins/factory/scripts/factory.py`: `NEVER_RAN` (`runs/never-ran.jsonl`) and
  `NEVER_RAN_SHAPES` beside `MEND_CAUSES`; in `cmd_agent()`, the findings read before the session
  beside `mend_causes()`, and one line each appended after it, beside `MEND_CAUSES`' write
  (`never_ran_line()`, new, the record's `_own_folder()`/`_placeholders()`/redaction, R3).
- `scripts/factory_records.py`: copies of `NEVER_RAN` and `NEVER_RAN_SHAPES`; `autonomy_counts()`
  gains `never_ran` (`roles`, `shapes`, `unshaped`, R12), through `_never_ran()` (new). Only the
  counted mends count, a reask's line left out, as `causes` does.
- `scripts/retro.py`: `_autonomy()` sums `never_ran` into `spurious_stops.never_ran`; `_stops_by()`
  adds the never-ran clause (R13).
- `plugins/factory/agents/reviewer-behaviour.md`: the `## Evidence` paragraph's three rules (R11).
- `docs/REFERENCE.md`, `docs/RETRO-SCORECARD.md`, `plugins/factory/README.md`: R14's lines.
- `.sdlc/work/490-never-ran-stops-split-and-cut/checks.md` (new): R11's and R14's checks.
- Tests: `tests/test_evidence_record.py` (R5, R6, R8, R9, R10), `tests/test_factory_agent.py`
  (R1–R4), `tests/test_modules.py` (R7), `tests/test_retro.py` (R12, R13; the existing exact
  `spurious_stops` comparison gains `never_ran`).

## Work order

1. **One judgement, two views (R5), and the shapes (R6).** Refactor `evidence_problems()` into
   `_judged()` with no change of words; add `never_ran_findings()` and `_never_ran_shape()`. Tests:
   R5's agreement test and R6's parametrized shapes, red first (no `never_ran_findings`). The whole
   of `test_evidence_record.py` stays green unchanged.
2. **The chain reading (R8–R10).** `_and_chain()`, the per-part judgement in `_judged()` through
   `said()`, and `_ran_in()`'s chain reading for `_copied()`. Tests: R8's three, R9's refusals,
   R10's copied reply.
3. **The record (R1–R4).** `NEVER_RAN`, `NEVER_RAN_SHAPES`, the writer in `cmd_agent()`. Tests:
   a behaviour mend writes the line; other causes write none; a token and the checkout's path never
   reach it raw; the file decides nothing and has one writer.
4. **The figures (R7, R12, R13).** The copies in `factory_records.py`, `autonomy_counts()`'s
   `never_ran`, retro's sum and line. Tests in `test_modules.py` and `test_retro.py`.
5. **The prompt and the docs (R11, R14)** and `checks.md`.

## Tests

- R1: `test_a_never_ran_mend_records_each_refused_citation` (`test_factory_agent.py`): a behaviour
  reply citing a command no call ran, mended by a stub session; the line's every field.
- R2: `test_only_a_never_ran_refusal_is_recorded`: a red-run-only builder mend, a read-cited
  citation and a copied reply write no line (the last two through `never_ran_findings()` being
  empty, the first through `agent`).
- R3: `test_the_never_ran_record_is_written_as_the_evidence_record_is`: a citation holding a token
  and the checkout's absolute path; neither raw in the file.
- R4: `test_the_never_ran_record_decides_nothing`, a sibling of
  `test_mend_causes_decide_nothing`: `runs/never-ran.jsonl` absent, garbled or present changes no
  `verdicts`, `land-verdicts`, `status --json` or board reading (the board's clock and its list
  of the folder's files aside); `NEVER_RAN` named only by its definition and `agent`'s writer, and
  in core only by its copy and `_never_ran()`, which `autonomy_counts()` calls.
- R5: `test_a_never_ran_finding_agrees_with_its_problem`.
- R6: `test_a_never_ran_citation_has_its_shape` (parametrized, the piped pytest as `pipe`, the `;`
  chain as `chain`), and `test_the_shapes_are_the_factory_s`.
- R7: `test_every_shared_name_is_the_factorys`'s asserted set.
- R8: `test_an_and_chain_is_read_as_its_commands`. R9: `test_other_chains_still_never_ran`
  (parametrized). R10: `test_a_copied_reply_s_chain_counts_as_run`.
- R11, R14: `checks.md`'s two sections.
- R12: `test_autonomy_counts_split_never_ran` (`test_retro.py`). R13:
  `test_retro_autonomy_splits_never_ran` and `test_autonomy_text_names_never_ran`.

## Rollback

`git revert` undoes everything. Not undone: `runs/never-ran.jsonl` files that runs wrote in the
meantime stay in those changes' folders and history; nothing reads them once the reader is gone,
so they are inert.
