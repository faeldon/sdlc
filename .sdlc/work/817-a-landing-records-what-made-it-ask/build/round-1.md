# 817 — build, round 1

Round 1 is built and left uncommitted in the worktree. A landing's `Sdlc-Landed` line now records what made it ask, as `signals=`, just before `gate=`. The landing also skips three git reads it never used. The full gate (`factory.py check 817`) is green, and every requirement's test went red when I broke its code. I also wrote this report to `build/round-1.md`.

I finished three things the earlier session had left:
- **Proof break put back.** The break from the last proof was still in the code, and I restored it.
- **One retro fix.** A host's retrospective no longer lists the `cases` kind.
- **Gate fixes.** The first full run was red on four tests. I fixed three. The fourth, a gate-queue test, passed locally and on the rerun.

## Slices built

1. **What the question showed (R1).** `land-check --asking` writes each asked change's distinct signal kinds into its `LAND_SHOWN` entry as `kinds`, in `SIGNAL_KINDS` order. `read_shown()` still reads an entry with no `kinds`, or with `kinds` of any other shape.
2. **The train keeps each member's reading (R2, R3).**
   - `train --begin --by person` copies `kinds` from the shown record onto each member entry as `signals`.
   - A missing or unreadable record gives `signals: null` with one fixed `signals_unread` why (`train.begin_signals()`).
   - `train --begin --by autopilot --signals NNN=<kind>,…|none` takes the loop's own reading. A missing change, a malformed item or an unknown word each gets a fixed why.
   - `--signals` without `--by autopilot` is refused, and nothing is written.
3. **Autopilot passes its reading (R4).** `land_batch` adds `--signals` pairs built from the kinds `land-check` read (`autopilot.begin_signals()`). `TRAIN_COMMANDS["begin"]` names them.
4. **The trailer field (R5, R6, R7).** `land_message()` writes `signals=` after every field it already wrote, so `gate=` is still last once `land --close` adds it:
   - `none` for `by=auto`.
   - `unknown` outside a train or with no reading. The body then gets a fixed paragraph, `Landing signals unrecorded: <why>.`
   - Otherwise, the kinds joined by commas.

   A relanded change taken again by a person's train has the field and its why rewritten along with its `by=` (`_signals_set()`). Pull-request and direct-train landings carry the field through the same message.
5. **The metrics reader (R8).** `metrics.LANDED_SIGNALS` copies `SIGNAL_KINDS`, and a test pins the two together. `metrics.landed_signals()` reads the field as a list of kinds, `[]` for `none`, or None for no field, `unknown`, or a word outside the kinds.
6. **The retrospective (R9, R10).** The pipeline's landing figures gain `signals`, and the report prints a `Landing signals:` line after `Landings gated:`. The figures are:
   - `raised`: a count for each kind.
   - `clearing`: a running count of what would have had nothing left to ask as kinds are removed one at a time, at most 7 steps. Each step takes the kind that clears the most, and a tie goes to the earlier kind in factory order. Where no single kind clears another change, the step takes the best pair.
   - `none`, `unrecorded` and `n`.

   A host with no skills' cases gets no `cases` key in `raised` (see the second decision).
7. **The dropped reads (R11–R14).**
   - `train --begin` calls `parking.ready(main, paths=False)`, so git is asked for no change's paths or overlaps.
   - `_behind_base()` returns before reading the merge base, diff and paths while a change is fewer than `[land] behind` commits behind.
   - `change_entry` reuses the parts `land_signals` already read, and reads them again only after a probe ran.
   - A suite test compares the entries with a reference that still reads the old way.
8. **Bounds (R15).** Each bound's comment now names its measured figure.

   | Bound | Was | Measured | Now | Rule |
   |---|---|---|---|---|
   | `TRAIN_GIT_BOUND` | 494 | 485 | 485 | exact |
   | `READING_GIT_BOUND` | 255 | 254 | 267 | + 5% |
   | `STEP_GIT_BOUND` | 171 | 170 | 187 | + 10% |

   The spec says "plus their comments' margins, wherever the figure falls". The last two figures barely fell, so both bounds rose; see the finding and first decision.
9. **Docs (R16).** `signals=` is described in:
   - `scripts/metrics.py`'s docstring
   - `docs/REFERENCE.md`: *Metrics*, and the retro's `signals` figures
   - `plugins/factory/README.md`
   - `docs/FEATURES.md`

   `checks.md`, *The field is documented*, holds those files to it and names no `$SDLC_BASE`.

