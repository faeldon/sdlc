---
id: 546
slug: major-release-is-the-persons-decision
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 546 — A major release is the person's decision, never added up from changes · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

Code:

- `scripts/run_records.py`: `IMPACT_WAS` (`major` → `breaking`) and `impact_now()`, the one reading
  of the old name; `change_risk()` reads a saved signal through it. Not named `read_impact`, which
  the factory's `landing.py` has, since `tests/test_modules.py` refuses a name defined in both.
- `scripts/sdlc.py`: `IMPACTS`, `BUMPS`, `load_change()`, `cmd_ship()`, `_tracker_change()`,
  `next_version()`, `_change_record()`, `closed_changes()`, `release_due()`, `release_notes()` with
  `release_note()` (one line), `late_notes()` (the merge) and the two headings, `next_major()` in
  `_release_plan()`, `TEMPLATE_READS`, `cli_status()`'s `fixing` (R19), and the config comment.
  Reused: `_section()`, `_direction_text()`, `a["holding"]`.
- `scripts/closing.py`: `_landed_late()` takes the one-line helper and `_notes_of()` the merge.
- `scripts/retro.py`: `_work_class()` and `_growth()` test `("breaking", "minor")`.
- `scripts/metrics.py`: `requirements()` (R18), and the docstring on an old `major`.
- `plugins/factory/scripts/factory.py` (`IMPACTS`, `IMPACT_RE`, which still matches `major`),
  `landing.py` (`read_impact()`, `persons_impact()`, the signal), `autopilot.py` (a comment).

Docs, skills and prompts: `guide/process.md`, `docs/REFERENCE.md`, `templates/direction.md`,
`docs/FEATURES.md`, `docs/CONTRIBUTING.md` (the tracker's vocabulary), `docs/PROCESS.md` (read,
and unchanged: its "one major" is a release),
`README.md`, `skills/ship`, `skills/release`, `skills/status`, `skills/retro`,
`plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md`,
`plugins/factory/agents/approver.md`; then `.sdlc/setup.json` by `sdlc.py record`.

Tests: `tests/test_release.py`, `test_release_units.py`, `test_release_pull_request.py`,
`test_retro.py`, `test_archive.py`, `test_sdlc.py`, `test_setup_lifecycle.py`, `test_bugs.py`,
`test_metrics.py`, `test_land.py`, `test_train.py`, `test_train_lifecycle.py`,
`test_autopilot.py`; and this folder's `checks.md` (new).

## Work order

1. **The name, end to end in core.** The reading in `run_records.py`, `IMPACTS` in both scripts,
   every point the spec's table names in `sdlc.py`, ship's refusal, the tracker's vocabulary,
   `retro.py`, and the feature map's entry the gate asks for.
2. **The version and when one is due.** `next_version()`, `release_due()`.
3. **The notes.** The groups in `release_notes()`, then a late change's line in `closing.py`.
4. **What the person sees.** `next_major`, the template's prompt and `TEMPLATE_READS`.
5. **The factory.** The approver's line, a train already begun, the signal, autopilot's weight.
6. **The two nits.** `metrics.requirements()`, `status`'s bugs.
7. **Docs, skills and prompts**, `checks.md`, `sdlc.py record`.

## Tests

- R1: `test_train.py::test_factory_impacts_match_sdlcs`, `test_feature_map.py`.
- R2: `test_release.py`, a change closed with `impact: major` and a trailer that says it, read by
  `unreleased`, `release --check` and `closed_changes()`; `test_retro.py`, `impacts`, the work
  class and the growth row.
- R3: `test_land.py` (the approver's line, a train begun before), `test_autopilot.py` (a saved
  signal), `test_sdlc.py` (a shipped, unclosed change).
- R4: `test_sdlc.py`, the refusal with the file's bytes kept, and the rerun once shipped.
- R5: `test_archive.py`, sync swaps `impact: major` and leaves `impact: high`.
- R6, R8: `test_release.py`'s parametrized cases and `release_due()`; `test_release_units.py`.
- R7: `test_release.py`, `--version` to 1.0.0 and 3.0.0, and one no greater refused.
- R9: `test_retro.py`, its major tests untouched and a `breaking` change in a minor release.
- R10, R11: `test_release.py`, the whole text in three cases, and the tag, commit and changelog;
  the pull request's body in `test_release_pull_request.py`.
- R12: `test_release_pull_request.py`, approved notes with and without the heading.
- R13: `test_release.py` (each null case, a filled section, units) and
  `test_release_pull_request.py` (the key unchanged).
- R14: `test_setup_lifecycle.py`.
- R15: `test_land.py`, `test_train.py`, `test_autopilot.py`, moved to `breaking`.
- R16, R17: `checks.md`, *The docs name breaking* and *No skill offers major*; the drift test.
- R18: `test_metrics.py`. The rule only decides whether the list is plain, as the factory's
  `_plain_section()` does; a list that still holds an `R<n>` item is read as before. R19: `test_bugs.py`.

## Rollback

`git revert <sha>` covers the code and docs. It doesn't cover:

- **A change shipped as `impact: breaking` before the revert.** The old script reads that value as a
  problem and blocks the next release. Its history can't be edited, so before a revert, release
  those changes, or put the value back into `IMPACTS` with the revert.
- **A release made meanwhile.** Its tag and notes stay as they were made.
- **An issue's `impact: breaking` label.** The old script doesn't manage it; remove it by hand with
  `gh issue edit <n> --remove-label "impact: breaking"`.
