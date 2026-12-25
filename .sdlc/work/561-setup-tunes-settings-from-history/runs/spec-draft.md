---
id: 561
slug: setup-tunes-settings-from-history
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 561 — Setup tunes a host's sdlc settings from what its history shows · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Tests are in a new `tests/test_tune.py` unless another file is named. A requirement on prose names a `checks.md` section, since only a deliberate revert breaks it.

**The command**

R1. `sdlc.py tune` prints JSON whose `keys` lists every key of `CONFIG_KEYS` not in `RETIRED_KEYS`, once each. Each has its resolved `value` (as `load_config()` gives it), its `default`, and `set`, whether the host's file names it. `test_tune_lists_every_key` fails if a key is missing, listed twice, or has a value unlike `load_config()`'s. With a config that won't parse, `tune` says why and exits 1.

R2. Every figure is one row in one of two shapes. A measured row has `figure`, `value`, `n` above 0, and `of` (`attempts`, `changes`, `landings` or `rows`). An unmeasured row has `figure`, `value` null, `n` 0 and a non-empty `unmeasured` saying why. `test_every_row_is_measured_or_says_why` walks every row in a repo with no closed change and in one with factory and hand-built changes. It fails on a row that is neither shape, or on a 0 standing for nothing recorded.

R3. The first version's figures are those in the Design's table, under the keys it names or under `overall`. `test_tune_s_figures_are_the_retrospective_s` builds a history holding round, round-check and landing gates, machine waits and use, depths, stops and rework. It fails if a row differs from what `_pipeline()`, `metrics_summary()` or `lead_view()` gives over the same changes.

R4. `commands.check` has the hand gate's seconds and slot waits, from each closed change's `build/gate.md` through `run_records.read_gate_attempts()`. `test_tune_reads_the_hand_gate` fails if a hand-built change's attempts are missing, or if an attempt with no `Waited:` line counts as a wait of 0.

R5. Four figures are always unmeasured, each with its reason: the seconds of a builder's own check runs, the seconds of ship's own run of `check`, the seconds of ship's run of `commands.build`, and slot waits per command. `test_what_no_record_holds_is_unmeasured` fails if one is absent or has a value.

R6. `retro.indicators` shows the rows the last retrospective's report holds, through `_last_rows()`. `retro.evidence` and `retro.test_times` are unmeasured, saying that no report keeps their output, or that the key is unset. `test_host_commands_results_come_from_the_last_report` fails if indicator rows in a committed report don't show, or if either of the other two has a value.

R7. The figures cover the last 30 closed changes (`ARCH_LOOKBACK`), across retrospectives. `window` gives how many there are, how many the factory built, how many were built by hand, and the first and last names. `test_the_window_crosses_a_retrospective` fails if a change closed before the last retrospective is left out, or a 31st is read.

R8. `tune` writes nothing, runs no host command and starts no process but `git`. `test_tune_runs_only_git_and_writes_nothing` sets every host command key to one that leaves a file, records every process started, and compares the tree, the refs and the git common dir before and after. It fails on any other process, a git command that reaches a remote, or any difference.

R9. `tune` reads neither the factory's settings nor its machine history. `test_tune_reads_nothing_of_the_factory_s_own` plants both files and fails if the output changes. `test_the_hand_gate_admits_by_fixed_weight_alone` (`tests/test_hand_gate.py`) adds `scripts/retro.py` to the files that may not name the history.

R10. A key's entry has `guards_review`, true for the keys the Design lists, and a `note` in two cases. `commands.land_rest` has one while `round_check` is set and it isn't. `review.sensitive` has one while it is empty and the factory is enabled. `test_tune_notes_and_guards` fails if a flag is wrong, or a note is missing in its case or present outside it.

