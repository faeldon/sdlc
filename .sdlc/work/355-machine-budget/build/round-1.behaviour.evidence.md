# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0b9b0816-2d41-4af8-9273-1551128b703d
Task: review

### Call 1

Command:
    ls -R .sdlc/work/355-machine-budget && git log --oneline -8 && git status --short && git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/in_process.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_round_tests.py
     M tests/test_train.py
    ?? .sdlc/work/355-machine-budget/
    ?? tests/test_machine.py

### Call 2

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config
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

### Call 3

Command:
    git diff plugins/factory/scripts/factory.py
Exit: 0
Output:
         # Autopilot's table (216), read from the base branch alone by `autopilot.autopilot_config()`.
         "autopilot": {},
    -    # The most `factory.py gate` runs at once across every worktree of the repo: one by default,
    -    # so parallel runs' gates never fight each other for every core.
    +    # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
    +    # heavy step takes its weight from (`step_weight()`). Unset, the usable cores.
    +    "machine": {"slots": None},
    +    # The most `factory.py gate` runs at once, inside the pool: one by default. Deprecated in
    +    # favour of `[machine] slots` (`.sdlc/deprecations.toml`'s `gate-jobs`), still read.
         "gate_jobs": 1,
         # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
         # exit code meaning "busy", opt-in with no default; how many minutes a park may last; and how
    @@ -411,7 +414,7 @@ ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
     BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
     # How long an attempt ran, which the board reads from a closed change's history for its estimates.
     SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
    -# How long it waited for a gate slot first (`gate_slot()`'s `waited`, 0.0 for none), for the
    +# How long it waited for its slots first (`machine_slots()`'s `waited`, 0.0 for none), for the
    ...
    </persisted-output>

### Call 4

Command:
    git diff scripts/sdlc.py scripts/factory_records.py scripts/board.html plugins/factory/scripts/landing.py .sdlc
Exit: 0
Output:
             )
         changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
    @@ -12128,13 +12153,13 @@ def print_status(a: dict) -> None:
             if tildes and tildes[-1] == key:
                 print(STATUS_TILDE)

    -    # The gates waiting for a slot (309 R15), in the order a freed slot goes to them; left out
    -    # with none waiting, which is most of the time.
    +    # The steps waiting for the machine's slots (309 R15, 355 R15), each with its kind and weight,
    +    # in the order freed slots go to them; left out with none waiting, which is most of the time.
         if queue := a.get("gate_queue"):
             print(f"\n■ Gate queue: {len(queue)}")
             for i, q in enumerate(queue, 1):
    -            print(f"    {i}. {q['change']}  {q['level']}  {q['dependents']} open changes wait on "
    -                  f"it  waited {q['waited']}s")  # fmt: skip
    +            print(f"    {i}. {q['change']}  {q['kind']} ({q['weight']})  {q['level']}  "
    +                  f"{q['dependents']} open changes wait on it  waited {q['waited']}s")  # fmt: skip

         # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
         rel = a.get("release")

### Call 5

Command:
    git diff plugins/factory/scripts/factory.py > /private/tmp/claude-501/b355-factory.diff 2>/dev/null || { mkdir -p /private/tmp/claude-501 && git diff plugins/factory/scripts/factory.py > /private/tmp/claude-501/b355-factory.diff; }; wc -l /private/tmp/claude-501/b355-factory.diff
Exit: 0
Output:
         979 /private/tmp/claude-501/b355-factory.diff

### Call 6

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 35%]
    ........................................................................ [ 70%]
    ............................................................             [100%]
    204 passed in 38.39s

### Call 7

Command:
    S=$(mktemp -d) && echo $S && cd $S && git init -q -b main repo && cd repo && mkdir .sdlc && printf '[commands]\ncheck = "echo cpus=$SDLC_CPUS held=$SDLC_MACHINE_HELD; echo start $(date +%%s); sleep 6; echo end $(date +%%s)"\n' > .sdlc/config.toml && printf '[machine]\nslots = 4\n' > .sdlc/factory.toml && git add .sdlc && git -c user.name=t -c user.email=t@t commit -qm init && uv run --quiet --script <path-to-clone>/.claude/worktrees/355-machine-budget/scripts/sdlc.py new --help | head -30
