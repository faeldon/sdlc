I built change 614 and left it uncommitted. The last full check (`factory.py check 614`) passed. Every requirement has a test or an acceptance check, and each test went red when I broke the code it covers. I raised no decisions.

## What I built

1. **A `FAULT` may name two changes (R1, R2, R19).** A ruling naming three changes, or the same change twice, is refused and the red tip is bisected as before. When it names two, `_fault_proof()` gives each `EVIDENCE:` line to the one change it proves: a red from that change's own folder, or a path only that change edits. A line both changes would claim refuses the ruling, and so does a line that proves neither. A change no line proves is left out as unproven. Lines are matched whole and must be at least `EVIDENCE_MIN` long, the same rule the pair's rerun uses.
2. **Opening a pair (R3, R4).** The reading names `patch` on the lower change, with the upper one under `with`. One `train --patch` checks both rounds first, then writes both asks, each with a `PAIRED-ABOVE:` or `PAIRED-BELOW:` line. If the upper round would halt (its cap, a loop, or a marshal `round` call), the lower change is patched alone, as before. Each round's base is its own change's stacked commit.
3. **Running the pair (R5–R11).**
   - The upper round's steps run under `with`, and `train --run` starts both changes' commands in the same group.
   - The upper round never names a gate or a fix: it is gated at the tip, and its done record says `GATE: tip`.
   - Neither round is amended until both are done; then the lower's `patch-end`, the upper's, and one tip gate.
   - If both rounds changed the same path, the upper round is set aside with `train --aside` (a new `aside` state, its code put back) and opens again once the lower change is amended in.
   - A tip still red with a line from the pair's `FAULT` runs the upper round again, once, with no marshal call and no bisect.
   - A stop, an ejection or `train --stop` ends the pair, and each round is then read alone.
4. **An unreadable arbiter reply in a train round gets one mend (R12).**
5. **The landing facts (R13–R17).** `stage NNN test`, and a done patch round outside a train, print `landing`: the other changes ready or nearly ready with the paths they share, the gate's measured time, the machine's load and the gate queue. Gathering them runs only `git` and removes no dead gate ticket. Autopilot now uses the same "nearly ready" rule (`factory.nearly_ready`). The build skill reports these as facts and leaves the call to the person.
6. **Docs (R18).** These now describe the pair:
   - the factory README's paragraph, Mechanism, record layout, patch-step table and two lists of train flags;
   - REFERENCE.md;
   - PROCESS.md's patch-round diagram, which gains the `aside` state;
   - the land skill's `patch` step and AGENTS.md's line;
   - the marshal's agent file and prompt.

Bugs and gaps I fixed along the way:
- A set-aside round reopened before the changes below it had restacked. It now waits for every change below it.
- I had moved `@memo_call` off `cmd_stage` by accident. It is back.
- The build skill's `SKILL.md` went past its 31,500-byte limit. To fit, I wrote the new Step 4 text tightly and shortened the "what's ready" paragraph's landing instructions to "as above".
- Pinned lists I brought up to date: the loop's named commands, the train steps, the tests that keep real processes, the state readers, the stage list, and the recorded prompt copies (`marshal-fault` changed, `patch-paired` is new). I read both prompt diffs.

Changes to my own tests:
- R7: the first version stayed green with the code broken. Its "none amended early" check could never fail. The upper round now has a reviewer asking for a change, so it is still arbitrating when the lower is done.
- R8 and R11: these failed with a StopIteration and a ValueError instead of an assertion. Both now assert.
- The R11 ejection now happens before either builder runs, for the reason in the finding below.

`plan.md` is still the empty template; I didn't write a plan. `notes.md` has one line, about the problem in the finding.

