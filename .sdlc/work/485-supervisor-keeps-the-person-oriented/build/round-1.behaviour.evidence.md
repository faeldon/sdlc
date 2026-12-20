# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c37b025e-72a1-4472-8ade-a119201e947b
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented; ls .sdlc/work/485-*; cat .sdlc/work/485-*/intent.md; ls .sdlc/work/485-*/build; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 75
Output:
    485-supervisor-keeps-the-person-oriented: the machine's slots stayed short for 303s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented; ls .sdlc/work/485-*; cat .sdlc/work/485-*/intent.md; ls .sdlc/work/485-*/build; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
      is the factory's.

    ## Constraints

    - An instruction never acts on its own: anything that must stop a run still goes through `hold`.
    - The person's words never go on a command line: through the words file, as today.
    - Old ledger rows still read; nothing is migrated in place.
    - No new script command, and no test of the prompt's wording.

    ## Open questions

    - ~~Is `--until` kept as plain words only, or dropped from the command with its old rows read as
      words?~~ Resolved: dropped; old rows keep and show their `until`, and an old `lands:` line still closes on landing (spec R6, R7)
    - ~~How does a rank change read in the ledger: a new row per re-rank, the latest winning?~~ Resolved: an `instruct --set` row per change, the latest winning per field, the line keeping its id (spec R5)
    - ~~Does the hook's output name the file and the open ranked lines, or only the file?~~ Resolved: the file's path and the open lines in rank order, silent in an agent's session (spec R12)
    round-1.directed.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented; cd .sdlc/work/485-*; cat build/round-1.directed.md; grep -n "R2\b" -A12 spec.md | head -50; cat checks.md; cat build/round-1.gate.md | head -20; cat build/round-1.files
Exit: 0
Output:
        ........................................................................ [ 40%]
    ffb113b76ec72bfa1fbb4690098ec8ed2d5087aab05852699944100f71e9b5d3  AGENTS.md
    e0482e4efb307d26e1c14522fa9d77247804a837c903077a87d5d208e5b36dec  docs/FEATURES.md
    8e1b0b901619bb93d0805830588bd9afb23bc3faaa143b9327c2f69937e6f498  docs/REFERENCE.md
    b137904f54749a27566509f8754c950d8e0f9ae2b831ffb6b21c41b4a714eeb3  plugins/factory/README.md
    2c8bc3d6b29aa085190471966068e0cbfb6d914fd9ac43cff6aefa79e0a620fb  plugins/factory/hooks/hooks.json
    c16c46094f1ff8f0f118831d28fab33c99e8ad22dd4a14a656e97dc7fa5b7c98  plugins/factory/prompts/orienting.md
    64b2d68cde02d22ee60c7f7ac16b7045dad3980c988051134ba2c96bb8bd31dd  plugins/factory/scripts/factory.py
    5f777234c53feb587e5a96c7b17ab32fe495d20ad717aeefc9ebabcfa2b10afe  plugins/factory/skills/build/SKILL.md
    632d8ad44e2b008b4ab3b54beefda2eaf4a41b6fe7af58071f5f59becbfdb3d5  plugins/factory/skills/land/SKILL.md
    7d656c19c6078c50909fb73c6f3348e531d8bf4b9ea54c25d7b7faeaa65e00d6  scripts/board.html
    027a52091f3e1fac5a0734af4897b848634b6c8058bdfbb92641e74a519aa78d  scripts/board.py
    e32943f4cb7ac681c6816942a1775ef706ba03b119c10e5707904c86e8987c5d  scripts/factory_records.py
    f4bc79ac576b3b6474baafdead7354e488a2b1b7cef7bff49657d461b1fe7bff  scripts/sdlc.py
    677e84d3446563bd1fe2b431e3e37e62f5774004651b1783d0c6fa683b674203  tests/test_board.py
    c1134d1696a7c74a83bc7439148c365ad748c84d74f35758f04f5b22791aa552  tests/test_modules.py
    3c5b7e4a35372368b07043e7d71db2060d379b64979a8197e8820e72d2dfc1fb  tests/test_prompts.py
    c0dc92fe3c2d6a07340567bf25d55848d3529657a1f0c499b13e7d54c8da6044  tests/test_skills.py
    dcf7b0685976c9c951121be96498d5503fd9afeadb5e114dc9422e57f464dda7  tests/test_status.py
    61889aafd290cbd590578b734cad7c61c854ac2075a1bbf44f806b93210550b1  tests/test_supervisor.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented; grep -n -i "one change or several\|split\|together" plugins/factory/prompts/orienting.md