Exit: 0
Output:
    <tmp>/tmp.zcG30Lbmtc
    usage: sdlc.py new [-h] [--tier {1,2}] [--title TITLE] [--worktree]
                       [--base BASE]
                       slug

    positional arguments:
      slug           kebab-case name, e.g. reopen-drafts

    options:
      -h, --help     show this help message and exit
      --tier {1,2}   1 = intent only (default), 2 = intent + spec + plan
      --title TITLE  H1 for the artifacts (default: the slug, de-hyphenated)
      --worktree     create the change in its own worktree and branch,
                     .claude/worktrees/NNN-slug
      --base BASE    what --worktree branches from (git.base)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/355-machine-budget

### Call 8

Command:
    cd <tmp>/tmp.zcG30Lbmtc/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/355-machine-budget/scripts/sdlc.py new alpha --worktree; git worktree list; ls .claude/worktrees/*/.sdlc/work/
Exit: 0
Output:
      created  worktree <tmp>/tmp.zcG30Lbmtc/repo/.claude/worktrees/001-alpha  (branch 001-alpha, from main, main checkout <tmp>/tmp.zcG30Lbmt
      created  <tmp>/tmp.zcG30Lbmtc/repo/.claude/worktrees/001-alpha/.sdlc/work/001-alpha/intent.md  (plugin template)

    ■ 001-alpha — tier 1, stage: plan
        next: fill in <tmp>/tmp.zcG30Lbmtc/repo/.claude/worktrees/001-alpha/.sdlc/work/001-alpha/intent.md (Problem → Outcome → Approach)
    <tmp>/tmp.zcG30Lbmtc/repo                              b485cfa [main]
    <tmp>/tmp.zcG30Lbmtc/repo/.claude/worktrees/001-alpha  b485cfa [001-alpha]
    001-alpha
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/355-machine-budget

### Call 9

Command:
    S=<tmp>/tmp.zcG30Lbmtc; cat > $S/e2e.sh <<'EOF'
    W=<path-to-clone>/.claude/worktrees/355-machine-budget
    S=$(cd "$(dirname "$0")" && pwd)
    cd "$S/repo/.claude/worktrees/001-alpha" || exit 1
    F="uv run --quiet --script $W/plugins/factory/scripts/factory.py"
    $F check 001 > "$S/a.log" 2>&1 & A=$!
    for i in $(seq 100); do grep -q '^start' "$S/a.log" 2>/dev/null && break; sleep 0.1; done
    $F check 001 > "$S/b.log" 2>&1 & B=$!
    for i in $(seq 100); do grep -q 'place' "$S/b.log" 2>/dev/null && break; sleep 0.1; done
    echo '--- status while b waits'
    uv run --quiet --script "$W/scripts/sdlc.py" status | grep -A3 'Gate queue'
    echo "--- nested check, agent holds 1 (needs 2 of the gate's 3; 1 gate slot free beside a)"
    wait $A; echo a exit $?; wait $B; echo b exit $?
    for f in a b; do echo "--- $f"; cat "$S/$f.log"; done
    echo '--- nested check with SDLC_MACHINE_HELD=3 while a holds the pool'
    $F check 001 > "$S/a.log" 2>&1 & A=$!
    for i in $(seq 100); do grep -q '^start' "$S/a.log" 2>/dev/null && break; sleep 0.1; done
    SDLC_MACHINE_HELD=3 $F check 001 2>&1; wait $A
    EOF
    sh $S/e2e.sh
Exit: 0
Output:
        1. 001-alpha  gate (3)  normal  0 open changes wait on it  waited 0s

    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup
    --- nested check, agent holds 1 (needs 2 of the gate's 3; 1 gate slot free beside a)
    a exit 0
    b exit 0
    --- a
    cpus=7 held=
    start 1797148347
    end 1797148353
    --- b
    001-alpha: waiting for 3 gate slots (3 of 4 in use)
    001-alpha: place 1 in line for 3 gate slots (normal; 0 open changes wait on it; waited 0s)
    cpus=7 held=
    start 1797148353
    end 1797148359
    --- nested check with SDLC_MACHINE_HELD=3 while a holds the pool
    cpus=7 held=
    start 1797148359
    end 1797148365

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py release --help
Exit: 0
Output:
    usage: sdlc.py release [-h] [--check] [--version VERSION] [--metrics]

    options:
      -h, --help         show this help message and exit
      --check            the plan only, write nothing
      --version VERSION  release as X.Y.Z instead of the computed version
      --metrics          each change's measured numbers too, from its Close
                         commit's trailers

### Call 12

Command:
    git show main:.sdlc/factory.toml | grep -n -v '^#'
Exit: 0
Output:
    10:
    11:gate_jobs = 1
    12:
    13:[autopilot]
    15:enabled = true
    16:
    17:[ui]
    20:serve = "sh tests/fixtures/board/serve.sh {fixture} {port}"
    21:fixture = "tests/fixtures/board/changes"
    22:paths = ["scripts/board.html", "scripts/board.py", "tests/fixtures/board/"]
    24:shoot = "uvx --from playwright playwright screenshot --wait-for-selector '.col' --viewport-size '{width}, {height}' {url} {out}"
    25:
    26:[models]
    32:approver = "sonnet"

### Call 13

Command:
    uv run --quiet --script scripts/sdlc.py release --check
Exit: 1
Output:
          ],
          "origin": "self",
          "proposed": [],
          "findings": null,
          "landed": {
            "by": "person"
          },
          "close_sha": "d9f37a6a",
          "close_date": "2026-12-13",
          "close_at": "2026-12-13T14:49:43+08:00"
        }
      ],
      "notes": "",
      "refusals": [
        "run it from the main checkout (<path-to-clone>), not a change's worktree"
      ],
      "done": [],
      "skipped": [],
      "undo": null
    }

### Call 14

Command:
    grep -qF '[machine] slots' plugins/factory/README.md; echo readme $?; grep -cF '[machine] slots' docs/REFERENCE.md; grep -c '^gate_jobs' .sdlc/factory.toml; grep -n 'SDLC_CPUS\|factory.py check' plugins/factory/agents/*.md | head -30; grep -n '^tools' plugins/factory/agents/*.md
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md:39:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-code.md:49:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-security.md:36:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-test.md:40:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/reviewer-docs.md:33:run the gate yourself, the whole suite, `factory.py check`, or anything that writes; a command
    plugins/factory/agents/reviewer-docs.md:37:your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    plugins/factory/agents/autopilot-planner.md:5:tools: Read, Grep, Glob
    plugins/factory/agents/builder.md:5:tools: Read, Grep, Glob, Edit, Write, Bash, PowerShell, Agent(Explore, Plan)
    plugins/factory/agents/arbiter.md:5:tools: Read, Grep, Glob, Bash, PowerShell
    plugins/factory/agents/reviewer-behaviour.md:5:tools: Read, Grep, Glob, Bash, PowerShell
    plugins/factory/agents/approver.md:5:tools: Read, Grep, Glob
    plugins/factory/agents/reviewer-code.md:5:tools: Read, Grep, Glob, Bash, PowerShell
    plugins/factory/agents/reviewer-test.md:5:tools: Read, Grep, Glob, Bash, PowerShell
    plugins/factory/agents/intent-writer.md:5:tools: Read, Grep, Glob
    plugins/factory/agents/reviewer-docs.md:5:tools: Read, Grep, Glob, Bash, PowerShell
    plugins/factory/agents/resolver.md:5:tools: Read, Grep, Glob, Edit, Bash, PowerShell
    plugins/factory/agents/reviewer-ui.md:5:tools: Read, Grep, Glob
    plugins/factory/agents/reviewer-ux.md:5:tools: Read, Grep, Glob
    plugins/factory/agents/reviewer-security.md:5:tools: Read, Grep, Glob, Bash, PowerShell
    plugins/factory/agents/spec-writer.md:5:tools: Read, Grep, Glob

### Call 15

Command:
    grep -n -B3 -A25 'def test_a_step_does_not_wait_behind_one_that_cannot_start\|def test_a_heavy_step_is_not_starved_by_light_ones' tests/test_machine.py; grep -n -i 'ahead\|starve' plugins/factory/README.md docs/REFERENCE.md | head -30; grep -n -i 'R5\|take_plan\|partial\|claim' .sdlc/work/355-machine-budget/plan.md .sdlc/work/355-machine-budget/notes.md
Exit: 0
Output:
    207-    assert mod.take_plan(queue, "c", free, 10, 1) is None
    208-    assert mod.take_plan(queue, "c", free, 10, 1, strict=True) == list(range(6))
    209-
    210-
    211-@pytest.mark.portable
    212-@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (2, 1), (4, 1), (10, 1), (10, 2), (64, 3)])
    213-def test_the_slot_ranges_keep_room_for_a_check(slots, jobs) -> None:
    plugins/factory/README.md:322:  build round's gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the
    plugins/factory/README.md:323:  free slots it may take, up to its weight, so light steps never starve a heavy one, and one that
    plugins/factory/README.md:326:  longest. A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build
    plugins/factory/README.md:335:  To put a change's gates ahead of the other build rounds', run this from a terminal in the repo
    plugins/factory/README.md:557:sent (a rework, a fix, an answer, a mend), and when no builder step is ahead (a build waiting
    .sdlc/work/355-machine-budget/plan.md:18:  warnings), `step_weight()`, `slot_range()`, `take_plan()` (pure: which free slots a ticket takes,
    .sdlc/work/355-machine-budget/plan.md:28:  `slot_range()`, `take_plan()`, `MACHINE_HELD`.
    .sdlc/work/355-machine-budget/plan.md:31:  `factory_records.take_plan()`; `_hand_slot()` takes a gate's weight; `gate_queue()` adds
    .sdlc/work/355-machine-budget/plan.md:49:2. **The pool** (R5, R6, R10, R13, R2's bound, R4 and R8 for `gate`/`check`, R11 for them).
    .sdlc/work/355-machine-budget/plan.md:50:   Ticket fields; `take_plan()`; `machine_slots()` replacing `gate_slot()`; `_gate_step()` and
    .sdlc/work/355-machine-budget/plan.md:65:free slot, `take_plan()` walks the live tickets ahead in `queue_order()`, each claiming from the
    .sdlc/work/355-machine-budget/plan.md:66:free slots it may take up to its weight (one that may take none claims nothing: R5's "one that
    .sdlc/work/355-machine-budget/plan.md:92:- R5: `test_a_heavy_step_is_not_starved_by_light_ones`, `test_a_step_does_not_wait_behind_one_that_cannot_start`; `test_a_freed_slot_goes_to_the_landing_first` still passes.

### Call 16

Command:
    sh <tmp>/tmp.zcG30Lbmtc/e2e.sh
Exit: 0
Output:
        1. 001-alpha  gate (3)  normal  0 open changes wait on it  waited 0s

    ■ Setup: no record of the plugin version that set this repo up (now 1.14.1)  /sdlc:setup
    --- nested check, agent holds 1 (needs 2 of the gate's 3; 1 gate slot free beside a)
    a exit 0
    b exit 0
    --- a
    cpus=7 held=
    start 1797148406
    end 1797148412
    --- b
    001-alpha: waiting for 3 gate slots (3 of 4 in use)
    001-alpha: place 1 in line for 3 gate slots (normal; 0 open changes wait on it; waited 0s)
    cpus=7 held=
    start 1797148412
    end 1797148418
    --- nested check with SDLC_MACHINE_HELD=3 while a holds the pool
    cpus=7 held=
    start 1797148418
    end 1797148424

### Call 17

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config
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

### Call 18

Command:
    uv run --quiet --script scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

