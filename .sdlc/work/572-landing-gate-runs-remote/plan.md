---
id: 572
slug: landing-gate-runs-remote
kind: plan
created: 2026-12-25
updated: 2026-12-25
---

# 572 — A landing gate that runs on GitHub · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `land_remote` and `bisect_remote` in `CONFIG_KEYS["commands"]`, beside
  `round_remote`, each with a comment of its siblings' form (R1).
- `.sdlc/setup.json`: rewritten by `sdlc.py record`, which lists both keys (R1).
- `scripts/run_records.py`: `REMOTE_RE`; `read_gate_attempts()` reads `remote`;
  `pipeline_counts()` passes it through with each gate (R8).
- `scripts/retro.py`: `_gated()`'s `seconds` gains `land_remote`, `check`'s median leaves out
  every attempt with a `remote`; `_gated_text()` names the figure (R9).
- `plugins/factory/scripts/factory.py`: `_gate_step()` picks one of three remotes, generalises the
  fallback's `why`, and writes `Remote: <key>` last before `Build:` and `remote` in the JSON when a
  remote decided (R2–R7); `cmd_gate()`'s and `_run_check()`'s docstrings name the two keys.
- `tests/failed_gate.py`: `IDS_ENV = "SDLC_FAILED_IDS"`, the one name the runner and `conftest.py`
  read; docstring (R12, R15).
- `tests/conftest.py`: `_failed_ids()` reads `IDS_ENV` when set, else the record (R12).
- `tests/remote_gate.py`: `run()` takes a mode (round, full, failed); full and failed dispatch
  `changed=""`, `changed_set=false`; failed reads the ids here through `failed_gate.named()`,
  writes `Failed: <id>` lines into the scratch commit's message, and exits 75 with none; each
  mode's fallback line names its local gate; `shard()` reads `HEAD`'s message and runs `--failed`
  with `SDLC_FAILED_IDS` when it holds `Failed:` lines; `main()` takes `run`, `run --full`,
  `run --failed`, `shard <i> <n>`; docstring (R11, R12, R15).
- `check.sh`: `--remote` alone and `--failed --remote`; usage line; header comment (R10, R15).
- `.sdlc/config.toml`: both keys set, and the `[commands]` comments reworded (R14).
- Docs (R15): `docs/REFERENCE.md` (the `[commands]` block, *Three commands, three questions*, the
  retrospective's `seconds`, the `gate=` kinds), `plugins/factory/README.md` (round and landing
  paragraphs), `plugins/factory/skills/land/SKILL.md` (`gate` bullet), `docs/CONTRIBUTING.md`
  (*The gate*, *The round gate off this machine*), `.sdlc/SDLC.md` (*The gate and the slow gate*,
  *Checks only a person runs*).
- `.sdlc/work/572-landing-gate-runs-remote/checks.md` (new): *gate.yml is the base branch's*
  (R13), *This repo's landing gates run remote first* (R14), *The docs say where a landing gate
  runs* (R15).
- Tests: `tests/test_config_resolution.py`, `tests/test_factory_gate.py`, `tests/test_train.py`,
  `tests/test_land.py`, `tests/test_retro.py`, `tests/test_remote_gate.py`,
  `tests/test_round_gate.py`, `tests/test_modules.py` (`RECORD_NAMES`), and
  `tests/test_patch_round.py` (a patch round never runs `land_remote`).

Reused, not re-derived: `_held_run()`, `REMOTE_FALLBACK_EXIT`, `_base_command()`,
`machine_pool.machine_share()`, `train.bisect_for()` and `BISECT_ENV`, `failed_gate.named()`,
`remote_gate.Gate` and every step of `attempt()`, `round_gate.left_out()`.

## Work order

1. **The keys.** `CONFIG_KEYS`, the config tests, `sdlc.py record`. Stops with `config` reporting
   both and `drift` clean.
2. **The record's reader.** `REMOTE_RE`, `read_gate_attempts()`'s `remote`, `pipeline_counts()`,
   `RECORD_NAMES`; tests on a record of each key and none.