Exit: 0
Output:
    68:### One change or several
    71:supervisor decides whether the work is one change or several. Keep parts together when they would
    72:pass or fail together: one review reads them whole, and one landing ships them. Split only where
    75:reason to split, and small related parts, nits among them, stay grouped. A split is cheaper than it
    76:looks: landing joins what was split back into one train when their timing lines up, so a split
    92:- The changes in flight and where they really are: whether landing together settles a conflict

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented; grep -n "^## Attempt\|^Verdict\|^Scope\|^Exit\|^GATE" .sdlc/work/485-*/build/round-1.gate.md; sed -n 60,82p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    7. Releases.

    An unranked instruction can change a pick at any rank (*Standing instructions*, below); it never
    moves a rank of its own.

    ### One change or several

    The other side of landing is the start: before filing a seed or drafting an intent, the
    supervisor decides whether the work is one change or several. Keep parts together when they would
    pass or fail together: one review reads them whole, and one landing ships them. Split only where
    one part's open calls, contract or sensitive-path risk, or need for the person's eyes at landing
    would hold the others back, so the rest can move while that part waits. Size alone is never a
    reason to split, and small related parts, nits among them, stay grouped. A split is cheaper than it
    looks: landing joins what was split back into one train when their timing lines up, so a split
    costs reviews and stops but not gates. The supervisor says which it chose, and why, when it shows
    the person the seed or the intent.

    ### Landing now or waiting

    Whether to land a ready change now, alone, or wait for others to land with it is a judgment, never

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented; uv run --group dev pytest tests/test_prompts.py -q -n 1 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 34.74s

## Run 2

Session: 2893b680-4eff-46ab-a883-d91029ea4299
Task: mend
Replaced: 4919476c79d9b820

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/.sdlc/work/485-supervisor-keeps-the-person-oriented && ls -R . | head -50 && cat intent.md && git log --oneline -5
Exit: 0
Output:
      is the factory's.

    ## Constraints

    - An instruction never acts on its own: anything that must stop a run still goes through `hold`.
    - The person's words never go on a command line: through the words file, as today.
    - Old ledger rows still read; nothing is migrated in place.
    - No new script command, and no test of the prompt's wording.

    ## Open questions

    - ~~Is `--until` kept as plain words only, or dropped from the command with its old rows read as
      words?~~ Resolved: dropped; old rows keep and show their `until`, and an old `lands:` line still closes on landing (spec R6, R7)
    - ~~How does a rank change read in the ledger: a new row per re-rank, the latest winning?~~ Resolved: an `instruct --set` row per change, the latest winning per field, the line keeping its id (spec R5)
    - ~~Does the hook's output name the file and the open ranked lines, or only the file?~~ Resolved: the file's path and the open lines in rank order, silent in an agent's session (spec R12)
    d7c1e31a File 2026-12-20-27
    1e3c53f0 Update 2026-12-20-26
    2faee325 File 2026-12-20-26; Retire 2026-12-20-20
    7f725888 Update 2026-12-20-25
    eb27f6e7 File 2026-12-20-25

### Call 2

Command:
    cat spec.md | head -150; cat build/round-1.gate.md | head -30; cat checks.md; cat reviews/round-1/behaviour.md | head -60
