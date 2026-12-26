# Build report: 584-spike-on-a-seed, round 1

Change 584 is built and left uncommitted, as required. I made no commits, pushes or stashes, and did not touch the register. The full gate (`factory.py check 584`) is green on the tree as it stands: the remote suite passed, then the plugin validation ran here. The one acceptance check, *The spike is documented*, passes.

## Slices built
1. **Metrics.** `metrics.branch_figures()` sums the transcript entries on a branch from a given time: sessions, elapsed and agent minutes, and tokens deduplicated by message id. It also counts the sub-agents of a counted session. `metrics.spike(..., seeded=)` adds the seed keys: `seed`, `seed_kept`, and `seed_<figure>` sums when any row has figures.
2. **Run records.** In `run_records.py`: `SPIKES`, `SPIKE_RECORDS`, `SPIKE_ROWS`, `SPIKE_ROW_KEYS` and `spike_rows()`.
3. **Close.** `closing._spike_keys()` reads `runs/spike.jsonl` from the branch into `Sdlc-Spike`. It is its own top-level function so `measure_change` stays at 100 lines.
4. **`sdlc.py branch-figures <branch> --since <time>`**, which is read-only and not in `READ_ONLY`.
5. **`factory.py spike <id>`.** Without a mode it reports the spike's state. The modes are `--begin`, `--check`, `--question` and `--end [--discard]`, in a section of their own. `cmd_spike()`'s docstring states the write it makes before the WAIT. The factory's module docstring now names the spike's writes and the rows `open-seed` carries.
6. **Seed and open-seed.** `seed` refuses an id that has a spike open. `open-seed` carries the spike rows into the change once, then removes the spike folders.
7. **Skill.** New `plugins/factory/skills/spike/SKILL.md`, with one WAIT.
8. **Docs.**
   - `docs/FEATURES.md` and `docs/PROCESS.md`.
   - The factory README: the skill bullet, the `.sdlc/reports/spikes/<id>/` listing, `runs/spike.jsonl` in the change folder, and the bullets under *What sdlc reads and writes*.
   - `docs/REFERENCE.md`: the worktree sentence, the `branch-figures` and seed-keys paragraph, and a new row in the filed-notes table.
   - `guide/process.md`, then `sdlc.py record`, which rewrote `.sdlc/setup.json`.
   - `AGENTS.md`: the exception count goes from ten to **Eleven**, the spike's exception is added, and the skills list ends with `spike`.
   - `retro.SKILL_RUNS` classes the skill `"outside"`, because it runs before any change exists and its cost goes into the spike row. Without that, `test_surface.py` failed in the first full gate run.