3. **The landing's remote.** `_gate_step()`: `land_remote` at a landing's full gate, the general
   `why`, the `Remote:` line for all three remotes (round's too). Factory gate tests for R2, R4,
   R5, R6, R7, and the base-branch-alone test.
4. **The bisect's remote.** `bisect_remote` at a bisected prefix, told `BISECT_ENV`; factory gate
   tests for R3, R5's bisect fallback and R6's bisect cases (in test_factory_gate.py, not
   test_train.py, as built: test_train.py loads a factory copy of its own, and the gate step is
   `factory.py`'s), train tests for R8's readers (cover, red tip bisected remotely, eject naming
   `bisect_check`), and `_attempt_kind()`'s case in test_land.
5. **The retrospective.** `_gated()` and its line (R9).
6. **The helper and the runner.** `failed_gate.IDS_ENV`, `conftest.py`, `remote_gate.py`'s modes,
   `shard()`'s failed mode, `main()` (R11, R12).
7. **`check.sh`.** The two forms and the refusals (R10).
8. **This repo's config, docs and checks.** `.sdlc/config.toml`, every doc R15 names, `checks.md`
   (R13–R15), then the docs' lists searched again.

## Tests

- R1: `test_land_remote_is_a_commands_key`, `test_bisect_remote_is_a_commands_key`
  (test_config_resolution.py); `test_land_remote_is_read_from_the_base_branch_alone`
  (test_factory_gate.py); `test_bisect_remote_is_read_from_the_base_branch_alone`
  (test_train.py); `test_this_repos_setup_record_is_current`.
- R2: `test_a_remote_landing_gate_holds_one_agent_slot`.
- R3: `test_a_remote_bisect_holds_one_agent_slot_and_is_told_the_red` (test_factory_gate.py, the
  gate run on a prefix through `bisect_for()` stood in).
- R4: `test_a_remote_landing_gate_decides_on_its_own_exit`,
  `test_a_remote_bisect_decides_on_its_own_exit`, each on exits 0, 1, 3.
- R5: `test_a_remote_landing_fallback_is_one_attempt_of_check`,
  `test_a_remote_landing_gate_that_edits_the_tree_fails`, `test_a_remote_landing_75_never_parks`,
  `test_a_remote_landing_fallback_that_waits_past_the_slot_wait_parks`,
  `test_a_remote_bisect_fallback_runs_bisect_check_here` (test_factory_gate.py).
- R6: `test_land_remote_runs_only_where_a_landing_runs_check` (build round, round check,
  `--land --build`, `land_rest`, bisect, leak, `factory.py check`, `sdlc.py gate`), a patch round
  case in test_patch_round.py (`test_a_patch_gate_never_runs_land_remote`),
  `test_bisect_remote_runs_only_where_bisect_check_would` (test_factory_gate.py, a patch case
  included), and `test_round_remote_never_runs_outside_a_round_check` as it is.
- R7: `test_a_remote_round_gate_decides_on_its_own_exit` asserts `Remote: round_remote` right
  before `Build:`; the fallback tests assert no `Remote:`.
- R8: `test_a_remote_tip_gate_covers_the_train_and_lands_gate_full`,
  `test_a_red_remote_tip_is_bisected_remotely`, `test_a_remote_bisect_red_ejects_as_a_local_one`
  and `test_bisect_remote_alone_bisects_nothing` (test_train.py: `bisect_for()` still reads
  `bisect_check` alone); the `remote` case in test_land.py's
  `test_a_landing_outside_a_train_records_its_own_gate`; `read_gate_attempts()` cases for the
  three keys, and `pipeline_counts()` passing `remote`.
- R9: a `land_remote` attempt added to `test_the_pipeline_counts_how_landings_were_gated`.
- R10: test_round_gate.py's five `check.sh` tests named in the spec, and the refused list.
- R11: test_remote_gate.py's `test_a_full_run_dispatches_with_nothing_changed`,
  `test_a_failed_run_carries_the_ids_in_the_scratch_commit`,
  `test_a_failed_run_with_no_ids_pushes_nothing`, `test_each_mode_falls_back_naming_its_local_gate`,
  `test_main_refuses_any_other_arguments`; `test_the_budget_fits_the_gate_timeout` unchanged.
- R12: `test_a_full_run_s_shards_hold_the_whole_suite`,
  `test_a_failed_run_s_shards_run_the_named_ids_alone`,
  `test_failed_ids_come_from_sdlc_failed_ids_when_set`.
- R13–R15: the three `checks.md` sections.

## Rollback

`git revert` undoes all of it. Nothing outside the repo is written by the change itself: the
mirror's `gate.yml` is untouched (R13), so the mirror needs nothing. A remote landing run leaves
only its gate ref, which its own cleanup deletes and the next sweep removes if a kill left it.
Gate records already written with a `Remote:` line stay in landed changes' history; after a
revert, the readers simply ignore the line (an unknown line in an attempt reads as nothing).