Exit: 0
Output:
    # 485 — The supervisor keeps the person oriented: where things stand and what's next, led by the person's ranked instructions · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    I checked each of these assumptions in the code on the base branch:
    - **The ledger.** The supervisor ledger is `sdlc-factory-supervisor.jsonl` in the git common dir, holding `line` and `close` rows. `factory.py` reads it with `read_instructions()` and `instruction_state()`, and core reads it through pinned
    - **Agent sessions load the factory's hooks.** Every session `_claude()` starts carries `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`, `factory.py` ~10424). Each one loads the factory plugin through `--agent sdlc-factory:<role>`.
    - **Hooks today.** The factory has no hooks file. Core's one hook is pinned by `test_sdlc_loads_nothing_from_plugins`, which reads only the repo root's `hooks/`.
    - **The prompts folder.** `tests/test_prompts.py` asserts that every `plugins/factory/prompts/*.md` is a key of `factory.PROMPT_PARTS`, the prompts the script sends to agents.

    The prompt's requirements (R16 to R28) are each checked by a `## ` section of the change's `checks.md`, using `test -f` and `grep -q` only. These are acceptance checks under the process doc's *Acceptance*: they run at landing and never join

    ...
    </persisted-output>

### Call 3

Command:
    sed -n 20,200p spec.md
Exit: 0
Output:
      - an older reader reports a `set` row as one problem line and skips it, which happens only in a mixed install, since the two plugins release together;
      - nothing is migrated, and nothing closed reopens (R7);
      - both copies change together, pinned by R9.
    - **`instruct` records and never acts; the person's write; refused in an agent's session.** `--set` and `--close` refuse in an agent's session the same way. `--hook` writes nothing. R15 pins that `start`, the hold and the landing ignore the
    - **What a how-to-check may name.** The intent says nothing guards it, so `instruct` stores it unread (R4). The supervisor follows it in the person's session, where every command still runs behind Claude Code's own permission prompts and th
    - **The person's words never go on a command line.** The words and the check words each go through a file under `.sdlc/reports/`, which ignores itself, and no flag takes text (R6).
    - **Writes before a WAIT.** `instruct` and `--set` are the person's own asked-for writes, as `instruct` is today. None joins the eight.
    - **Core never runs `factory.py`.** Core only reads the ledger through `factory_records.py`, and the hook is the factory's own.
    - **The plugin's one hook.** Core's `hooks/hooks.json` is untouched, and `test_sdlc_loads_nothing_from_plugins` still holds. `sdlc`'s manifest has no `hooks` key, so its cached copy never loads `plugins/factory/hooks/`. The factory's one ho
    - **Nothing about a project.** `orienting.md`'s example uses neutral names and numbers (R23).
    - **Windows.** The hook runs `uv run --script` exactly as core's does. `--hook` prints through `_utf8_streams()`, and test files are written with `newline="\n"`.
    - **Autopilot's own-code guard.** `FACTORY_OWN` already covers `prompts/`. `hooks/` stays out, since no step of a run executes the factory's hook. No guard changes.

    ## Alternatives rejected

    - **Keeping `--until` as plain words.** The words say when an instruction ends, and the person marks it done. A second free-text field would duplicate them. Old values still read and show.
    - **Reading old `lands:` rows as words only.** That would reopen lines a landing already closed in the one repo using instructions.
    - **A re-rank as a new `line` that closes the old one.** It changes the id the person knows the line by and repeats the words. A `set` row keeps the id.
    - **Renumbering the others when one rank moves.** That is the script deciding order. Ties sort by id instead.
    - **Dropping `--names`.** `start`, the seed start and `released` use it to show the person's words beside the change they are about. Making it optional is enough.

### Call 4

Command:
    head -40 build/round-1.gate.md; echo ----; cat checks.md
Exit: 0
Output:
    ## One change or several

    R30 (added by D2): beside the landing judgment, the judgment of whether work is one change or
    several before a seed is filed or an intent drafted; only a revert of the wording could fail it.

    ```sh
    grep -qx "### One change or several" plugins/factory/prompts/orienting.md &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'before filing a seed or drafting an intent' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'pass or fail together' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'only where' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'open calls' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'contract or sensitive-path risk' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "need for the person's eyes at landing" &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'hold the others back' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'size alone is never a reason' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'small related parts' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'stay grouped' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'joins what was split back into one train' &&
    tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'costs reviews and stops but not gates'
    ```

