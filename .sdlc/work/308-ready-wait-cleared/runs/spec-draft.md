---
id: 308
slug: ready-wait-cleared
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 308 — A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What the code already gives, checked before designing:

- `ready_wait` runs from *ready* to *landing* (`closing._lead_marks()`). *Ready* is the end of the approver's last run before the landing, from `runs/costs.jsonl`. *Landing* is the earliest `since` in `runs/land-times.jsonl`, which `_record_land()` writes for every landing step. Both come from `metrics.lead_time()`.
- Inside that window there is no factory gate. Build gates end before ready, and landing gates start after it. The only gate that can wait for a slot there is the hand gate (`sdlc.py gate`), which a factory run may take only at `stage: test` (`cmd_gate()`). It records its slot wait as `Waited:` in `build/gate.md`.
- A dialog that names a change's `NNN-slug` is kept in that change's events (`metrics._supervised()`) as an `answer` event with `waited` seconds. That covers the landing's question.
- `factory.py accept` records `build/land-accept.md`, vouched. Before the commit it calls `_record_land("checks")`, so any run of it today becomes the start of the landing. `accept_build()` hashes the uncommitted build only at `stage: test`. At `stage: build` it returns `HEAD`, so a record written during the build would read as stale once the change reaches `stage: test`.
- The train's state (`TRAIN_STATE`, with its `began`) is deleted when the train ends. Nothing on a change's branch records when a train was under way.

Requirements:

**Measuring the wait**

R1. A new `metrics.ready_split(ready, end, timed, slot)` returns seconds for each cause in `READY_CAUSES = ("checks", "asked", "train", "slot", "rest")`:
- `timed` maps `checks`, `asked` and `train` to lists of intervals.
- Each interval is clipped to the window `[ready, end)`. Each instant counts once, for the first cause that holds it, in the order `checks`, `asked`, `train`.
- `slot` is untimed seconds. It is capped at what is left of the window.
- `rest` is the remainder, so the five parts add up exactly to `end − ready`.

`test_ready_split_parts_sum_to_ready_wait` (`tests/test_metrics.py`) fails without this. It uses overlapping intervals of two causes, an interval partly outside the window, and a slot longer than the time left.

R2. `metrics.lead_trailer()` gains an optional split. When given, it writes `wait_checks=`, `wait_asked=`, `wait_train=`, `wait_slot=` and `wait_rest=` after `ready_wait=`, in whole minutes. Without a split the line is exactly what it is today. `parse_trailers()` reads the fields back under `lead`, and `LEAD_PARTS` is unchanged. `test_lead_trailer_writes_the_split_after_ready_wait` fails without this, and the existing `Sdlc-Lead` tests in `tests/test_metrics.py` and `tests/test_archive.py` pass unchanged.

R3. Close writes the split only for a factory change with a known ready mark and a non-empty event list. It builds each cause from records:
- `checks`: the rows of the change's `runs/ready-waits.jsonl` on its branch (R7).
- `asked`: each `answer` event as `[ts − waited, ts]`.
- `train`: the train log (R4), a begin with no end counting as open until the close.
- `slot`: the sum of `Waited:` over `build/gate.md`'s attempts.

A change built by hand, or one with no events, gets no `wait_*` fields: its `rest` would otherwise hide the person's time. `test_close_splits_a_factory_changes_ready_wait` and `test_no_split_without_events_or_by_hand` (`tests/test_archive.py`) fail without this.