## Proof each test can fail
Each line says what I broke, and which test then failed on its assertion. Every break was put back with Edit and the test re-run green.
- **R1:** removed `AskUserQuestion` from the skill's `allowed-tools`. `test_every_wait_asks_in_a_dialog` failed.
- **R2:** added a stray `subprocess.run(["true"])` in `--question`. `test_spike_runs_only_git_and_sdlc` failed.
- **R3:** made the state always `open`. `test_spike_state_reads_none_open_and_ending` failed (`('open','keep') == ('ending','keep')`).
- **R4:** made the "building" check never fire. The "taken" case of `test_spike_begin_refuses_each_case_writing_nothing` failed (`0 == 1`).
- **R5:** forced `resumed = False`. `test_spike_begin_makes_the_worktree_on_the_base_tip_and_resumes` failed.
- **R6:** changed the folder name to `"{}-spike"`. `test_a_standing_spike_is_never_a_change` failed (`next_id` moved).
- **R7:** ran the check before taking the pool slot. `test_spike_check_holds_the_pool_and_writes_no_record` failed.
- **R8:** disabled the fence toggle. `test_spike_question_refuses_a_heading_outside_a_fence` failed (`1 == 0`).
- **R9:** skipped the "already held" check before appending. `test_spike_end_finishes_once_however_it_stopped` failed (the section appeared twice).
- **R10:** ignored `--discard`. `test_spike_discard_leaves_the_notes` failed.
- **R11:** used `branch -D` instead of `-d`. `test_spike_end_keeps_a_branch_with_a_commit` failed (exit `0 == 1`).
- **R12:** added an extra key to the row. `test_a_spike_row_holds_only_names_and_numbers` failed.
- **R13:** dropped the `ts >= since` filter. The three `test_branch_figures_*` tests failed. Forcing the transcripts-off branch off made `test_branch_figures_command_reads_this_repos_transcripts` fail.
- **R14:** pointed the refusal at a file that doesn't exist. `test_seed_refuses_a_seed_with_a_spike` failed (`0 == 1`).
- **R15:** disabled the de-duplication. `test_open_seed_carries_a_seeds_spike_rows_once` failed (rows duplicated).
- **R16:** dropped the seed keys from `metrics.spike`. The `test_a_seeds_spikes_*` tests failed. Reading empty rows in close made `test_close_reports_a_seeds_spikes_from_the_branch` fail (`[] == ['Sdlc-Spike: …']`).
- **R17:** `tests/test_feature_map.py` requires the skill entry and its WAIT node. The rest is proved by the `checks.md` check *The spike is documented*, which needs no broken run.

## Named test runs
- `tests/test_modules.py`, `test_registry.py`, `test_factory_spike.py`, `test_factory_seed.py` and `test_metrics.py`: 652 passed.
- `tests/test_surface.py`: 36 passed.
- Earlier in the build: `test_skills.py` with `test_factory_spike.py`, 698 passed. `test_feature_map.py`: 15 passed. `test_defaults.py`: 129 passed. The cross-cutting files (`test_git_reads`, `test_windows`, `test_nothing_local`, `test_factory_docs`, `test_lifecycles`, `test_output_checks`, `test_retro`) passed. Two failures from that run were fixed: `measure_change` was 104 lines, and `cli_spike` didn't sit right after `cmd_spike`.
- Full gate (`factory.py check 584`): green.

## Changes to `plan.md`
- The R14 and R15 tests went into `tests/test_factory_seed.py`, beside the open-seed helpers they reuse, not into the spike's own test file.
- The plan now lists the other test changes:
  - `NOTES_CODE` gains `_spike_brief`, `_spike_question` and `_spike_append`.
  - `test_only_close_and_drop_leave_the_worktree` now allows the spike.
- The plan also lists the `.sdlc/setup.json` rewrite.
- The test map uses the test names as built.

## Doc lists
I searched with `git grep` for every place that restates what the diff grows:
- the writes-before-a-WAIT count;
- the list of factory skills that write;
- the filed-notes table;
- the factory module docstring's writes;
- `branch-figures`;
- `SKILL_RUNS`.

Every place found is updated.

## `notes.md`
Nothing left.

No DECISION lines. Every requirement has a test or a check, so there are no `- UNTESTABLE:` lines.

- PERSON: R13: run one interactive spike, optionally with ultracode, and confirm its transcript entries carry `gitBranch: sdlc-spike/<id>` and that its row has figures, including a workflow sub-agent's tokens, the maintainer.
- PERSON: R9, R10: end one spike with "yes, append and clean up" and one with "no, throw them away"; check the notes, worktree and branch afterwards, the maintainer.
- PERSON: R16: build a seed that had a spike, and at its close check that `Sdlc-Spike` carries `seed=1`, the maintainer.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 584
$ uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_registry.py tests/test_factory_spike.py tests/test_factory_seed.py tests/test_metrics.py
$ uv run --quiet --script scripts/sdlc.py accept 584
$ git grep -n -e "sdlc-factory:spike" -e "branch-figures" -e "Eleven, each" -- README.md docs guide AGENTS.md plugins/factory/README.md
```