R11. `tune` is in `READ_ONLY`, so `ALLOW_RULES` offers it, and this repo's `.claude/settings.json` and the two evals fixtures that hold the rules gain its rule. `test_the_allowlist_covers_only_subcommands_that_read` (`tests/test_readiness.py`) names it. `test_the_set_up_fixture_is_complete` (`tests/test_evals.py`) fails without the fixture's rule, and `test_every_settings_copy_holds_every_rule` fails if any of the three files lacks one.

**The skill**

R12. `/sdlc:setup tune` reads a new side file, `skills/setup/tune.md`, in place of `drafts.md`. The existing parametrised tests in `tests/test_skills.py` fail if the file is unnamed, holds a WAIT, or runs a command with no rule. `test_tune_s_side_file_stays_short` fails past 70 lines. `test_setup_s_skill_stays_under_its_budget` keeps its 150. The `branches` assertion in `tests/test_retro.py` names both side files.

R13. `tune.md` gives the goal, changes done faster without weakening review, and three outlets: a config edit that works on its own; a seed for a change to the host's code, carrying any config key that needs that code; and a `/sdlc:bug` line for a gap in the plugin. Check: `checks.md`, *The prompt names its goal and three outlets*.

R14. `tune.md` says a config key naming a command the base branch doesn't have goes only in the seed for that code, never in this run's config edits. Check: `checks.md`, *A key never lands ahead of its code*.

R15. `tune.md` says a proposal that would lighten a review is labelled `lightens review:` with what is no longer checked, in the proposal and in the question's preview. Check: `checks.md`, *A lighter review is shown as one*.

R16. `tune.md` says that with nothing worth changing, setup says so, asks nothing and writes nothing. Check: `checks.md`, *Nothing to change writes nothing*.

R17. Setup keeps one WAIT, and its question's wording is unchanged. With seeds, `<commit>` also names them as `file <ids> as "File <ids>"`, and each seed is in the yes options' preview exactly as it will be appended. `test_setup_s_wait_stays_in_its_skill_and_asks_as_before` still passes. `PREVIEW_NAMES` for setup gains `seed`, so `test_every_wait_names_its_preview` fails without it.

R18. After the yes, the seeds are committed first by `inbox-commit`, then the config edits by `setup-commit`: two commits, neither holding the other's paths. `test_seeds_then_config_make_two_commits` runs both commands in that order in a scratch repo and fails if either commit holds another path. It also pins that `inbox-commit` refuses while the config edit is uncommitted, which is why the order matters. Check for the skill's order: `checks.md`, *Seeds are filed before the config is written*.

**The docs**

R19. `docs/REFERENCE.md` (*After an update*) describes `tune`'s output and `/sdlc:setup tune`. `docs/FEATURES.md` has a `tune` entry, and `docs/PROCESS.md`'s setup node names the new calls. `README.md`, `docs/CONTRIBUTING.md`'s side-file row and `AGENTS.md`'s *Setup* paragraph say what changed. `tests/test_feature_map.py` checks the maps' shape and AGENTS.md's limits. Check for the text: `checks.md`, *The docs name tune*.

Nits taken in: none

## Design

**Where it lives.** `tune(home, cfg)` and `cmd_tune(root)` go in `scripts/retro.py`, beside the figures they reuse. `sdlc.py` registers the command, as it does `retro`, and adds it to `HELP_ORDER` and `READ_ONLY`. `tune()` runs under `_memoised`, whose docstring names its users and gains this one.

**The window.** The retrospective counts since the last retrospective, which may be a day ago. Settings are structure, as hotspots are, so `tune` reuses `ARCH_LOOKBACK`. It lists closed changes with `closed_changes(read=False)`, then reads only the last 30, from the `Close` commit before them, so a long history isn't read whole. With no base branch or no closed change, every history row is unmeasured, saying which.

**The figures.** `tune()` calls `_pipeline(home, changes, None)`, `metrics_summary()` and `lead_view()` once each and picks from their output. It prints no change's own numbers.

