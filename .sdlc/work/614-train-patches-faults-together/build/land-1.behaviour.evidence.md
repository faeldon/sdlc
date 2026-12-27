# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 232e2dfe-88de-429e-9804-ab3dd4b68240
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/614-train-patches-faults-together; ls .sdlc/work/614-train-patches-faults-together .sdlc/work/614-train-patches-faults-together/build; git diff --stat 44ad765a6d5fda1600322a4e22104a7d81a7ce02...HEAD; cat .sdlc/work/614-train-patches-faults-together/checks.md
Exit: 0
Output:
    ## The build skill reports the landing facts

    R17: the build skill's two handbacks report the `landing` that `stage` and `patch-verdicts
    --record` print, as facts, the call left to the person; only an edit of the skill's prose could
    take it out.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "and \`landing\`, as facts (others ready or nearly, shared paths, gate time, load, queue): waiting is the person's call" && tr -s '[:space:]' ' ' < plugins/factory/ski
    ```

    ## The docs name the paired rounds

    R18: the factory README's paragraph and *Mechanism*, the land skill's `patch` step, `AGENTS.md`'s
    line, and the marshal's agent file and prompt describe the pair, its fallbacks and the two-change
    `FAULT`; only an edit of that prose could take it out.

    ```sh
    j() { tr -s '[:space:]' ' ' < "$1"; }
    j plugins/factory/README.md | grep -qF "the two are **paired rounds**: \`train --patch\` opens both" && j plugins/factory/README.md | grep -qF "takes the serial path; a stop, an ejection or \`train --stop\` ends the pair" && j plugins/facto
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/614-train-patches-faults-together; cat .sdlc/work/614-train-patches-faults-together/intent.md; cat .sdlc/work/614-train-patches-faults-together/spec.md | head -150
Exit: 0
Stages: 0 0
Output:
    Test: `test_the_handback_facts_run_nothing_but_git`, which stands in for `subprocess.run` and `subprocess.Popen` and fails on any other program.

    R16. Autopilot's `near()` moves to `factory.py` as `nearly_ready()`, the one rule for both callers. `autopilot.landing_due()` calls it, with no change in what it decides.

    Tests: `tests/test_modules.py` (extended, for where the function lives) and the existing `landing_due` tests in `tests/test_autopilot.py`.

    R17. The build skill reports these facts at its two handbacks: Step 4 of `SKILL.md`, and the report in `patch-round.md`. It reports them as facts and leaves the call to the person.

    Check: the `checks.md` section *The build skill reports the landing facts*.

    **Docs and the evidence rule**

    R18. These docs describe the pair, its fallbacks and the two-change `FAULT`:
    - the factory README's *The train patches in place* paragraph and its *Mechanism*;
    - the land skill's `patch` step;
    - `AGENTS.md`'s line on a train patching in place;
    - the marshal's agent file and its prompt.

    Check: the `checks.md` section *The docs name the paired rounds*.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/614-train-patches-faults-together; git log --oneline -3; cat .sdlc/work/614-train-patches-faults-together/build/land-1.gate.md | head -30; sed -n 150,260p .sdlc/work/614-train-patches-faults-together/spec.md | grep -n -i -E "verification|^R19|run " | head; 
    j() { tr -s '[:space:]' ' ' < "$1"; }
    j plugins/factory/README.md | grep -qF "the two are **paired rounds**: \`train --patch\` opens both" && j plugins/factory/README.md | grep -qF "takes the serial path; a stop, an ejection or \`train --stop\` ends the pair" && j plugins/factory/README.md | grep -qF "the paired rounds it opens (\`_fault_proof()\`, \`_pair_step()\`, \`_set_aside()\`)" && j plugins/factory/skills/land/steps.md | grep -qF "proving two changes pairs their rounds" && j plugins/factory/skills/land/steps.md | grep -qF "\`patch-aside\` (\`train --aside <NNN>\`)" && j AGENTS.md | grep -qF "patches both as paired rounds, gated once at the tip (614)" && j plugins/factory/agents/marshal.md | grep -qF "\`RULING: FAULT <change>, <change>\`, the same, when the red holds two independent faults" && j plugins/factory/agents/marshal.md | grep -qF "Three changes, or one named twice, is refused and bisects" && grep -qF "Where the red holds two independent faults, \`RULING: FAULT <change>, <change>\` names both, at most two" plugins/factory/prompts/marshal.md; echo docs=$?
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "and \`landing\`, as facts (others ready or nearly, shared paths, gate time, load, queue): waiting is the person's call" && tr -s '[:space:]' ' ' < plugins/factory/skills/build/patch-round.md | grep -qF "the \`landing\` the record printed, as facts, as Step 4 of \`SKILL.md\` reports them, the call left to the person"; echo skill=$?
Exit: 0
Output:
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
    2:R19. Every new reader of `EVIDENCE:` lines matches whole lines only, with 596's rule (`_whole_lines()`, `EVIDENCE_MIN`), never a substring test. That covers R2's proof of each change and R9's reader of the red tip.
    68:- **A train patches in place (581), halting on a fourth round, a loop or new terms.** The cap is still `TRAIN_PATCHES` a change, and a set-aside round counts towards it. The terms are unchanged. **The loop rule narrows in one place, said
    70:- **A train round's gate and its reviewers run together (581 R6).** This **changes for the upper round of a pair alone**: it is gated at the tip (R6), for the reason in Design. Nothing lands ungated.
    72:- **One marshal call a failure (596 R8).** Kept: a pair comes from one `fault` call, and neither the rerun nor the set-aside makes another.
    73:- **Autopilot never opens or steps a patch round** (`NO_PATCH_AUTOPILOT`). Only a `TRAIN_PATCHERS` train opens a pair, and `train --aside` refuses under autopilot. Moving `near()` touches `autopilot.py`, which is a sensitive path and aut
    79:- **The scripts run on Windows.** The new writes pass `newline="\n"`, the new git calls go through `_git_call()`, and nothing new is imported at the top of a module.
    88:- **Checking "no common path" on the files the evidence names, before the rounds open** (the intent's first open question). An evidence line names a failing test, not what the fix will touch, so the check would refuse pairs that could ru
    96:## Verification
    99:- `uv run --group dev pytest -q tests/test_train.py -k "pair or fault or aside" -n auto --dist worksteal`: every test R1–R11 and R19 name passes, and none is skipped.
    100:- `uv run --group dev pytest -q tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_run_records.py tests/test_modules.py tests/test_autopilot.py tests/test_factory_loop.py`: the tests for R6, R8's table row and R12–R16 pa
    docs=0
    skill=0

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/614-train-patches-faults-together; N=${SDLC_CPUS:-2}; uv run --group dev pytest -q tests/test_train.py -k "pair or fault or aside or independent or restack_conflict_after" -n $N --dist worksteal 2>&1 | tail -8; uv run --group dev pytest -q tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_run_records.py tests/test_modules.py tests/test_factory_loop.py -k "paired or aside or mend or landing or handback or fault or modules or nothing_but_git or lifecycle" -n $N --dist worksteal 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................                                        [100%]
    33 passed in 200.88s (0:03:20)
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 27%]
    ........................................................................ [ 55%]
    ........................................................................ [ 83%]
    ...........................................                              [100%]
    259 passed in 47.73s

