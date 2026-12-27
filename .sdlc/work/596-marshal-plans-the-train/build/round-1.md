# Round 1: build of 596, the marshal plans the train

The marshal is built: a read-only agent that rules on a landing train. It can let the train go on, put back a change, stop the train, or change its order, and the train checks each ruling before acting on it. The full gate passed and the three acceptance checks pass. All the work is uncommitted, and nothing was edited after the last gate run.

## What was built, in slices

1. **The agent and its prompt.**
   - New files: `plugins/factory/agents/marshal.md` (runs on opus, with Read, Grep and Glob only) and `prompts/marshal.md` (parts `plan`, `ruling` and `records`).
   - `run_records.py` gains `MARSHAL_REPLY`, `MARSHAL_CHECKED`, `marshal_path()` and `read_ruling()`.
   - `factory.py` gains the `marshal` role and task in every table, and `agent --task marshal`. It refuses the task unless the train named it, and vouches the reply before writing it.
2. **When the train calls it.**
   - A plan call once two or more changes are live.
   - Four calls on a failure:
     - **(a) round:** a second train round for the same change.
     - **(b) loop:** the same patcher again, or the same pair of changes broken again.
     - **(c) resolution:** a second conflict resolution.
     - **(d) fault:** a gate failure.

     At most one call per failure, in the order d > b > c > a.
   - Each failure row records `{key, cause, hit, after}`, and `last_patch` records the train round amended last.
3. **Acting on a ruling.**
   - CONTINUE goes on to the rules' own next step.
   - PUT BACK ejects with the cause `marshal`.
   - STOP stops for the person.
   - ORDER re-stacks the train, and is refused when:
     - it leaves out a live change or names one twice;
     - it puts a change before a change it depends on;
     - it holds more changes than `[land] batch`;
     - a train patch round is open.
   - FAULT skips the bisect only when every one of these holds:
     - the line it quotes is in the red output;
     - the path it names is edited by this change alone;
     - the red isn't the same evidence as before the last round.
   - No reply means the train goes on as it does today. A reply the ledger doesn't vouch for stops the train.
   - Each call gets a checked record, `runs/marshal-<k>.checked.md`, with an `OUTCOME:` line (`acted, bisect skipped` when an accepted fault skipped the bisect).
4. **Where it shows.**
   - The landing question mentions the marshal from two changes up, in both its long and short forms.
   - The retro counts `marshal` as an ejection cause of its own.
   - Metrics give the marshal its own role line.
   - Docs updated: the factory README (table, models, records tree, *Mechanism*), the land skill's `SKILL.md` and `resume.md`, and REFERENCE.md's causes list.

## Each requirement's broken run

Each break was made with an Edit, the named test went red on its assertion, and the code was put back and the test re-run green:

- **R1:** marshal model set to sonnet → `test_the_marshal_runs_fresh_and_files_a_vouched_reply` red.
- **R3:** vouching skipped → the same test red.
- **R4:** the prompt's instructions dropped → `test_the_marshal_prompt_carries_the_trains_records` red.
- **R5:** plan call due from one live change → `test_with_no_marshal_reply_the_train_lands_as_today` red.
- **R6:** `_order_live` made a no-op → `test_an_order_ruling_restacks_and_gates_again` red.
- **R7:** the leave-out, dependency and batch checks turned off → the ORDER-refusal cases of the same test red.
- **R8:**
  - (a) round trigger off → `test_a_second_train_round_asks_the_marshal_first` (in test_patch_round) red.
  - (b) `_loops` returning False → `test_a_repeated_patcher_and_broken_pair_calls_the_marshal` red.
  - (c) resolution check off → `test_a_second_resolution_calls_the_marshal` red.
- **R9:** `after` set to None → `test_each_failure_records_who_broke_whom` red.
- **R10:**
  - CONTINUE broken by `_marshal_due` ignoring `_call_for` → `test_a_continue_ruling_takes_the_rules_step` red.
  - PUT BACK broken through `fault_cause` → `test_a_put_back_lands_the_rest_without_it` red.
  - STOP broken by removing the halt → `test_a_stop_ruling_stops_for_the_person` red.
  - ORDER: the bug that re-opened the round after a re-stack made `test_an_order_ruling_restacks_and_gates_again` red; it's fixed now.