R4. The train log, `sdlc-factory-trains.jsonl` in the git common dir (`TRAIN_LOG`, factory.py's):
- `train --begin` appends `{"began": …}`.
- The train's end, `done` or `--stop`, appends `{"began": …, "ended": …}`.
- Core reads it only through `factory_records.train_spans()`, whose constant is pinned to `factory.py`'s.

`test_train_begin_and_end_are_logged` (`tests/test_train.py`) and the pin in `tests/test_modules.py` fail without this.

R5. The retrospective's lead-time view adds `ready_causes`. For each cause it gives the share: the sum of `wait_<cause>` over the changes whose `Sdlc-Lead` carries all five fields, divided by those changes' `ready_wait` sum, with how many changes that is. The report adds one sentence naming each cause's share. A change without the fields moves none of it, and `shares` is computed as today. `test_ready_causes_share_only_changes_with_the_split` (`tests/test_retro.py`) fails without this, and the existing `shares` test passes unchanged.

**Checks cleared before ready**

R6. `accept_build()` gives the same digest at `stage: build` and `stage: test`: the uncommitted build's paths and its `checks.md`. After the commit it gives the commit, as today. `test_a_pass_recorded_at_build_is_current_at_test` (`tests/test_land.py`) fails without this. It records an attempt at `stage: build`, moves the change to `test`, and asserts `landing._accept_state()` reads `PASS`.

R7. A new command, `factory.py precheck <NNN>`:
- **Refusals.** It refuses with exit 1 and writes nothing unless:
  - the change is at `stage: build`,
  - its decision is readable,
  - it has a `checks.md`,
  - its accept record is vouched.
- **Runs the checks only when all are read-only.** When every check passes `landing.read_only_command()`, it runs them through `sdlc.py accept`, the path `cmd_accept()` takes. It records a `PASS` or `FAIL` attempt, vouched, whose `Build:` is `accept_build()`.
- **Otherwise holds them.** When any check fails that test, or the checks can't be read, it runs nothing. It records, vouched, a held attempt on the build as it stands, with the reason, and no verdict line that `read_gate_file()` or `factory_records.gate_attempts()` reads as `PASS` or `FAIL`.
- **What else it writes.** It never writes `runs/land-step.md` or `runs/land-times.jsonl`. For a run, it appends `{"cause": "checks", "since", "until"}` to `runs/ready-waits.jsonl`.
- **Exit codes.** It exits 0 for any attempt it records.

`test_precheck_runs_read_only_checks_and_marks_no_landing`, `test_precheck_holds_a_check_off_the_list` and `test_precheck_refuses_outside_stage_build` (`tests/test_land.py`) fail without this.

R8. `verdicts` (`run_state.loop_state()`), with the decision in and the change at `stage: build`, names `precheck` when the change has a `checks.md` and its vouched `build/land-accept.md` holds no attempt on the build as it stands. Otherwise it names `handback`, as today. `precheck` joins `STEPS` and the factory README's table of loop states. `test_verdicts_names_precheck_before_handback` (`tests/test_factory_loop.py`) fails without this, and so does the existing STEPS/README pin.

R9. The build skill:
- takes the `precheck` step with its own `Bash(...)` rule, run in the background with its JSON read when it exits;
- treats a refusal as a stop for the change, as `handback`'s is;
- says in Step 4 whether the checks passed, failed or were held, and why.

`build_question()`'s run clauses (also used by `seed_question()`) gain the words `its acceptance checks run before stage: test when every command is on the read-only list`. `tests/test_skills.py` (every command has its rule) and `test_build_question_names_the_precheck` fail without this.

R10. Autopilot:
- `AUTOPILOT_STEPS` gains `"precheck": (("precheck", "{num}"),)`, so `build_step()` takes the step and doesn't hold on it.
- `land_batch()` skips `accept` for a change whose accept record is a current `PASS` (`landing._accept_state()`).

`test_autopilot_takes_precheck` and `test_land_batch_skips_a_current_pass` (`tests/test_autopilot.py`) fail without this.

R11. The landing:
- `land_parts()` marks each change's checks `passed: true` when its accept record is a current `PASS`, and `land_shown()` says so under them.
- When every change in the batch that has checks has them passed, `land_question()` asks `its acceptance checks passed as shown, and run again as stacked`. Otherwise it asks today's clause.
- The land skill's Step 3 runs `accept` only for a change whose checks aren't passed.

`test_land_question_says_checks_passed` (`tests/test_land.py`) fails without this.

R12. A change whose record is a `FAIL`, a held attempt, or stale lands as today. Stale means the build or `checks.md` changed since the record. Its checks show unpassed, the question asks today's clause, and `_land_readiness()` puts `accept` in `before`, so `land` refuses until it passes. The train's as-stacked run and `checks_clearance()` are unchanged. `test_a_failed_held_or_stale_precheck_lands_as_today` (`tests/test_land.py`) fails without this.

R13. Docs updated in the same change, each pinned by a test that already exists:
- the `Sdlc-Lead` paragraphs in `scripts/metrics.py`'s docstring and in REFERENCE.md *Metrics*;
- AGENTS.md: what `verdicts` reads, the factory files core reads, and the build's unattended checks;
- the factory README;
- `docs/FEATURES.md` for `precheck`.

`tests/test_feature_map.py` and `tests/test_factory_docs.py` fail without this.

## Design

**Where the wait goes.** Close already has the window `[ready, landing)`. A new pure function in `metrics.py` (R1) divides it, and `closing._lead_line()` passes it the records it gathers in `_lead_marks()` (R3). Each cause has one source:

- `checks`: `runs/ready-waits.jsonl`, a new factory record in the change's folder. It is committed with the change, so history keeps it. `precheck` writes it (R7). The name and the reader (`ready_waits()`) live in `factory_records.py` beside `LAND_TIMES`, pinned to `factory.py`'s constant.
- `asked`: the dialogs that name the change, from the events close already reads. In the window these are the landing's question, and any `decide` question asked at `stage: test`. Both are the person's answer, and the field's name says that much (`asked`, "asking the person").
- `train`: the new train log (R4), state in the git common dir like `TRAIN_STATE`. Any train under way while the change was ready counts. For a change outside the train, that is another change's landing. For a change in it, that is the changes stacked before its own first step.
- `slot`: the hand gate's `Waited:` lines. The hand gate is the only gate a factory change can wait on in this window. It has no timestamp, so it is placed after the timed causes and capped (R1).
- `rest`: everything else. This is a change sitting ready with nobody landing it, and autopilot's wait for a batch to form (its `near` wait).

The order `checks`, `asked`, `train` is only a tie-break for overlaps, which are rare: a second train is refused while one is under way, and `precheck` ends before `stage: test`. All five are written or none are (R3). So `rest` always means the same thing, and the retrospective (R5) compares like with like.

**Checks before ready.** Today a check run before the landing is a landing step. The new run comes before the change leaves the build, so it needs its own command (R7). `precheck` and `cmd_accept()` share one function that runs and records the attempt, which `cmd_accept()` already contains. Only `cmd_accept()` calls `_record_land()`, so `precheck` never moves the landing mark. `accept_build()` hashes the uncommitted build at both stages (R6), so a `PASS` recorded during the build is still current at `stage: test`. Every reader already works through `_accept_state()`:

- `_land_readiness()` drops `accept` from `before`.
- `land_parts()` and `land_question()` show it as passed (R11).
- Step 3 skips it.
- The train still runs the checks again on the stacked commit, as `checks_clearance()` allows today.

`verdicts` stays git-only and process-free. It reads only whether `checks.md` exists and whether the vouched accept record has an attempt on the build as it stands (R8). The read-only judgement runs inside `precheck`, which records a held attempt when it won't run a check, so the loop moves on to `handback` rather than naming `precheck` again. A held, failed or stale record reads as "not passed" wherever it is read, so the landing behaves as today (R12).

**Edge cases.**
- A change sent back by `restart`: its later approver run moves ready, and its rebuild changes the digest. Old `checks` rows are clipped away, and `verdicts` names `precheck` again for the new decision.
- A `decided` builder session at `stage: test` that edits code makes the record stale (R12).
- An ejected change's later landing keeps the earliest landing mark, as today. Its split is untouched.

## Contracts touched

- **Running agent-written checks unattended.** This needs a person's decision. Today no supervised build runs `checks.md` without a prompt: `accept` is "never pre-approved". The train runs a check the person's yes didn't cover only when the read-only list and the approver both clear it. Autopilot runs checks with the read-only list alone (`hold_causes()`, `land_batch()`).
  - This design gives the supervised build autopilot's bar: `precheck`, granted by a rule in the build skill, runs only when every command passes `read_only_command()`.
  - The build's yes names the step (R9).
  - The gate already runs builder-written tests unattended.
  - `accept` itself stays never pre-approved, and no rule grants it.

  The stricter choice is in *Alternatives rejected*. AGENTS.md's factory paragraph is changed to say this (R13).
- **Writes before a WAIT.** No new one. `precheck` runs under the build's yes, which names it. The train log is written by `train --begin` and the train's end, both after the landing's yes or autopilot's. Its rows decide nothing.
- **What `verdicts` reads** ("reads no state file but…", in AGENTS.md and `run_state.py`'s docstring). This adds the vouched `build/land-accept.md` and whether `checks.md` exists. It still runs no process but git (`_tree_hashes()`).
- **What core reads of the factory's files.** Its copies stay in `factory_records.py` alone, under `factory.py`'s names, pinned by `tests/test_modules.py`: `ready-waits.jsonl` and `TRAIN_LOG`. `metrics.py` stays pure, and the reading is in `closing.py`.
- **The metrics contract: extend, never redefine.** `Sdlc-Lead` gains fields, and none changes meaning. `LEAD_PARTS`, `ready_wait` and the shares read as today. A `Close` commit without `wait_*` is unsplit, never 0.
- **A record read as a verdict only while vouched.** The held attempt and `precheck`'s attempts go through `_vouch()` like every accept record. `forged_records()` covers them unchanged.
- **Windows.** New JSONL appends use `newline="\n"`, and there are no new subprocess calls outside `_sdlc()`.
- **Skills.** The build skill's new bash block has its exact rule, and no `if`. The land skill's Step 3 condition reads a field the script gives.

## Alternatives rejected

- **Splitting the wait by asking the person, or by summing transcript gaps.** A transcript has no record of a train or a check run. Only the factory's own records place those.
- **Timing the person's yes from a factory record.** `land-check` is read-only. Recording when the question was asked would be a new write before the land WAIT. The dialog's `waited` already exists in the events close reads.
- **Logging trains into every ready change's folder.** That would keep the record in history, but a landing's yes would then write into changes it never named.
- **`accept` granted in the build skill, or `accept --ready`.** A rule for `accept` would let the supervisor run a stage-test change's checks with no prompt and no read-only guard. A flag can't be told apart by a `Bash(...)` rule.
- **The stricter bar: read-only list plus the approver's judgement** (a `land-checks`-like session at build). It is safer against a harmless-looking command, but adds a paid session per change and a new step for autopilot too. It is the person's choice (see the questions).
- **Sending a failed `precheck` back to the builder.** The intent asks that a failing change land as today, and the landing's review already handles a failure as stacked.
- **Folding the causes into `LEAD_PARTS`.** The shares would then count `ready_wait` twice.

## Verification

- `./check.sh` is green: ruff, formatting, pytest across cores, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_factory_loop.py tests/test_modules.py tests/test_feature_map.py tests/test_skills.py -n auto` passes, with the new tests named in R1–R12 among them.
- `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.

The person's, after landing:
- The next factory change with acceptance checks reports them passed in the build's Step 4. Its landing question reads `its acceptance checks passed as shown, and run again as stacked`, and its `Close` commit's `Sdlc-Lead` carries the five `wait_*` fields.
- The next retrospective names each cause's share of "ready and waiting". It also compares Tier 1's median lead with Tier 2's again (2026-11-22-43's last question), which is for the person to read, not a check.

