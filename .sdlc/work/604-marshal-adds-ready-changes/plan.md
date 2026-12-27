---
id: 604
slug: marshal-adds-ready-changes
kind: plan
created: 2026-12-26
updated: 2026-12-27
---

# 604 — The marshal adds ready changes with no signal to a train under way · plan

> The builder's plan, written as it built: the files the change touches and the order it built
> them in, each slice tested before the next leaned on it.

## Files to change

- `scripts/run_records.py`: `read_ruling()` reads `ADD:` lines (R1); `MEMBER_LIFECYCLE`'s two new
  moves (R14); `train_members()`'s `joined` and the new `train_next()` (R13).
- `plugins/factory/scripts/landing.py`: `change_entry()`, `land-check`'s per-change reading moved
  out of `cmd_land_check()` (R3); `land_message()`'s `joined=mid-train` and
  `_relanded_by_person()`'s guard (R11); the question's `joins` words (R16).
- `plugins/factory/scripts/train.py`: `_member_entry()` and `ready_at_begin` at begin; the checks
  and the join (`addition_refusal()`, `_take_adds()`, `_join()`, `_unjoin()`); step 1's `by` and
  leaving; `_gating()` for a change added above a red tip; the checked record's `ADD:` lines, the
  loop's line and exit JSON (R2–R12); the prompt's candidates (R15).
- `plugins/factory/scripts/factory.py`: the marshal prompt's `candidates` fill.
- `plugins/factory/prompts/marshal.md`, `plugins/factory/agents/marshal.md`.
- `scripts/sdlc.py`: `train_of()` and `_train_lines()` (R13).
- Docs: `plugins/factory/README.md`, `plugins/factory/skills/land/resume.md`,
  `docs/REFERENCE.md`, `docs/PROCESS.md`'s `MEMBER_LIFECYCLE` diagram, `scripts/metrics.py`'s
  docstring (R17); `checks.md`.
- Tests: `tests/test_train.py`, `tests/test_land.py`, `tests/test_status.py`,
  `tests/test_train_lifecycle.py`, `tests/test_stage_lifecycle.py` (`_join_refusal()` reads
  `stage: test`), `tests/test_prompts.py` and its two marshal snapshots.

## Work order

1. `read_ruling()`'s `adds` (R1).
2. `change_entry()`, then the train's checks, join and leaving, driven through a fake marshal
   (R2–R10, R12).
3. The commit line (R11) and the question (R16).
4. The lifecycle table (R14), then `status` (R13).
5. The prompt (R15), then the docs and `checks.md` (R17).

## Tests

Each requirement's test is named in the spec; R17 is `checks.md`'s `## The docs name joining
mid-train`; R18 is `test_fault_evidence_is_a_whole_line_of_its_length`, unchanged.

## Rollback

`git revert` of the landing commit. A train under way when it lands keeps `ready_at_begin`,
`joined` and `next` in its state file, which the reverted code ignores; nothing outside the repo is
written.
