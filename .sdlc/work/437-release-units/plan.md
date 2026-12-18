---
id: 437
slug: release-units
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 437 — Release units, each with its own paths and version · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`
  - `CONFIG_KEYS["release"]` gains `"unit": []`. A new `UNIT_KEYS` holds each unit key's type.
  - `_apply_config()` gets a `release.unit` branch that checks each table's keys and types and warns
    naming the unit and the key. It keeps the well-formed keys.
  - `_resolve_docs()` calls a new `_resolve_units()`, which writes `cfg["release"]["units"]`: each
    named unit with what it left out filled from `[release]`, or one implicit unit
    `{"name": None, "paths": None, …}` with today's keys.
  - `load_config()` appends `unit_problems(cfg)` (R3) to its warnings.
  - `_release_tag()` fills `{name}` for a named unit. The implicit unit refuses `{name}` with
    today's message.
  - New `release_tag_patterns(cfg)` (R13).
  - `_host_command()` gains `name`.
  - `read_versions()` gains an optional `files` (a unit's `version_files`). Without it, today's
    reading.
  - New `change_paths()`, which reuses `_change_base()` and retro's fallback to the change's own
    commit. It reads the paths with `risk_paths()`.
  - `unreleased()` is split: today's per-version body becomes `_unit_entry()`, which runs once for
    the implicit unit (and flattens to today's dict) or once per named unit (`units`,
    `untouched`).
  - `deprecations()` reads a shim's `unit`, through a new `SHIM_UNIT` key kept out of
    `SHIM_KEYS`' first three. Today's shim dicts and messages are unchanged: R2 keeps
    `test_deprecations.py` as it is.
  - `cmd_release()` gains `unit`. The steps loop over the picked units, then one commit, one tag
    per unit and a note per tag.
  - `cmd_publish()` gets per-unit tag pushes and commands.
  - `_release_tags()` and `retro_due()` take each unit's tags.
  - `print_status()`'s Unreleased gets a line per unit, `releases nothing:`, and Release due per
    unit.
  - The `release` CLI gains `--unit`.
- `scripts/retro.py`: `_release_of()` and `_tag_times()` go through `sdlc.release_tag_patterns()`.
  `RELEASE_SUBJECT_RE` also reads `Release <name> <v>, …`, so a unit release commit isn't counted
  as a workaround.
- `skills/release/SKILL.md`:
  - argument hint `[<unit>] [X.Y.Z]`;
  - Step 0 and Step 1 read `units` and `untouched`;
  - Step 2 gets the units form of the one question, with `release one unit alone`;
  - Step 3 gets `--unit`.
- `skills/publish/SKILL.md`: the units form of `will_run`, with each tag and each command named in
  the one question.
- `tests/test_skills.py`: `READS_CONFIG` gains `release.unit` for release and publish.
- `tests/test_release_units.py` (new): R1–R11 and R13.
- `tests/test_deprecations.py`: a new `test_shims_are_due_per_unit` (R12), appended. Today's tests
  are untouched.
- `docs/REFERENCE.md`: *Releases* gains a *Units* paragraph, and the config example gains
  `[[release.unit]]`.
- `docs/FEATURES.md` and `docs/PROCESS.md`: whatever `test_feature_map.py` asks for the new key.
- `.sdlc/setup.json`: re-recorded with `scripts/sdlc.py record` (R16).
- `.sdlc/work/437-release-units/checks.md` (new): *Today's release tests stand*, *The release
  question names each unit*, *Units are documented*.
- `tests/test_nits.py` (found at the gate): its check that release and publish never name nits
  matched `units` and `unit_problems` as substrings. It now matches from a word's start.
- `tests/test_config_resolution.py` (found at the gate): its pinned `release` section gains the
  new `unit` key and the resolved `units`, as for any added key.

## As built

- `SHIM_KEYS` gained `unit`, as the spec says; no separate `SHIM_UNIT`. Today's shim tests pass
  unedited.
- A shim naming a unit that doesn't exist is a registry problem, so it holds every unit, as a shim
  with no `unit` does: no unit is the one concerned.
- For the implicit unit, `_tag_unit()` still takes a tag by the glob alone, as `_release_tags()`
  did before units. A named unit's tag needs its anchored pattern (R13). This keeps R2 exact for a
  host's `v1.0.0-rc1`-style tags.
- Release with units and no `--unit` reports the units it passes over, and why, as `held`. It is
  refused only when no unit is left to release.
- `retro.py`'s `RELEASE_SUBJECT_RE` also reads `Release <name> <v>, …`, so a units release commit
  is counted as the plugin's own commit and not as a workaround.

## Work order

1. **Config (R1, R3).** `UNIT_KEYS`, the `_apply_config()` branch, `_resolve_units()` and
   `unit_problems()`, with `release_tag_patterns()` and `_release_tag()`'s `{name}` beside them,
   since R3's overlap check uses the patterns.
   Tests: `test_units_are_read_and_inherit` and `test_bad_units_are_refused`; the latter's
   `release --check` and `publish --check` parts go green in steps 3 and 5.
2. **Membership and per-unit listing (R2, R4, R5, R6, R12).** `change_paths()`, `unreleased()`
   split into `_unit_entry()`, and shims per unit.
   Tests: `test_no_units_is_todays_release` (its JSON half), `test_a_change_belongs_to_the_units_
   its_diff_touches`, `test_each_unit_bumps_from_its_own_changes`, `test_a_bad_impact_blocks_only_
   its_units`, `test_a_change_touching_no_unit_is_listed` and `test_shims_are_due_per_unit`.
3. **Release (R8, R9, R10).** `cmd_release()` over picked units, and `--unit`.
   Tests: `test_release_makes_every_unit_in_one_commit`, `test_release_one_unit`,
   `test_unit_flags_are_refused`, `test_a_failed_unit_step_leaves_main_as_it_was`, and R2's
   commit subject.
4. **Status (R7).** Tests: `test_status_names_each_unit`.
5. **Publish (R11).** Tests: `test_publish_pushes_each_unit` and
   `test_publish_refuses_a_unit_tag_left_behind`.
6. **Retro (R13).** Tests: `test_retro_reads_unit_tags`.
7. **Skills, docs and record (R14, R15, R16).** Work through `READS_CONFIG`, the feature map, the
   REFERENCE paragraph, `checks.md` and `record`.
8. **Gate (R16, R17).** Run the full check once.

## Tests

| Req | Proof |
|---|---|
| R1 | `test_units_are_read_and_inherit` |
| R2 | `test_no_units_is_todays_release`; checks.md *Today's release tests stand*; today's `tests/test_release.py` and `tests/test_deprecations.py` pass unedited |
| R3 | `test_bad_units_are_refused` (parametrised, one case per rule) |
| R4 | `test_a_change_belongs_to_the_units_its_diff_touches` |
| R5 | `test_each_unit_bumps_from_its_own_changes`, `test_a_bad_impact_blocks_only_its_units` |
| R6 | `test_a_change_touching_no_unit_is_listed` |
| R7 | `test_status_names_each_unit` |
| R8 | `test_release_makes_every_unit_in_one_commit` |
| R9 | `test_release_one_unit`, `test_unit_flags_are_refused` |
| R10 | `test_a_failed_unit_step_leaves_main_as_it_was` |
| R11 | `test_release_pushes_the_base_branch_then_each_tag` (with and without `git.push = ["release"]`), `test_publish_pushes_each_unit`, `test_publish_refuses_a_unit_tag_left_behind` (bare-repo remote) |
| R12 | `test_shims_are_due_per_unit` in `tests/test_deprecations.py` |
| R13 | `test_retro_reads_unit_tags` |
| R14 | `tests/test_skills.py` (READS_CONFIG, WAIT, dialog); checks.md *The release question names each unit* |
| R15 | `tests/test_feature_map.py`; checks.md *Units are documented* |
| R16 | the gate, its drift test included |
| R17 | `tests/test_windows.py`; every new test that runs no host shell command is marked `portable`, and the three that do (an `echo >>` or `exit 1` as `after_bump` or `publish`) say why in their docstrings |

## Rollback

`git revert` of the change's commit undoes everything. Nothing is written outside the repo: the
code makes no tag, push or note until a host runs `/sdlc:release` or `/sdlc:publish` behind its
question. A host that has already released with units keeps its `<name>/v…` tags and its
`Release <name> <v>, …` commits. After a revert, `release.unit` is an unknown key warning and its
units' tags no longer match `release.tag`, so that host should first move back to one
`version_files` list, by hand. The tags it pushed stay on its remote. `git push --delete
<remote> <tag>` removes one, and that is the host's call.
