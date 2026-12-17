# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 734012b1-4914-49b6-b4bb-7b1e97127b9c
Task: review

### Call 1

Command:
    cd .sdlc/work/419-*/ && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 75
Output:
    419-a-reviewer-that-could-not-run-is-asked-again: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 2

Command:
    git diff --stat main...HEAD 2>&1 | tail -20; ls .sdlc/work/419-*/
Exit: 0
Output:
    build
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

### Call 3

Command:
    git status --short | head -20; git log --oneline -3; git diff --stat HEAD~1 | tail -15; cat .sdlc/work/419-*/checks.md
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## Reviewer briefs say what to do when no command runs

    Each of the seven reviewer briefs tells its reviewer to answer `UNRUN:` rather than guess a
    verdict (R15): prose only a revert would take out.

    ```sh
    for r in code security test behaviour ui ux docs; do grep -q 'UNRUN:' "plugins/factory/agents/reviewer-$r.md" || exit 1; done
    ```

    ## The docs name runs/unrun

    `AGENTS.md`, `run_state.py`'s docstring and the factory README name the new file `verdicts` reads
    (R16): prose only a revert would take out.

    ```sh
    grep -q 'runs/unrun' AGENTS.md && grep -q 'runs/unrun' plugins/factory/scripts/run_state.py && grep -q 'runs/unrun' plugins/factory/README.md
    ```

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py tests/test_modules.py tests/test_land.py tests/test_machine.py tests/test_factory_agent.py tests/test_prompts.py -k "changes_verdict or unrun or no_change or change_lines or mend_cause or holds or busy or pin" 2>&1 | tail -15
Exit: 75
Output:
    419-a-reviewer-that-could-not-run-is-asked-again: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py -k "changes_verdict or unrun" 2>&1 | tail -15
Exit: 75
Output:
    419-a-reviewer-that-could-not-run-is-asked-again: the machine's slots stayed short for 301.4s, so the command didn't run

## Run 2

Session: b623b00d-5d9d-478c-ad29-fcb088557448
Task: review

### Call 1

Command:
    cd .sdlc/work/419-*/ && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -120
Exit: 0
Output:
    - **Autopilot.** It mends but never reasks, and that is unchanged. An unrun reply under autopilot is mended once under the whole hold, then stops for the person.

    ## Alternatives rejected

    - **Wait inside the round and re-ask automatically until slots free.** That is an unbounded number of paid sessions with no person present. The mend already gives one automatic try, and the whole-session hold makes that one try certain to h
    - **Go straight to `reask` for an unrun reply.** That stops for the person on every busy afternoon, when one held mend would usually clear it. The intent's O3 is a run that slows down rather than stops.
    - **A share of calls refused (say, half) as the signal.** Any threshold is arbitrary. A reviewer whose `git diff` ran can still judge the diff, and one that can't vouch for its verdict says `UNRUN:`, which the script believes only beside a
    - **Trust an `UNRUN:` line, or the reply's own words, alone.** The intent rules it out: a reply's claim about its commands is never evidence. The stream is.
    - **Write a full evidence record for every reviewer and read the 75s from it.** That is seven committed records a round, with output tails, to answer a yes/no question. The one-line note costs nothing when no reply is unrun.
    - **Run every review session under the whole-session hold when the machine is loaded.** That undoes 363's per-command holds for the common case. Only the re-ask of a starved reply needs the guarantee.
    - **Read a bare CHANGES as PASS, or drop its verdict.** That writes a verdict on the reviewer's behalf, which the constraints forbid.
    - **Raise `COMMAND_WAIT`.** It moves the cliff without removing it, and lengthens every stuck call for every role.

    ## Verification

    - `./check.sh`: ruff check and format clean, pytest all passed with none collected-zero, `claude plugin validate --strict` passes.
    - `uv run --group dev pytest -q tests/test_factory_loop.py -k "changes_verdict or unrun"` and the landing tests named in the plan: all pass.
    - `uv run --group dev pytest -q tests/test_modules.py`: the `factory_records.py` pins pass.
    - `factory.py accept` on the change runs the two `checks.md` sections, each exiting 0.
    - The person's, not a requirement's: on a loaded machine (or with `[machine] slots` set to 1 and a long gate holding it), run a review round with `/sdlc-factory:build` and watch `verdicts`. A reviewer whose calls all exited 75 shows as a `m

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/419-a-reviewer-that-could-not-run-is-asked-again && cat .sdlc/work/419-*/checks.md; cat .sdlc/work/419-*/decisions.md | head -30; head -30 .sdlc/work/419-*/build/round-1.gate.md
Exit: 0
Output:
    Waited: 396.7
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 3

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n "$SDLC_CPUS" tests/test_factory_loop.py tests/test_modules.py -k "changes_verdict or unrun or mend_cause or modules or stop_names" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 49%]
    ........................................................................ [ 98%]
    ..                                                                       [100%]
    146 passed in 21.21s

### Call 4

Command:
    for r in code security test behaviour ui ux docs; do grep -c 'UNRUN:' plugins/factory/agents/reviewer-$r.md; done; grep -c 'runs/unrun' AGENTS.md plugins/factory/scripts/run_state.py plugins/factory/README.md
Exit: none (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that )
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 5

Command:
    for r in code security test behaviour ui ux docs; do grep -c 'UNRUN:' plugins/factory/agents/reviewer-$r.md; done; grep -c 'runs/unrun' AGENTS.md plugins/factory/scripts/run_state.py plugins/factory/README.md
Exit: 0
Output:
    1
    1
    1
    1
    1
    1
    1
    AGENTS.md:1
    plugins/factory/scripts/run_state.py:1
    plugins/factory/README.md:2

