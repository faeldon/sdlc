# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8df9fbc9-df77-4f06-bc9c-f21abb4ff9d6
Task: review

### Call 1

Command:
    cd .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 0
Output:
    ## Contracts touched

    - **Exactly one WAIT, the script's question and preview, 2–4 answers, each yes option carrying its preview** (AGENTS.md, *Invariants*, Skills). The build skill keeps its one WAIT. The question and both previews stay the script's (`build_que
    - **`factory.py agent` is the one place the factory runs `claude`, and `child_env()` builds every session's environment.** Both still hold: the flags go into the three existing argv builders, and the environment change goes into `child_env(
    - **Writes before a WAIT.** No new one. `start` still writes only what it wrote before. `fable` runs after the yes.
    - **Records read as verdicts only while vouched; agents that edit are watched.** The builder has `Write`, so both new records are vouched, and an unvouched one is read as absent. An agent can't put itself on Fable or change a resumed sessio
    - **Autopilot's calls are its own, and it never acts on what the person didn't say.** It gains one more "never" (R13, R15). `autopilot.py` is on `[review] sensitive`, so this change gets the deep review.
    - **Base-branch-only config.** `[effort]` follows `mode`, `[models]` and `[machine]`: a change can't raise its own agents' effort.
    - **Narrow `allowed-tools`.** One new rule, for a command that writes only in the change's folder, and only after the yes.
    - **Setup's drift.** `FACTORY_KEYS` lists only keys being dropped, so a new key needs no entry there. No `defaults/` or `templates/` file changes, so `sdlc.py record` is not owed.
    - **Windows.** Every new write passes `newline="\n"`, and no new subprocess is added.
    - **What a host already has.** `costs.jsonl` only gains keys, and its readers ignore unknown ones. One existing meaning does change: **an approving hold's `RUN:` digest**. A hold recorded before this lands asks again once instead of startin

    ## Alternatives rejected

    - **Fable as a change's own setting** (an intent frontmatter key, or a `[models]` entry on the change's branch): an author or an agent could set it without any question naming it, and the base-branch rule exists to prevent exactly that.
    - **The instruction as a supervisor-ledger line** (`instruct --points model:NNN/fable`): the ledger "never acts and decides nothing", so a line in it that started paid sessions would break that rule. The instruction is the `fable` record th
    - **The sensitive builder as a fixed rule in the script with no key:** a host that finds `high` too dear for its sensitive paths could not lower it. The case is a key with a script-fixed test.
    - **No `--effort` flag for "the model's default":** the person's `CLAUDE_CODE_EFFORT_LEVEL` or settings would still reach the session unshown, which is the problem the intent names. Explicit `medium` is the default of the models the factory
    - **Switching a resumed session to Fable or a new effort:** it clears the session's cache, and the intent forbids it.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/454-factory-effort-by-rule-and-fable-on-the-persons-word && D=.sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word && cat $D/checks.md && head -40 $D/build/round-1.gate.md && git status --short | head -30
Exit: 0
Output:
        Hosts not read for: hooks (1), skills (17)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/holding.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_factory_seed.py
     M tests/test_holding.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/454-factory-effort-by-rule-and-fable-on-the-persons-word/

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py -k "effort or fable or resumed or preview or question or hold" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 54%]
    ...........................................................              [100%]
    131 passed in 21.51s

### Call 4

Command:
    grep -n "^argument-hint\|factory.py fable\|yes, on Fable\|DISABLE_WORKFLOWS\|record it first\|as direction words" plugins/factory/skills/build/SKILL.md | head -20; grep -n "sensitive-builder\|session-start.jsonl\|runs/fable.md\|DISABLE_WORKFLOWS=1\|--model fable\|yes, on Fable\|factory.py fable NNN\|without asking" plugins/factory/README.md | head -20; grep -c "starts a session on Fable" AGENTS.md
Exit: 0
Output:
    27:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable *)'
    134:Fable), `recommended` and its reasons, `why`, for Step 2's `yes, on Fable`. Never pass the flag
    492:`fable.offered`,** the question offers `yes, on Fable` as well: first, after `Recommended:` and its
    495:`preview`. `yes, on Fable`, chosen or typed, and a typed `yes, on Fable, <words>`, are a yes on
    496:Fable, the words after it the direction: never read `on Fable` as direction words.
    539:**After a yes that named Fable** (a question asked with `--model fable`, or `yes, on Fable` on a
    540:restart), record it first, before `restart`, `write-spec`, `stage` or `hold`; for a seed, right
    544:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable <NNN>
    888:(its diff, or a path its intent or spec names: the `sensitive-builder` key) and any session on
    895:which a headless session spends without asking, so no factory session runs on it unless you said
    896:so in a question that named it: `/sdlc-factory:build NNN --model fable` (the question and preview
    897:show the builder on Fable), or `yes, on Fable` on a restart's question, which the script
    900:recommendation otherwise. After that yes, the person-only `factory.py fable NNN` (refused in an
    908:`CLAUDE_CODE_DISABLE_WORKFLOWS=1`, so an ultracode setting of yours starts no workflow agents the
    986:  runs/session-start.jsonl      each new session's id, role, model, effort and model_from, a row
    990:  runs/fable.md                 FABLE: <round>, the first round of a run you put on Fable, written
    1125:# sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
    1129:auto = true                                # a batch with no risk signal lands without asking
    1420:`CLAUDE_CODE_EFFORT_LEVEL`, and it sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. It starts from `host_env()`, which leaves out the plugin's own virtual
    1