| Under | Figures | From |
|---|---|---|
| `commands.check` | round gate seconds and waits, a round check's included; landing gate seconds and waits; the gate's cores used against its share | `gates.window`, `use.steps.gate` |
| `commands.check` | hand gate seconds and waits; a builder's own check runs and ship's own run (unmeasured) | `build/gate.md`; none |
| `commands.round_check` | its seconds and waits; changes a landing's gate then put back | `gates.window.round_check`, `round_check` |
| `commands.land_rest` | landings by how they were gated; `check`'s and `land_rest`'s median seconds; the estimate of seconds saved | `landing.gated` |
| `commands.build`, `commands.build_when` | a landing's slow gate, cores used against share; ship's run (unmeasured) | `use.steps.build`; none |
| `review.sensitive` | factory runs at full and light depth; changes touching the list as set now | `depth`; `change_paths()` with `risk_paths()` |
| `review.irreversible` | changes touching the list as set now | the same |
| `metrics.stop_allowance` | stops against target, by tier and way | `metrics_summary()` |
| `retro.indicators`, `retro.evidence`, `retro.test_times` | as R6 | `_last_rows()` |
| `overall` | lead time by way, its shares, and idle and ready time by cause; machine waits by step and cause; waits per command (unmeasured); red round gates; prompts and stops; rework within a change | `lead_view()`, `machine`, `red_gate`, `metrics_summary()` |

A key with nothing in the table has `figures: []`. The reference says that means this version has no figure for it, which isn't the same as unmeasured.

**Cores against share stand in for measured fit.** The intent names the machine history's measured fit. That file is the factory's, in the git common dir, and a test already forbids core to name it. What each step used is also committed with its change and read by `run_records.py`, so `tune` prints cores used against the share given. A gate using far fewer cores than its share is the sign of a test command that doesn't read `SDLC_CPUS`.

**Two notes state a fact the values alone don't show.**

- `commands.land_rest`: with `round_check` set and this unset, a round check's gate is never reused, so a landing's gate runs `check` whole.
- `review.sensitive`: with none listed, every factory run reviews at full depth. A first entry deepens the changes touching it and lets every other run review at the light depth. An edit that looks like more review can therefore be less.

**`guards_review`** is true for `commands.check`, `round_check`, `land_rest`, `build` and `build_when`; `docs.review`, `policy`, `context` and `reviewed`; `review.sensitive` and `irreversible`; and `cases.scope` and `run`. It says that changing the key can change what a review or gate checks, never that a given edit does. That judgment is the model's, and it is labelled for the person (R15).

**The skill.** Step 0 runs as today, `restart_first` included. With the argument `tune` it reads `tune.md` instead of `drafts.md`. A repo with no `.sdlc/config.toml` is told to run `/sdlc:setup` first. `tune.md` then:

1. Runs `sdlc.py tune` and says in a few lines what a row, `unmeasured`, `guards_review` and `note` mean.
2. Gives the goal and the outlets. The model reads the host's task files and tests to judge what a key would need. Each proposal cites its figure and `n`.
3. Reads the register, so a seed already there is named and not filed again. New ids come from `next-entry --count`.
4. Drafts each seed as an `[idea]` entry: the figure, the code to write, and the exact config lines that land with it.
5. Goes to Step 4 in `SKILL.md`.

**After the yes.** `inbox-commit` refuses while any other path is uncommitted, and `setup-commit` commits only the paths it is given. So the seeds are appended and committed first, then the config is edited, recorded and committed as Step 5 does today. If `inbox-commit` refuses, setup says what it printed and that the seeds are in the register uncommitted, then goes on with the config edits, which stand alone by R14. With seeds and no config edit, `record` and `setup-commit` don't run. With config edits and no seed, `inbox-commit` doesn't.

**Plugin gaps.** Setup prints the `/sdlc:bug` line for the person to type, naming nothing about the host. That skill has its own question before anything public is sent.