I also changed one piece of test infrastructure. `tests/round_gate.py` now gives `tests/test_land.py` its own trigger entry that includes `tests/train_helpers.py`, because R5's through-close test builds its trains with those helpers. `tests/test_round_gate.py`'s expectation for a `train_helpers.py` round is updated to match.

## Tests added, and what each broken run showed

- **R1:** I dropped `kinds` from `cmd_land_check`'s `write_shown` call. `test_the_shown_record_keeps_each_changes_signal_kinds` went red (`[] == ['finding', 'checks']`). `test_a_shown_entry_without_good_kinds_reads_as_before` covers the old shapes.
- **R2:** I made `begin_signals` treat every entry as holding no kinds. `test_begin_by_person_records_the_kinds_its_question_showed` went red on its kinds, nothing and smell cases.
- **R3:**
  - With the refusal disabled, both cases of `test_begin_refuses_signals_not_by_autopilot` went red.
  - With the words left unchecked, `test_begin_by_autopilot_records_the_kinds_the_loop_passed` went red on the order.
- **R4:** I removed `begin_signals` from `land_batch`'s argv. `test_land_batch_passes_begin_the_kinds_land_check_read` went red on the argv.
- **R5:** I withheld the entry in `_land_commit` and removed the `by=auto` rule. `test_a_landed_commit_records_the_kinds_that_made_it_ask` (10 cases) and `test_each_landing_in_a_train_records_its_kinds_through_close` went red.
- **R6:** I removed the `_signals_set` call in `_relanded_by_person`. `test_a_relanded_change_records_the_kinds_the_persons_question_showed` went red (`'none' != 'checks'`), and so did `test_only_the_persons_train_records_a_relanded_landing_as_theirs`.
- **R7:** I withheld the entry. `test_the_pull_request_gate_runs_the_leak_scan_and_pr_rest_alone` and `test_a_direct_train_lands_each_change_with_no_pull_request` went red.
- **R8:**
  - Removing the unknown-word filter turned the `finding,smell` case of `test_landed_signals_reads_what_a_landing_recorded` red.
  - A reordered tuple turned `test_the_landed_signal_kinds_are_the_trailers` red.
- **R9/R10:**
  - I broke each rule in turn: reversed the tie order, removed the pair branch, miscounted `none`, and removed `no signal recorded`. Each break turned its retro test red (5 of 6).
  - Picking kinds in raised order turned the greedy test red (`('finding+checks', 2) != ('shown', 1)`).
  - Leaving `cases` in a host's `raised` turned `test_a_hosts_retrospective_never_mentions_the_cases` red.
- **R11:** I called `ready(main)` without `paths=False`. `test_begin_asks_git_for_no_changes_paths` went red because `_changed_paths` was called for `002-bb`.
- **R12:** I removed the bound check. `test_a_change_below_the_bound_is_never_compared_with_its_base` went red on the `merge-base` calls it saw.
- **R13:** I wrote `if True:` in place of the reuse. `test_a_change_entry_reads_its_parts_once_but_after_a_probe` went red (`[2, 2, 2]`).
- **R14:** I set the bound to its value + 100. `test_the_reads_dropped_change_no_signal` went red on the entry comparison.
- **R15:**
  - With `parking.ready(main)` back, `test_the_step_memos_change_no_step` went red: 491 git processes against 485.
  - With R12's and R13's reads back, `test_a_green_train_of_three_gates_once` stayed green at 254/170, because its drive never reaches `change_entry` (see the finding).
- **R16:** `checks.md`, *The field is documented*, proves it. I ran it by hand under `sh -e` and it passed.

I put back every break with Edit and reran its test green.

## Tests run

| Tests | Result |
|---|---|
| `tests/test_autopilot.py` | 236 passed, then one trailer line fixed later |
| `test_land`, `test_land_question`, `test_land_checks`, `test_land_base` | 454 passed, 12 failed on old trailer endings; all 12 updated and passing |
| `test_train`, `test_train_gate`, `test_train_marshal`, `test_land_pr`, `test_land_direct_train` | 346 passed |
| `tests/test_train_lifecycle.py` | 44 passed |
| `tests/test_retro.py` | 496 passed, 1 failed; passes after the `cases` fix |
| `test_modules`, `test_metrics`, `test_feature_map`, `test_nothing_local`, `test_windows`, `test_skills` | 1825 passed |
| `tests/test_round_gate.py` | 70 passed |