## Tests run by name
- The 614 tests in `test_train.py`: 20 passed.
- All of `test_train.py` earlier: 460 passed, 1 failed (the list of the loop's commands, since fixed).
- `test_patch_lifecycle.py`: 14 passed.
- `test_patch_round.py`, `test_run_records.py`, `test_modules.py`, `test_lifecycles.py`, `test_skills.py`, `test_feature_map.py`: 992 passed together.
- `test_prompts.py`: 113 passed.
- `test_train_lifecycle.py`: 43 passed.
- `test_stage_lifecycle.py` and `test_git_reads.py`: 69 passed.
- The two `test_land.py` tests: 2 passed.
- The autopilot and handback tests: 9 passed.
- Both `checks.md` blocks pass when run by hand.

## Breaking the code (each test went red on its assertion, then green once restored)
- R1: `PAIRED_FAULTS = 3` → `test_a_fault_naming_three_changes_falls_back[three]` (outcome `acted`, not `fell back`).
- R2: the "proves both" refusal made unreachable (`len(hits) == 3`) → `test_a_two_change_fault_proves_each_change_alone` (a line both changes hold proved 001).
- R3: `_patch_halt` skipped in `pair_open` → `test_a_pair_that_would_halt_takes_the_serial_path[cap]` (`with` was `003-cc`).
- R4: the upper round's base set to the commit below its own → `test_a_pair_builds_each_round_on_its_own_stack` (`bad-b.txt` and `cc.txt` differed).
- R5: the pair's plans run one after the other instead of joined → `test_a_pairs_run_plan_joins_its_groups` (2 groups) and `test_the_loop_runs_a_pairs_steps_in_one_group` ("together").
- R6: the upper round allowed its own gate → `test_a_round_paired_below_is_gated_at_the_tip` (`('check', True)`).
- R7: the lower round amended while the upper still ran → `test_independent_faults_are_patched_together_and_gated_once` ("no gate between the two amends").
- R8: `_shared_paths` returns nothing → `test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again` (no `patch-aside`).
- R9: `_pair_rerun` never fires → `test_a_red_tip_after_a_pair_runs_the_upper_round_again` (a marshal call instead of a gate).
- R10: `_shared_paths` returns every path either round changed → `test_a_restack_conflict_after_a_pair_resolves_as_serial` (a `patch-aside` appeared).
- R11: a stopped lower round taken before the done upper one → `test_a_pair_ends_on_every_way_out[stop]` (the done round wasn't amended first).
- R12: the once-only guard removed → `test_a_train_rounds_unreadable_arbiter_reply_is_mended_once` (`('mend', False)` instead of `('stop', True)`).
- R13: the "nearly ready" condition inverted → `test_handback_prints_what_landing_now_weighs`.
- R14: the train-round exclusion removed → `test_a_patch_rounds_done_prints_what_landing_now_weighs`.
- R15: `drop=True` → `test_the_handback_facts_run_nothing_but_git` ("the reading removed nothing").
- R16: autopilot's `nearly_ready` call inverted → the autopilot landing tests ("waits for 009").
- R17, R18: proved by the `checks.md` sections *The build skill reports the landing facts* and *The docs name the paired rounds*, not by a broken run.
- R19: `EVIDENCE_MIN` dropped from `_pair_rerun` → `test_fault_evidence_is_a_whole_line_of_its_length` (`rerun('FAIL')` returned `002-bb`).
- R20: the full check passed.

No SKIP REVIEW lines: the diff touches `train.py` and `landing.py`, which are on the sensitive list.

- FINDING: The train can't put back or eject a change whose train round left code edits uncommitted, for example a round that stopped on its third red gate. `train._put_back()` ignores `landing._amend_record()`'s refusal, so `runs/land-step.md` stays dirty and `git reset --keep` refuses. `--eject` then exits with "couldn't put <change> back", and `--stop` reports it as a problem. This was already true before 614 (581's own test of a running round checks only the exit code). It's noted in `notes.md` as a change of its own.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614
$ uv run --quiet --group dev ruff format --check .
$ git grep -n "train --aside" -- docs plugins/factory/README.md plugins/factory/skills AGENTS.md
$ git grep -n "PAIRED-BELOW\|patch-<k>.aside.md\|GATE: tip" -- docs plugins/factory/README.md
$ git grep -n "\-\-patch\` and\|and \`--aside\`\|\`--aside\`" -- plugins/factory/README.md
$ git grep -n "FAULT <change>, <change>" -- plugins/factory/agents plugins/factory/prompts
```
