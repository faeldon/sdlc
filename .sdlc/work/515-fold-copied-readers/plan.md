---
id: 515
slug: fold-copied-readers
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 515 — Fold the readers two changes left copied: the untracked-path readers and the `KEPT_APART` pairs · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/landing.py`: `_all_untracked_outside(entries, folder, root)` becomes
  `untracked_outside(entries, root, own)`, same body, its docstring saying why the gate and the
  landing exempt different folders; `_untracked_outside()` (a test's only) is deleted;
  `_ship_args()`, `_amend_record()` and `_amend_patch()` call the new reader with `folder`.
  `resolved_files(folder)` becomes `conflicts_resolved(folder)`, a read of `CONFLICTS` handed to
  `factory.run_records.resolved_files()`; `shown_items(folder)` becomes `decision_shown(folder)`,
  a read of `decision.md` handed to `factory.run_records.shown_items()`. Their callers
  (`resolution_signals()`, the two of `decision_shown()`) follow.
- `plugins/factory/scripts/factory.py`: `_unseen_paths()` deleted; the gate counts
  `landing.untracked_outside(landing._status_entries(root) or [], root, root / work_rel(root))`.
  `_terms(root)` becomes `_main_terms(root)`, the main checkout found as now and the read handed
  to `run_records._terms()`; `_defused()` and `forbidden_lines()` call it, their docstrings too.
- `plugins/factory/scripts/parking.py`: `capped_park()` deleted; `park_now()` calls
  `factory.run_records.capped_park(park, cfg["park"]["deadline"])`; module docstring.
- `plugins/factory/scripts/run_state.py`: `_park_state()` and `_agent_park()` call the module's
  `capped_park()`; their docstrings.
- `scripts/run_records.py`: docstrings only: the module's (kept-pair examples become `landing()`,
  `gate_kind()`, `look_mark()`), `capped_park()`, `shown_items()`, `_terms()`, the `SHOWN_RE`
  comment.
- `docs/CONTRIBUTING.md`: line 213's substring example becomes `_terms(` against `_main_terms(`.
- `tests/test_land.py`: new `test_one_reader_lists_the_untracked_paths_outside_a_change` (R1);
  `test_ship_args_and_the_fix_share_one_untracked_list` rewritten without `_untracked_outside()`
  (R3); `test_the_landings_resolutions_are_the_ones_sdlc_reads` pointed at `conflicts_resolved`.
- `tests/test_factory_gate.py`: new `test_the_gate_counts_untracked_paths_as_the_landing_reads_them`
  (R2).
- `tests/test_factory_decisions.py`: `test_shown_lines_read_in_every_shape` pointed at
  `decision_shown`.
- `tests/test_modules.py`: `untracked_outside` into `LANDING_NAMES`, and `_status_entries` with
  it, since the gate now reaches it from `factory.py` as it reaches `_unlanded` (found while
  building: `test_the_line_between_script_and_module_holds[landing]` flags an unnamed name the
  script reaches); `capped_park` out of `PARKING_NAMES`, since parking no longer defines it;
  `KEPT_APART` cut to five
  with the spec's reasons and comment; `test_both_park_caps_cut_a_record_alike` retired; the
  `factory.landing.shown_items` assertion in `test_look_readers_are_the_factorys` removed.
- `.sdlc/work/515-fold-copied-readers/checks.md` (new): `## The copied readers are gone` and
  `## No doc names a removed reader`.

## Work order

1. **The one reader at the landing (R1, R3, R4's landing half).** Write R1's test against
   `landing.untracked_outside`, see it fail on the missing name; rename `_all_untracked_outside()`
   with the new argument order, move the three callers, delete `_untracked_outside()`, rewrite
   the shared-list test, add the name to `LANDING_NAMES`. Run R1's and R3's named tests.
2. **The gate counts through it (R2, R4's factory half).** Write R2's test. Today's
   `_unseen_paths()` already counts 1 on its worktree, so the test's red is the broken-code run
   (the gate passing the change's own folder as `own`, which counts 2). Switch the gate, delete
   `_unseen_paths()`. Run R2's test and `test_a_round_attempt_records_its_tree_and_changed_paths`.
3. **`capped_park` (R5).** Switch `park_now()` and run_state's two readers, delete parking's copy,
   retire the pin test. Run `tests/test_factory_park.py`.
4. **`shown_items` (R6).** Point the test at `decision_shown`, see it fail on the name; rename
   and wrap. Run its tests.
5. **`resolved_files` (R7).** Same shape, `conflicts_resolved`.
6. **`_terms` (R8).** Rename to `_main_terms`, a wrapper over `run_records._terms()`. Run the
   term test.
7. **`KEPT_APART` (R9), docs (R10), checks.** Cut the dict to five with the spec's reasons, edit
   every docstring R10 names, write `checks.md`, run `tests/test_modules.py` and both checks.

## Tests

- R1: `test_one_reader_lists_the_untracked_paths_outside_a_change` (new, `tests/test_land.py`).
- R2: `test_the_gate_counts_untracked_paths_as_the_landing_reads_them` (new,
  `tests/test_factory_gate.py`); `test_a_round_attempt_records_its_tree_and_changed_paths`
  unchanged.
- R3: the five named landing and train tests unchanged, and the rewritten
  `test_ship_args_and_the_fix_share_one_untracked_list`.
- R4: `test_the_landing_lives_in_landing` with `untracked_outside` in `LANDING_NAMES`; the
  `checks.md` section `## The copied readers are gone`.
- R5: `tests/test_factory_park.py` unchanged.
- R6: `test_shown_lines_read_in_every_shape` (renamed call), `test_shown_notes_are_asked_shown_and_committed`.
- R7: `test_the_landings_resolutions_are_the_ones_sdlc_reads` (renamed call).
- R8: `test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder` unchanged.
- R9: `test_no_record_reader_is_defined_twice`.
- R10: the `checks.md` section `## No doc names a removed reader`.

## Rollback

`git revert` of the change's commit undoes all of it: nothing is written outside the repo, no
record's format changes (the gate's `Untracked:` line keeps its shape and count), and no reader
`sdlc.py`, the board or close call is renamed.
