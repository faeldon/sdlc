# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8ccbf421-7fe1-43ed-8b71-d00516b8a526
Task: land-review

### Call 1

Command:
    git log --oneline 8e44abdbba6721809faa0aa8b88187493eab75af..HEAD && git diff --stat 8e44abdbba6721809faa0aa8b88187493eab75af...HEAD && ls .sdlc/work/355-machine-budget .sdlc/work/355-machine-budget/build .sdlc/work/355-machine-budget/reviews/*
Exit: 0
Output:
    ux.md
    verified.md

    .sdlc/work/355-machine-budget/reviews/round-3:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md

    .sdlc/work/355-machine-budget/reviews/round-4:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget/.sdlc/work/355-machine-budget && cat intent.md spec.md
Exit: 0
Output:
    - **Weights a host can set.** That would be a knob per kind. The intent asks for one key and plugin-defined weights.
    - **Holding an agent's slot only while it runs commands.** The script sees an agent's commands only when they go through `factory.py check`, so the hold would have to be the agent's own promise. The nested check (R7) covers the heavy part.
    - **A count kept in a file instead of a lock per slot.** A crashed step would leave its count taken. A lock per slot is freed by the OS.
    - **A pytest flag in the agents' prompts.** It holds only for this repo's tooling. Plain words hold for any host's.
    - **New lock file names for the pool.** A run of the older version mid-upgrade would see an empty pool and double the load.

    ## Verification

    - `./check.sh` passes: ruff, the format check, the suite and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto` passes. Every test named in R1 to R15 is in its output.
    - `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.
    - `uv run --quiet --script plugins/factory/scripts/factory.py config` in this checkout prints `machine` with `slots` equal to the machine's usable cores, and no warning about `gate_jobs` once `.sdlc/factory.toml` drops it.
    - `uv run --quiet --script scripts/sdlc.py vet --strict` reports no problem, and `sdlc.py release`'s dry reading lists the `gate-jobs` shim as due only at its `remove_in`.
    - The `checks.md` section *The docs name the machine budget* exits 0.
    - The person's, not a requirement's check: run three builds and a landing in parallel on one machine. Watch that the load average stays near the core count and not several times over it, that `status` lists agents and gates waiting under `G

    Boundaries:
    - **Always:** take weight before any heavy step starts, wait and never fail for want of slots, and read `[machine]` and `gate_jobs` from the base branch.
    - **Ask first:** the default share (three quarters of the pool for a gate), and holding an agent's slot for its whole session.
    - **Never:** OS-level limits, a host key per weight, a new lock name, or any change to `[park]`.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget/.sdlc/work/355-machine-budget && cat checks.md decisions.md build/land-1.gate.md build/land-accept.md decision.md reviews/round-4/behaviour.md; git -C ../../.. status --short
Exit: 0
Output:
    - **Vet:** `vet --strict` reports 0 problems.

    ## Notes

    - **`checks.md`, *The docs name the machine budget*:** I didn't run it, and I expect exit 0. This round's rework changed neither the factory README, `docs/REFERENCE.md` nor `.sdlc/factory.toml`. My earlier rounds found both docs naming `[ma
    - **End-to-end pool run:** I didn't repeat the scratch-repo run, because this round's rework touches no runtime code.
    - **Not run:** no real agent session (a paid model call), and neither the hand gate nor the board end to end. The load check with parallel builds and a landing is the person's, as the spec says.
    - **Suite:** the result for this round is the gate record `build/round-4.gate.md`, which passed with `Scope: round`.

    ## Evidence

    $ uv run --quiet --script scripts/sdlc.py unreleased
    $ uv run --group dev pytest -q tests/test_machine.py tests/test_deprecations.py -n auto
    $ uv run --quiet --script scripts/sdlc.py vet --strict
    $ uv run --quiet --script plugins/factory/scripts/factory.py config
     M .sdlc/work/355-machine-budget/build/land-accept.md
     M .sdlc/work/355-machine-budget/runs/land-step.md
     M .sdlc/work/355-machine-budget/runs/land-times.jsonl
     M .sdlc/work/355-machine-budget/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/355-machine-budget/build/land-1.gate.md

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && uv run --quiet --script plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "fixture": "tests/fixtures/board/changes"
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": [
        "gate_jobs is deprecated: [machine] slots sets the machine's budget, and a gate's weight in it is the plugin's; gate_jobs still bounds the gates at once"
      ]
    }

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && uv run --quiet --script scripts/sdlc.py unreleased
Exit: 0
Output:
      "problems": [],
      "missing": null,
      "configure": null,
      "bump": "minor",
      "next": "1.15.0",
      "nothing": false,
      "due": {
        "due": true,
        "why": [
          "5 changes of minor impact or higher"
        ],
        "minor": 5,
        "oldest": 2
      },
      "deprecations": {
        "overdue": [],
        "due": [],
        "unversioned": []
      }
    }

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/355-machine-budget && git diff 8e44abdbba6721809faa0aa8b88187493eab75af...HEAD -- plugins/factory/scripts scripts .sdlc/deprecations.toml .sdlc/factory.toml
Exit: 0
Output:
    index 0ec62f84..90ad043e 100644
    --- a/.sdlc/factory.toml
    +++ b/.sdlc/factory.toml
    @@ -1,14 +1,12 @@
    -# The factory's settings for this repo (plugins/factory/README.md). Only gate_jobs, [autopilot],
    -# [ui] and [models] differ from the defaults. One gate at a time: two at once filled the machine's
    -# swap, the gate's round median rising from 158.5 to 261.5 seconds, so a batch queues behind one
    -# slot again until M24's 2026-11-22-38 removes the wait. Autopilot is on for M25's one bounded run
    -# on the nit paydown seeds, its other keys at their defaults and its guards unset; gate_jobs = 1 is
    -# for that run too, which gates unattended. The board `sdlc.py board` serves is this plugin's one
    -# front end, so a factory change to it gets the UI and UX reviewers, judging screenshots of the
    -# board as that change built it; and the approver runs on sonnet for one window (the comment above
    -# [models]).
    -
    -gate_jobs = 1
    +# The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui] and
    +# [models] differ from the defaults. The machine's budget is the default, [machine] slots unset:
    +# the usable cores, a gate three quarters of them, so one gate runs at a time (two at once filled
    ...
    </persisted-output>

### Call 8

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 61%]
    ........................................................................ [ 91%]
    ....................                                                     [100%]
    236 passed in 11.52s

### Call 9

Command:
    grep -n "def cmd_check" -A60 plugins/factory/scripts/factory.py | head -90; grep -n "enabledPlugins\|def factory_enabled" -B2 -A30 scripts/sdlc.py | head -60
Exit: 0
Output:
    709-    docs["reviewed"] = list(cfg["docs"]["reviewed"])
    710-    # Not the direction doc, which the first retrospective writes, nor the project, product,
    711-    # health and insights docs, which are off while they don't exist.
    712-    optional = ("direction", "project", "product", "health", "insights")
    713-    for key in (*(k for k in DOC_FILES if k not in optional), "read_before_design"):
    714-        entries = docs[key] if isinstance(docs[key], list) else [docs[key]]
    --
    6926-    stage; `skills` and the `agents`, sdlc's and the factory's (by namespaced name), are read
    6927-    when a session starts, so need `/reload-plugins`, as does `settings` (the shared
    6928:    `.claude/settings.json`, its `enabledPlugins`; a new session for the rest), and `hosts`
    6929-    (setup's defaults and templates) need `/sdlc:setup` in each host. Only the kinds the paths
    6930-    touch."""
    6931-    scripts, skills, agents, hosts, settings = False, set(), set(), [], []
    6932-    for path in paths:
    6933-        parts = path.split("/")
    6934-        if parts[0] in ("scripts", "guide") or parts[:3] == ["plugins", "factory", "scripts"]:
    6935-            scripts = True
    6936-        elif parts[0] == "skills" and len(parts) > 2:
    6937-            skills.add(f"sdlc:{parts[1]}")
    6938-        elif parts[:3] == ["plugins", "factory", "skills"] and len(parts) > 4:

### Call 10

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.sh" <<'EOF'
    set -e
    W="$1"; R="$2/repo"
    git init -q -b main "$R"; cd "$R"
    mkdir -p .sdlc/work/001-demo .claude
    printf '[commands]\ncheck = "echo cpus=$SDLC_CPUS held=${SDLC_MACHINE_HELD:-none}; sleep 6"\n' > .sdlc/config.toml
    printf '[machine]\nslots = 8\n' > .sdlc/factory.toml
    printf -- '---\nid: 001\nslug: demo\ntier: 1\nstage: build\n---\n# 001 demo\n' > .sdlc/work/001-demo/intent.md
    git add -A; git -c user.name=t -c user.email=t@example.com commit -qm init
    F="$W/plugins/factory/scripts/factory.py"
    uv run --quiet --script "$F" config | grep -A5 '"machine"'
    uv run --quiet --script "$F" check 001 > a.log 2>&1 &
    uv run --quiet --script "$F" check 001 > b.log 2>&1 &
    for i in $(seq 40); do ls .git/sdlc-factory-gate* 2>/dev/null | grep -q wait && break; sleep 0.25; done
    sleep 1
    ls .git | grep sdlc
    echo "--- status"
    uv run --quiet --script "$W/scripts/sdlc.py" status | grep -A6 -i 'gate queue' || true
    wait
    echo "--- a"; cat a.log; echo "--- b"; cat b.log
    echo "--- nested"
    SDLC_MACHINE_HELD=1 uv run --quiet --script "$F" check 001
    git status --short
    EOF
    sh "$S/e2e.sh" "$PWD" "$S"
Exit: 1
Output:
    <tmp>/tmp.GrdVrY5LlV
      "machine": {
        "slots": 8,
        "gate_jobs": 1,
        "gate_weight": 6
      },
      "park": {

### Call 11

Command:
    cd <tmp>/tmp.GrdVrY5LlV/repo && tail -n 20 a.log b.log && ls .git
Exit: 0
Output:
      ]
    }

    ==> b.log <==
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    COMMIT_EDITMSG
    config
    description
    HEAD
    hooks
    index
    info
    logs
    objects
    refs
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/355-machine-budget

### Call 12

Command:
    S=<tmp>/tmp.GrdVrY5LlV && rm -rf "$S/repo" && cat > "$S/e2e.sh" <<'EOF'
    W="$1"; R="$2/repo"
    git init -q -b main "$R"; cd "$R" || exit 1
    mkdir -p .sdlc .claude
    printf '[commands]\ncheck = "echo cpus=$SDLC_CPUS held=${SDLC_MACHINE_HELD:-none}; sleep 8"\n' > .sdlc/config.toml
    printf '[machine]\nslots = 8\n' > .sdlc/factory.toml
    git add -A; git -c user.name=t -c user.email=t@example.com commit -qm init
    git checkout -qb 001-demo
    mkdir -p .sdlc/work/001-demo
    printf -- '---\nid: 001\nslug: demo\ntier: 1\nstage: build\n---\n# 001 demo\n' > .sdlc/work/001-demo/intent.md
    git add -A; git -c user.name=t -c user.email=t@example.com commit -qm intent
    F="$W/plugins/factory/scripts/factory.py"
    uv run --quiet --script "$F" check 001 > ../a.log 2>&1 &
    sleep 2
    uv run --quiet --script "$F" check 001 > ../b.log 2>&1 &
    sleep 2
    ls .git | grep -i sdlc
    echo "--- status"
    uv run --quiet --script "$W/scripts/sdlc.py" status | grep -A6 -i 'gate queue'
    wait
    echo "--- a"; cat ../a.log; echo "--- b"; cat ../b.log
    echo "--- nested, holding 1"
    SDLC_MACHINE_HELD=1 uv run --quiet --script "$F" check 001
    git status --short
    EOF
    sh "$S/e2e.sh" "$PWD" "$S"
Exit: 0
Output:
    sdlc-factory-gate-6.lock
    sdlc-factory-gate-7.lock
    sdlc-factory-gate-ticket-45519-497ac2d2.json
    sdlc-factory-gate-ticket-45519-497ac2d2.lock
    --- status
    ■ Gate queue: 1
        1. 001-demo  gate (6)  normal  0 open changes wait on it  waited 2s

    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup

    ■ Problems: 2
        ⚠  .sdlc/work/001-demo: missing created:
    --- a
    cpus=7 held=none
    --- b
    001-demo: waiting for 6 gate slots (6 of 8 in use)
    001-demo: place 1 in line for 6 gate slots (normal; 0 open changes wait on it; waited 0s)
    cpus=7 held=none
    --- nested, holding 1
    cpus=7 held=none

### Call 13

Command:
    git diff -U0 8e44abdbba6721809faa0aa8b88187493eab75af...HEAD -- docs/REFERENCE.md plugins/factory/README.md .sdlc/factory.toml
Exit: 0
Output:
    -read from the base branch's copy of the file, never a change's own, so a change can't widen what
    -its agents may do unasked, give its own park a longer deadline, turn its own records' redaction
    +`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    +`[ui]` are read from the base branch's copy of the file, never a change's own, so a change can't
    +widen what its agents may do unasked, give its own steps more of the machine, give its own park a
    +longer deadline, turn its own records' redaction
    @@ -983,4 +1006,4 @@ and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve
    -`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each gate holding one of `gate_jobs`
    -slots, an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees
    -however the gate ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned
    -copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    +`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each heavy step holding its weight of
    +`[machine] slots` (`machine_slots()`), OS locks on `sdlc-factory-gate-<k>.lock` in the git common
    +dir that the OS frees however the step ends, and that `sdlc.py gate`, the gate run by hand, takes
    +too, through pinned copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    @@ -1035,2 +1058,2 @@ setup, the UI server, the screenshot command, and `claude`) gets its environment
    -`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    -and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual
    +`child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    +`SDLC_CPUS` for the check, the build and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual

### Call 14

Command:
    sh <tmp>/tmp.GrdVrY5LlV/e2e.sh "$PWD" <tmp>/tmp.GrdVrY5LlV/run2
Exit: 0
Output:
    sdlc-factory-gate-6.lock
    sdlc-factory-gate-7.lock
    sdlc-factory-gate-ticket-49870-43358afc.json
    sdlc-factory-gate-ticket-49870-43358afc.lock
    --- status
    ■ Gate queue: 1
        1. 001-demo  gate (6)  normal  0 open changes wait on it  waited 2s

    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup

    ■ Problems: 2
        ⚠  .sdlc/work/001-demo: missing created:
    --- a
    cpus=7 held=none
    --- b
    001-demo: waiting for 6 gate slots (6 of 8 in use)
    001-demo: place 1 in line for 6 gate slots (normal; 0 open changes wait on it; waited 0s)
    cpus=7 held=none
    --- nested, holding 1
    cpus=7 held=none