### Call 5

Command:
    grep -nE '^(GATE|## Attempt|Verdict|Scope|Exit|Command)' build/round-1.gate.md; cd ../../..; git status --short | head -30
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_skills.py
     M tests/test_status.py
     M tests/test_supervisor.py
    ?? .sdlc/work/485-supervisor-keeps-the-person-oriented/
    ?? plugins/factory/hooks/
    ?? plugins/factory/prompts/orienting.md

### Call 6

Command:
    uv run --group dev pytest tests/test_prompts.py tests/test_supervisor.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 51%]
    ....................................................................     [100%]
    140 passed in 8.87s

### Call 7

Command:
    W=$PWD; S=$(mktemp -d); cd "$S" && git init -q . && git -c user.email=a@b -c user.name=x commit -q --allow-empty -m init && mkdir -p .sdlc/reports && printf 'Get 010 landed\nbefore the demo\n' > .sdlc/reports/instruction.md && printf 'run ../other/check.sh\n' > .sdlc/reports/instruction-check.md && uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct --rank 1; echo "exit $?"; printf 'standing: no deploys\n' > .sdlc/reports/instruction.md; uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct; echo "exit $?"; uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct --list; echo "exit $?"; uv run --quiet --script "$W"/plugins/factory/scripts/factory.py instruct --hook; echo "exit $?"; echo "$S"
Exit: 0
Output:
    {
      "refusals": [
        "instruct is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    exit 1
    {
      "refusals": [
        "instruct is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    exit 1
    {
      "instructions": [],
      "problems": []
    }
    exit 0
    exit 0
    <tmp>/tmp.rMxJ1oH3Cz
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented

### Call 8

Command:
    W=$PWD; S=<tmp>/tmp.rMxJ1oH3Cz; cd "$S" && F="$W"/plugins/factory/scripts/factory.py; printf 'Get 010 landed\nbefore the demo\n' > .sdlc/reports/instruction.md && printf 'run ../other/check.sh\n' > .sdlc/reports/instruction-check.md && env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --rank 1; echo "exit $?"; printf 'standing: no deploys\n' > .sdlc/reports/instruction.md; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --set S2 --rank 1; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --list; echo "exit $?"; env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script "$F" instruct --hook; echo "exit $?"
Exit: 0
Output:
          "at": "2026-12-20T05:14:43Z",
          "words": "standing: no deploys",
          "names": [],
          "until": null,
          "points": [],
          "stale": false,
          "rank": 1,
          "check": null
        }
      ],
      "problems": []
    }
    exit 0
    After a context summary, read <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented/plugins/factory/prompts/orienting.md again.
    Your open instructions, ranked first:
    - S1 #1: Get 010 landed
    before the demo
    - S2 #1: standing: no deploys
    exit 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/485-supervisor-keeps-the-person-oriented

### Call 9

Command:
    grep -n -e 'first prompt' -e 'compact' -e 'instruct --set' -e 'instruct --hook' plugins/factory/README.md | head; grep -n -e 'compact' -e 'instruct --hook' AGENTS.md | head -3; grep -n -e 'instruct --set' -e '--rank' docs/REFERENCE.md | head -4; grep -rn -e '--until' -e '--points' AGENTS.md docs plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Output:
    856:leads with; an unranked one is a standing instruction, applied as written. `instruct --set S<n>
    868:**The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a
    875:the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's start after a summary
    876:(the `compact` matcher): it prints the file's path and the open instructions, ranked first, into
    1322:scheduler: a closed terminal or a compacted session loses nothing, and a rerun of `--run` resumes.
    427:in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs
    428:`instruct --hook`, which points a session back to the supervisor's `prompts/orienting.md`
    2449:  `.sdlc/reports/instruction-check.md` beside it, and `factory.py instruct [--rank <n>] [--names
    2452:  or null, `check` the how-to-check words, stored as given and never run, or null. `instruct --set
    2453:  S<n> --rank <n|none>`, with or without the check file, appends `{"kind": "set", "id", "at",