- **R11:** cancel during the call → `test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun` red.
- **R12:** halting on no reply, and removing the loop's `continue` → `test_with_no_marshal_reply_the_train_lands_as_today` red.
- **R13:** the vouch check off → `test_an_unvouched_ruling_stops_the_train` red.
- **R14:** the `OUTCOME` line dropped → the CONTINUE and quoted-fault tests red.
- **R15:** before the fix, `test_a_marshal_put_back_counts_as_its_own_cause` was red.
- **R16:** marshal mapped to builder in `RENAMED` → `test_a_marshal_session_gets_its_own_role_line` red.
- **R17:** threshold raised to three → `test_the_landing_question_names_the_marshal_for_two_or_more` red.
- **R18:** `RUN_STEPS["marshal"]` emptied → `test_the_marshal_task_is_refused_unless_the_train_named_it` and `test_the_loop_runs_only_its_named_commands` red.
- **R19:** a marshal key added to the state → the R19 test red.
- **R20:** autopilot allowed to patch → `test_autopilots_train_meets_the_marshals_checks` red.
- **R23:** the round pair dropped from `REMOTE_PAIRS` → `test_a_patch_gate_may_run_round_remote` red.
- **R24:** each fault check turned off in turn, and the accepted-fault skip turned off → these four red:
  - `test_a_quoted_fault_skips_the_bisect`
  - `test_a_fault_quoting_a_line_not_in_the_red_still_bisects`
  - `test_a_fault_on_a_path_another_live_change_edits_still_bisects`
  - `test_the_same_evidence_red_after_the_round_bisects`
- **R2, R21 and R22** are acceptance checks in `checks.md` (`marshal-goal`, `marshal-docs`, `round-diffs-cite-d1`). Each fails against the files as they are at HEAD and passes now.

## Tests run

- The seven other touched test files, run on one worker (`test_patch_lifecycle`, `test_train_lifecycle`, `test_land`, `test_retro`, `test_metrics`, `test_prompts`, `test_patch_round`): 1289 passed.
- `test_train.py` runs inside the full gate.
- The first full check was red on four things, all now fixed:
  - Two new state readers weren't listed in the lifecycle tests: `train.order_refusal` now has an entry in `READERS` with a cell per state, and `patch_round._patch_task` an entry in `PASSES_ON`.
  - My new `_bisected` helper clashed with an existing one; it's renamed `_bisect_gates`.
  - A stray `real_processes` marker on the cancel test was removed.
- The final `factory.py check 596` passed on the remote gate (run 51957967140) and validated both plugins. `sdlc.py accept 596` passed all three checks.

## What changed in `plan.md`

- **Files to change:**
  - A change's own paths and size are found through `_own_from()` and `_own_paths()`, leaving out `.sdlc/last-id`.
  - `patch_round`'s gate prompt finds the red record through the train's state.
  - REFERENCE.md's list of causes gains `marshal`.
  - The put-back sentence moved from `SKILL.md` to `resume.md`, to fit the skill's size budget.
  - The test driver gains `file_ruling()`, and its fake `claude` an `exit` entry.
- **A new section, "Built as planned, but":**
  - An accepted ORDER drops the open train round for good.
  - The checked record says `OUTCOME: acted, bisect skipped` when an accepted fault skips the bisect.
  - R8 (a)'s test lives in `test_patch_round`, importing `test_train`.

There is no `notes.md`.

## Docs that restate the lists

I searched the docs (`git grep -n` for the causes, roles, steps and records). REFERENCE.md's ejection causes list was the only one stale, and it now names `marshal`. The factory README's agents table, models paragraph, records tree and *Mechanism* section, and the land skill's step names, are updated above.

## Decisions and findings

- DECISION: [default: spec] Measure a stacked change's size and paths from the commit it stacked on, not from its merge base, and leave out `.sdlc/last-id`. This applies both in the marshal's prompt (R4) and in R24's "only this change edits" check. Going ahead with this unless told otherwise.
  - OPTION: from what it stacked on — shows the change's own work only; before it is stacked this falls back to the merge base
  - OPTION: since its merge base, as the spec says — the spec's wording; but a stacked change then carries the diffs of every change below it, and `.sdlc/last-id` makes every pair of changes overlap
  - WHY: measured from the merge base, every change "shares" a path with every other, so R24's check could never pass and the prompt would show the wrong sizes
- FINDING: the fault call (d) comes before any bisect and takes the failure's one call. So once two or more changes are live, a gate failure never gets a round (a) or loop (b) call. In practice (a) and (b) only come up on kept review lines and on conflicts. The spec's order d > b > c > a allows this, but the person may not expect it.
- A fault below the tip that the train accepts opens a patch round on that change. That round's gate prompt names the tip's red record, by its path in the tip's checkout, since the round's own folder doesn't hold it.

The diff touches `train.py` and `landing.py`, which are `[review] sensitive`, so I wrote no SKIP REVIEW lines and the full panel reviews.

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_patch_lifecycle.py tests/test_train_lifecycle.py tests/test_land.py tests/test_retro.py tests/test_metrics.py tests/test_prompts.py tests/test_patch_round.py
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 596
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596
```
