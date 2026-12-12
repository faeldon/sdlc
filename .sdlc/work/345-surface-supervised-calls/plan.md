---
id: 345
slug: surface-supervised-calls
kind: plan
created: 2026-12-12
updated: 2026-12-12
---

# 345 — The retrospective never calls a command unused when it runs where no record shows it · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/retro.py`: `SKILL_RUNS` gains `"sdlc:intent/batch.md": "outside"` and its comment says
  a side file can be keyed; `IDLE_CALLER_WHY` beside the other whys; `_skill_where()` takes a
  site (`plugin:skill` or `plugin:skill/<file>.md`), looking up the site, then its skill, then
  `inside`; `_callers()` adds a call under the side file's key when `SKILL_RUNS` classes it
  (built from `path.name`); `_states()`' `measured()` gets the window-wide `Sdlc-Skill` check
  (R4) and the idle-caller check (R2) from the `uses` counter it already builds, and its key
  branch orders the whys `UNRECORDED_WHY`, `IDLE_CALLER_WHY`, `UNSEEN_READ_WHY` (R6); the
  docstrings of `_states()` and `_retire()` say the idle why is a window's, passed over. `_retire()`'s
  `never` is unchanged: an `unmeasured` state is already passed over.
- `tests/test_surface.py`: the seven new tests R1–R7 and R9 name, and R8's extension of
  `test_every_skill_says_where_it_runs`.
- `docs/REFERENCE.md`, *Retrospectives*' `surface` paragraph: quotes every why word for word,
  says the idle-caller rule, the window without `Sdlc-Skill` lines, and the side-file class.

Reused, not re-derived: `_uses()` (skill runs and command calls), `_recorded()` (whether a window
recorded a kind), `sdlc.bash_commands()` and `SCRIPT_CALL_RE` (the call sites).

## Work order

1. **Side-file sites (R1, R8).** Red: `test_a_batch_only_call_runs_outside` and the extended
   `test_every_skill_says_where_it_runs` (which fails on the new key until it accepts
   `plugin:name/<file>.md`). Green: the `SKILL_RUNS` key, `_skill_where()`'s fallback,
   `_callers()`' key.
2. **The idle caller (R2, R3, R7).** Red: `test_a_command_whose_recorded_callers_never_ran_is_unmeasured`;
   R3's and R7's tests pin what must stay `unused` (they pass before and after: no red to see).
   Green: `IDLE_CALLER_WHY` in `measured()`.
3. **A window without skill lines (R4).** Red: `test_a_window_without_skill_lines_measures_no_idle_command`.
   Green: `UNRECORDED_WHY` when no change in the window recorded `Sdlc-Skill` lines.
4. **Keys and the retire walk (R5, R6).** Red: `test_a_key_read_only_by_idle_commands_is_passed_over`;
   `test_an_idle_window_is_passed_over_in_the_retire_walk` (which should already pass once 2 is
   in, `_retire()` passing over every `unmeasured`). Green: the key branch's order; docstrings.
5. **The reference (R9).** Red: `test_the_reference_quotes_every_surface_why`. Green: the
   paragraph in `docs/REFERENCE.md`.
6. **R10.** The full gate through `factory.py check 345`.

## Tests

- R1: `test_a_batch_only_call_runs_outside`
- R2: `test_a_command_whose_recorded_callers_never_ran_is_unmeasured`
- R3: `test_a_command_its_recorded_caller_ran_without_is_unused`, and `test_a_call_counts_once`
- R4: `test_a_window_without_skill_lines_measures_no_idle_command`, and
  `test_the_walk_stops_where_a_kind_was_not_yet_counted`, `test_retire_needs_n_unused_windows`
- R5: `test_an_idle_window_is_passed_over_in_the_retire_walk`
- R6: `test_a_key_read_only_by_idle_commands_is_passed_over`
- R7: `test_a_skill_is_measured_by_its_own_runs`
- R8: `test_every_skill_says_where_it_runs`, extended
- R9: `test_the_reference_quotes_every_surface_why`
- R10: `./check.sh` through the gate; `tests/test_feature_map.py` unchanged

## Rollback

`git revert` undoes all of it: `retro` is read-only but for its report, so nothing is written
outside the repo, and no trailer, state file or config key changes. A retrospective committed
while this was in place keeps its report as written; the next one computes the old way.