**Line budgets.** `SKILL.md` is at its 150-line limit and gains three `allowed-tools` rules, so the same change trims it. The `pr-check` offer, said in both Step 0 and Step 6, is one place. `AGENTS.md`'s Architecture section is at its 400-line limit, so its *Setup* paragraph is reworded within its present length.

**Boundaries.**

- **Always:** cites a figure with its `n`, or says unmeasured.
- **Asks first:** every config edit and every seed, in setup's one question.
- **Never:** edits host code, edits `.sdlc/factory.toml`, sends anything to the plugin's repo, pushes, or runs a host's command to get a figure.

## Contracts touched

- **Setup's WAIT.** Its one yes now also approves the seeds shown with it. The heading and question wording stay, and nothing is written before it. **This widens what the yes covers,** so it is the person's to approve here.
- **Only `inbox-commit` commits the register on its own.** Kept: setup calls it, and `setup_writable()` still excludes everything under `work_rel()`.
- **`READ_ONLY` runs with no prompt.** Kept by R8: git reads only, no network, no host command.
- **`allowed-tools` stays narrow.** Setup gains rules for `tune`, `next-entry` and `inbox-commit`. The last one writes, and runs only after the WAIT.
- **Mechanism vs. judgment.** The script prints figures and two facts. It never proposes, ranks or scores a setting.
- **Core and the factory.** Core still doesn't read the machine history. `tune` doesn't read the factory's settings, so `[machine] slots` isn't in its output.
- **One reader of a run's records.** Kept: every record is parsed in `run_records.py`.
- **Prescriptions need a reason.** `tune.md` is new prose. The figures are the script's, so the prose holds only the goal, the outlets and the order of the writes, which no fact or built-in gives.
- **`.claude/settings.json` is a sensitive path here,** so this change gets the deep review.

## Alternatives rejected

- **A prompt alone, telling the model where to look.** Gathering the figures is the same every run, so it is the script's. Prose that says what to read is what the simple-harness direction removes.
- **One change for core and the factory.** Core never reads the factory's settings. The factory's half is its own seed.
- **Removing something instead.** Dropping `round_check` and `land_rest`, or deriving them, would leave fewer levers to explain. But only the host can say how its tests split, and `retro` can't stand in for `tune`: it runs host commands and covers only its own window.
- **Handing the seeds to `/sdlc:idea`.** It would leave setup's WAIT alone, but only a person can start that skill, so each seed would cost another command and another question.
- **Committing the config before the seeds.** A refused `setup-commit` would leave the config edit uncommitted, and `inbox-commit` would then refuse too.
- **A nudge from `retro` or `status`.** No host has run `tune`, so any threshold would be a guess.
- **Adding test times to the retrospective's report so `tune` can read them.** It changes a committed report's contents, which the intent didn't ask for.
- **A description of each key in the output.** `docs/REFERENCE.md` ships with the plugin and already says what each key does.
- **`setup-commit` refusing a config key whose command doesn't exist.** A command is free text for `sh`, so the script can't tell reliably. The rule is in the prompt and the person sees the diff.

## Verification

Run from the change's worktree:

- `uv run --group dev pytest -q tests/test_tune.py`: every test passes.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_skills.py tests/test_readiness.py tests/test_evals.py tests/test_feature_map.py tests/test_hand_gate.py tests/test_retro.py`: all pass.
- `uv run --quiet --script scripts/sdlc.py tune`: JSON covering this repo's last 30 closed changes. `commands.check` has gate rows with an `n`, a builder's own check runs read unmeasured, and `git status` is the same before and after.
- `uv run --quiet --script scripts/sdlc.py drift`: nothing to report.
- `./check.sh`: green.

The person's, never a requirement's check:

- `/sdlc:setup tune` in a session started with `claude --plugin-dir` on the worktree, in a repo with some closed changes. Its proposals cite figures, its question lists each path and seed, and a no writes nothing.
- `sdlc.py run-cases` for the setup case, which a change to setup's files calls for. It is a paid run.

