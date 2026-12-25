---
id: 561
slug: setup-tunes-settings-from-history
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 561 — Setup tunes a host's sdlc settings from what its history shows · plan

> Written after reading the code the spec names: `retro.py`'s figures, `run_records.py`'s readers,
> `sdlc.py`'s registry, config and allowlist, and setup's skill and tests.

## Files to change

**Code**

- `scripts/retro.py`: `tune()` and `cmd_tune()`, after the retrospective's own command, with a few
  small helpers (one row, the window, each group of rows). Reuses `_pipeline()`,
  `metrics_summary()`, `lead_view()`, `_last_rows()`, `_records_at()`, `_spread()`, `_memoised`
  and `ARCH_LOOKBACK`, and from `sdlc.py` `closed_changes()`, `change_paths()`, `risk_paths()`,
  `factory_enabled()`, `last_retrospective()` and `run_records.read_gate_attempts()`.
  `metrics_summary()`'s group key becomes a helper, `_summary_group()`, so `tune` can count how
  many of a group's changes hold a figure without a second copy of the rule.
- `scripts/sdlc.py`: registers `tune`, and adds it to `HELP_ORDER` and `READ_ONLY`.
- `.claude/settings.json`, `evals/fixtures/set-up/change/.claude/settings.json`,
  `evals/fixtures/product/change/.claude/settings.json`: the new allow rule.

**Skill**

- `skills/setup/tune.md` (new): what a row means, the goal, the three outlets, the order of the
  writes.
- `skills/setup/SKILL.md`: the `tune` argument, three `allowed-tools` rules, the question's
  `<commit>` and preview with seeds, a pointer in Step 5. The `pr-check` offer is said once, to
  stay within 150 lines.

**Docs**

- `docs/REFERENCE.md` (*After an update*), `docs/FEATURES.md`, `docs/PROCESS.md` (setup's node),
  `README.md` (setup's row and paragraph), `docs/CONTRIBUTING.md` (the side-file row), `AGENTS.md`
  (*Setup*, reworded within its present length: the section is at its 400 lines).

**Tests**

- `tests/test_tune.py` (new), on `tests/test_retro.py`'s history builders.
- `tests/test_hand_gate.py`, `tests/test_readiness.py`, `tests/test_evals.py`,
  `tests/test_skills.py`, `tests/test_retro.py`: the assertions the spec names.

## Work order

1. **The command and its keys.** `tune` registered, its `keys` with `value`, `default`, `set`,
   `guards_review` and `note`, the parse failure, the allowlist and its three settings copies
   (R1, R10, R11).
2. **The window and the figures.** The last 30 changes, the row shapes, the Design's table, the
   hand gate, the four figures nothing records, the last report's rows (R2 to R7).
3. **What it never does.** No process but `git`, no write, nothing of the factory's own (R8, R9).
4. **The skill.** `tune.md`, `SKILL.md` and their tests, and the two commits in order (R12 to R18).
5. **The docs** (R19), then `checks.md`'s sections for the prose requirements.

## Decisions made while planning

- **`n` counts what holds the figure.** `metrics_summary()` gives a group's size, not how many of
  its changes hold a stop or rework line, so those rows count the latter.
- **Red round gates** are given as `red`, `builds` and `rate` over the changes that had a round
  gate: a build is none of the four words `of` allows.
- **A list left empty is unmeasured** for `review.sensitive` and `review.irreversible`: no change
  can touch it, and a 0 would read as a finding. So is a machine wait or a time saved that no
  change recorded.
- **`commands.build` and `commands.build_when`** carry the same slow-gate row, as the Design's row
  names both; ship's own run of it, unmeasured, is under `commands.build` alone.
- **The output is JSON with a key or an `overall` row a line**, and each indicator row a
  `[name, unit, value]` triple: indented, this repo's own ran to 62 KB, past what a session's shell
  shows whole. `tune.md` says to read the file the shell saves when it is still too long.

## Tests

| Requirement | Proved by |
|---|---|
| R1 | `test_tune_lists_every_key`, `test_tune_refuses_a_config_that_wont_parse` |
| R2 | `test_every_row_is_measured_or_says_why` |
| R3 | `test_tune_s_figures_are_the_retrospective_s` |
| R4 | `test_tune_reads_the_hand_gate` |
| R5 | `test_what_no_record_holds_is_unmeasured` |
| R6 | `test_host_commands_results_come_from_the_last_report` |
| R7 | `test_the_window_crosses_a_retrospective` |
| R8 | `test_tune_runs_only_git_and_writes_nothing` |
| R9 | `test_tune_reads_nothing_of_the_factory_s_own`, `test_the_hand_gate_admits_by_fixed_weight_alone` |
| R10 | `test_tune_notes_and_guards` |
| R11 | `test_the_allowlist_covers_only_subcommands_that_read`, `test_the_set_up_fixture_is_complete`, `test_every_settings_copy_holds_every_rule` |
| R12 | `tests/test_skills.py`'s parametrised tests, `test_tune_s_side_file_stays_short`, `test_setup_s_skill_stays_under_its_budget`, the `branches` assertion in `tests/test_retro.py` |
| R13 to R16 | `checks.md`, one section each |
| R17 | `test_setup_s_wait_stays_in_its_skill_and_asks_as_before`, `test_every_wait_names_its_preview` |
| R18 | `test_seeds_then_config_make_two_commits`; `checks.md` for the skill's order |
| R19 | `tests/test_feature_map.py`; `checks.md` for the text |

## Rollback

`git revert <sha>` covers the code, the skill and the docs. It doesn't reach a host that reran
setup in between: its `.claude/settings.json` keeps an allow rule for a `tune` command that no
longer exists, which allows nothing. Removing that line by hand is enough. Config edits and seeds a
host committed through `/sdlc:setup tune` are that host's own commits, undone there with
`git revert`.