`plan.md` is still the unfilled scaffold that `new` wrote. I wrote no plan, and there is no `notes.md`.

## Decisions

- FINDING: R15's check names `test_a_green_train_of_three_gates_once` as failing if the dropped reads come back. It doesn't, because the span it counts never reaches `change_entry`'s reads. With R12's and R13's reads put back, its counts are still 254/170, about where the old bounds (255/171) already sat. Only `TRAIN_GIT_BOUND`, which R11's cut lowered, guards the cuts; R12 and R13 are held by their own tests.
- DECISION: [default: spec] Follow R15 as written, with `READING_GIT_BOUND` and `STEP_GIT_BOUND` at 267 and 187 (the measured figure plus the comments' margins), even though the figures barely fell. Going ahead as built unless told otherwise.
  - OPTION: 267 / 187, as built — follows the approved spec's words; loosens the two guards by 12 and 16 calls for nothing
  - OPTION: keep 255 / 171 — the guards stay as tight as before; departs from R15's "plus their margins"
  - WHY: the spec expected the figure to land anywhere ("wherever the figure falls"), and the looser bound costs only slack
- DECISION: [default: spec] Leave `cases` out of the retro's `signals.raised` in a repo with no skills' cases (`sdlc.has_cases()`). This keeps a host's retrospective silent about them, as 170 R11 and `test_a_hosts_retrospective_never_mentions_the_cases` require, though R9 says "each of `LANDED_SIGNALS`". Going ahead with the omission unless told otherwise.
  - OPTION: omit `cases` where the repo has none — keeps 170's rule; a host can never raise that kind anyway
  - OPTION: list every kind everywhere — follows R9 to the letter; breaks a standing invariant test
  - WHY: the skills' cases are this plugin's own, and the existing test holds a host's retrospective to that

No `- BUILT:` lines: the ledger has no D-numbered answer, and R1's revise was already in the approved spec. No `- UNTESTABLE:` or `- PERSON:` lines. No `- SKIP REVIEW:` line, because the diff touches sensitive paths (`landing.py`, `train.py`, `autopilot.py`).

## Evidence

- **R15 break restored.** I put `ready(main, paths=False)` back. `uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step tests/test_train.py::test_begin_asks_git_for_no_changes_paths`: 2 passed.
- **Lint.** `uv run --group dev ruff format .` reformatted two files, then left everything unchanged. `ruff check .`: all checks passed.
- **Reruns after the fixes.**
  - `tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases`: 1 passed.
  - The retro tests selected by `-k "signal or clearing"`: 7 passed.
  - `tests/test_round_gate.py`: 70 passed.
  - The gate's red tests rerun together, `test_gate_queue.py`'s memory-pressure test among them: 73 passed.
- **First full gate.** `factory.py check 817` went red on the remote with four failures:
  - the round gate's unnamed `train_helpers.py` load
  - the retro's raised-keys order
  - autopilot's `signals=unknown` trailer line
  - `test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue`, which passed locally and on the rerun

  I fixed the first three.
- **Second full gate.** It ended `✔ Validation passed`. A third run said "this code already passed an earlier check (2027-01-01T15:27:01Z) … nothing ran", exit 0. After my last proof break was put back with Edit, a run said the same, so the tree matches what passed.
- **R15 measurement.** I ran `test_a_green_train_of_three_gates_once` from a temporary copy of the test, with both bounds at 0 and a print added. It showed `READ 254 STEP 170` with R12's and R13's reads put back. I restored the test file from its copy, and the bounds read 267/187 again.
- **Doc searches.**
  - `git grep -n "Sdlc-Landed"` and `git grep -n "train --begin"` over README.md, docs/, the factory README and the skills: every place that lists the trailer's fields now names `signals=` before `gate=`.
  - `git grep -n -- "--impact"`: the one other restatement of a begin flag, which lists no flags in full.
  - `git grep -n "Landings gated\|LANDED_GATES"`: the retro line is described once, in REFERENCE.md, which now names `signals` and its `cases` exception.
- **Acceptance check.** `checks.md`'s check, pulled out with awk and run under `sh -ec`: passed.
