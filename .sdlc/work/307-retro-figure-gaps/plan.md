---
id: 307
slug: retro-figure-gaps
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 307 — The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads · plan

> Written by the builder after reading the code the spec names. Four independent slices, each
> with its tests, in the order below.

## Files to change

- `scripts/sdlc.py`: `_milestone_verdicts()` matches a seed by a new `_shipped_refs(c)`:
  `ideas_of(c)`, `c["fixes"]` and the keys of `c["metrics"]["fixes"]` (R1, R2); new
  `hand_spec_counts(home, ref, folder)` (R8, R9), reading `spec_hash:` with `frontmatter_list()`,
  placed above `cmd_mark_spec()` + `@command("mark-spec")` (R5, R6), so the adapter sits right
  after its handler (`tests/test_registry.py`); modelled on `cmd_upgrade()`'s refusals, the
  `spec_hash:` line added before the closing `---` or replaced in place.
- `scripts/closing.py`: `_spec_trailer()` passes `spec_counts()`' result through
  `sdlc.with_hand_spec(counts, main, branch, folder)` (R8): whenever the counts have no
  spec-writer (None, or a factory run's with `writer` false), `hand_spec_counts()`' draft is merged
  in, so a hand spec the factory built keeps the run's fields and gains drift (round 3, D1's
  answer, widening the Design's "only when `spec_counts()` returns None").
- `scripts/retro.py`: `spec_view()`'s history path goes through `with_hand_spec()` the same way
  at `rec["sha"]` (R10);
  `_autonomy()` sums `autopilot_calls` into `autopilot_overturned` (R12, R13); `_autonomy_text()`
  one line (R14); new `_code_read_kinds()` with `_code_reads()` its key union (R16, R17);
  `_key_readers()` keeps its tuples, and a sibling `_key_read_on()` gives each key's label, both
  from one cached `_key_scan()`;
  `surface()` sets `read_on` on key items and `_simplicity_text()` counts them (R18).
- `scripts/factory_records.py`: `AUTOPILOT_NOTES`, `AUTOPILOT_NOTE_RE` (copies of `autopilot.py`'s
  `note()`/`record_calls()` line), `autonomy_counts()` gains `autopilot_calls` (R11).
- `scripts/metrics.py`: docstring's line on `hand` (a hand spec with `spec_hash:` gets drift).
- `skills/spec/SKILL.md`: Step 5 runs `mark-spec <NNN>` after the `Edit`s, before `vet --strict`;
  the matching `Bash(...)` rule (R7).
- Tests: `tests/test_retro.py` (R1–R4, R10–R14), `tests/test_sdlc.py` (R5, R6),
  `tests/test_archive.py` (R8, R9), `tests/test_skills.py` (R7), `tests/test_modules.py` (R15,
  plus the new names in the module's allowed names), `tests/test_surface.py` (R16–R18).
- Docs: `docs/REFERENCE.md` (the milestones' `shipped`, `Sdlc-Spec`'s `hand` with `mark-spec`
  and `spec_hash:`, `spec_view`'s history rows, the autonomy paragraph, the surface's `read_on`);
  `docs/PROCESS.md` (`/sdlc:spec`'s `calls:` gains `mark-spec`). `docs/FEATURES.md` lists no
  script commands (the surface does), so it is unchanged.

Reused, not re-derived: `same_ref()`, `frontmatter_list()`, `_stamp()`'s frontmatter-bounds
logic, `trunk_refusal()`, `is_unfilled()`, `_git()`, `metrics.spec_line()` (unchanged: given
`{"draft": …, "writer": False}` it already writes `model=hand` with drift), `_records_at()`,
`closing._branch_files()`'s folder, `LEDGER_RE`/`DECIDED`/`DECIDED_AUTOPILOT`.

## Work order

1. **Fixed bugs.** Red: R1, R2, R3 tests in `test_retro.py` (close a change with `fixes:` and an
   `Sdlc-Fixes:` trailer). Green: widen the `shipped` search in `_milestone_verdicts()`. R4's
   existing tests rerun.
2. **mark-spec.** Red: R5, R6 tests in `test_sdlc.py`. Green: `cmd_mark_spec()`. Then R7: the
   spec skill's step and rule, and `test_spec_marks_the_spec_after_its_wait`.
3. **Hand spec drift.** Red: R8, R9 tests in `test_archive.py` (a Tier 2 change marked, then its
   spec edited, closed; a hand change's fixture needs a `findings.md` noting the behaviour
   check, `HAND_FILES`), R10 in `test_retro.py`. Green: `hand_spec_counts()`, then the two
   fallbacks.
4. **Autopilot overturns.** Red: R11 (`autonomy_counts` on a fixture with a stood, an
   overturned, a confirmed-same and an unread call), R12, R14, R15. Green: the regex, the pass,
   the figure and the line. R13's test reruns. `test_modules.py`'s `RECORD_NAMES` gains the two
   copies and `RECORD_FILES` gains `autopilot.md`, so no other core file names the log.
5. **Key scan.** Red: R16 with a fixture covering each conditional shape, R18. Green:
   `_code_read_kinds()`, `_code_reads()` over it, `_key_read_on()`, `read_on`, the Simplicity
   line. R17's three tests rerun.
6. Docs, then the gate through `factory.py check 307`.

## Tests

- R1 `test_a_bug_a_change_fixed_reads_shipped_under_its_milestone`; R2
  `test_a_titled_group_ref_is_not_matched_by_a_fix_id`; R3
  `test_a_milestone_whose_bug_was_fixed_follows_through_as_done`; R4 the two existing tests.
- R5 `test_mark_spec_records_the_blob_of_spec_md`; R6 `test_mark_spec_refuses_and_writes_nothing`
  (parametrized: base branch, another change, Tier 1, shipped, dropped, no spec, scaffold).
- R7 `test_spec_marks_the_spec_after_its_wait`, and the existing rule-coverage tests.
- R8 `test_a_hand_spec_with_a_recorded_hash_gets_drift`, and (D1)
  `test_a_hand_spec_the_factory_built_gets_drift` and `test_a_spec_writers_drift_ignores_a_hand_mark`;
  R9
  `test_a_hand_spec_without_its_approved_text_has_no_drift`; R10
  `test_spec_view_reads_a_hand_specs_drift_from_history` (its `004-built` row covers D1).
- R11 `test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line`; R12
  `test_retro_autonomy_counts_autopilot_overturns`; R13 `test_retro_says_what_autonomy_cannot_count`
  unchanged; R14 `test_autonomy_text_names_autopilot_overturns`; R15
  `test_autopilot_note_line_copy_matches`.
- R16 `test_the_scan_tells_every_run_reads_from_branch_reads`; R17 the three existing scan tests;
  R18 `test_surface_keys_say_when_they_are_read`.

## Rollback

`git revert` undoes all of it. What it doesn't: a `spec_hash:` line `mark-spec` wrote into an
open change's `intent.md` stays there (harmless: nothing else reads the key; delete the line by
hand), and the blobs `hash-object -w` wrote stay unreferenced until `git gc` prunes them. A
`Close` commit's `Sdlc-Spec` drift fields already written stay in history, as every trailer does.
