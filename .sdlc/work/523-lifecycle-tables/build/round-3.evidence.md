# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d5409e2b-cf3c-4160-960d-b03154e76acd
Task: rework

### Call 1

Command:
    cat .sdlc/work/523-lifecycle-tables/reviews/round-2/verified.md; sed -n 793,802p plugins/factory/README.md; grep -n "before it moves the branch\|live in\|still has to land" -B3 -A3 plugins/factory/scripts/factory.py | sed -n 1,60p; sed -n '/^def test_fresh_never/,/^# ---/p' tests/test_train_lifecycle.py; grep -n "R11" -A3 .sdlc/work/523-lifecycle-tables/spec.md
Exit: 0
Output:
    # ---------------------------------------------------------------- the readers (R9)
    77:R11. **A guard fixed.** `start --for build`, `patch` and `restart` refuse a change that is live in a
    78-train, reading the member table's `builds`. The refusal names the train and the way on: finish it with
    79-`/sdlc-factory:land`, or `train --stop`. Nothing is written. A test fails when any of the three goes
    80-ahead on a live member, or refuses one that is ejected or in no train for this reason.
    --
    209:R11 closes a gap. A change live in a train is at `test` or `shipped` with its landing commit made, so
    210-today `start` offers it a patch round and `patch` opens one under the landing. The check goes where
    211-the three commands share a reading, before anything is written. An ejected change is no longer live,
    212-so the usual path from an ejection to a patch round is untouched.
    --
    275:- **Ask first:** any guard fix beyond R11, R15 and R16 that a test turns up, if it refuses something a
    276-  skill does today.
    277-- **Never:** store a state, rename a stage, change what a record holds, add a command or a config key,
    278-  or turn the build loop's or the train's next step into a table.
    --
    293:  a patch round, so R11 doesn't reach it.
    294-- **Skills**: no `SKILL.md`, WAIT or `allowed-tools` rule changes. The three new refusals reach the
    295-  person through the refusals the skills already report.
    296-

### Call 2

Command:
    cat > /tmp/edit4.py <<'E'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a)
            s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("plugins/factory/README.md",("""to land, `start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train: finish
    it or stop it first. A patch round's question and preview name each answer with your words for it,
    each kept line, a carried fix and the round's gate and review. After your
    yes,""","""to land, `start --for build`, `patch` and `restart` refuse, naming the train: finish it or stop it
    first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
    preview name each answer with your words for it, each kept line, a carried fix and the round's gate
    and review. After your yes,"""))
    ed("plugins/factory/scripts/factory.py",("""    it, as for a change a landing train still has to land (`train_refusal()`). A real conflict is
        aborted (`resolve --abort`), left for the person: no agent runs before the run's yes.\"\"\"
    ""","""    it, as for a change not `held` that a landing train still has to land (`train_refusal()`). A
        real conflict is aborted (`resolve --abort`), left for the person: no agent runs before the
        run's yes.\"\"\"
    """))
    ed("tests/test_train_lifecycle.py",("""    `builds` holds, and refuses one a train still has to land, its branch where the train has it.\"\"\"
    ""","""    `builds` holds, and refuses one a train still has to land and no run holds, its branch where the
        train has it.\"\"\"
    """))
    E
    python3 /tmp/edit4.py; sed -n 793,803p plugins/factory/README.md; sed -n 286,294p .sdlc/work/523-lifecycle-tables/spec.md; git grep -n '`fresh`' -- docs AGENTS.md README.md plugins/factory/README.md
Exit: 0
Output:
    - **Closing**: the lock order, the rerun that resumes, and the deploy that runs at most once stay as
      they are. Only where `_open_deploys()` and `_close_refusals()` get their states changes.
    - **Tiers and stages**: `STAGES` keeps its values and order, since history holds them. `vet` requires
      the same files at the same stages.
    - **Autopilot**: its steps make only declared moves, so R15 refuses none of them, and it never opens
      a patch round, so R11 doesn't reach it.
    - **Skills**: no `SKILL.md`, WAIT or `allowed-tools` rule changes. The three new refusals reach the
    AGENTS.md:131:`resolve`, which move only the change's own branch and print the undo; the factory's `fresh`, which
    docs/REFERENCE.md:1429:who raised it: none on ship's own, `fresh` for the fresh-context reviewer, `ship-security`,
    docs/REFERENCE.md:1851:source (`ship`, `fresh`, then each factory role) the findings by rank, those answered `wrong`, and
    docs/REFERENCE.md:2684:then `fresh` and `fresh_wrong`: how many findings the fresh-context reviewer raised, and how many of
    docs/REFERENCE.md:2690:trailer from before dispositions, `fresh`, `agents` or `passes` keeps its counts, and `/sdlc:retro`
    plugins/factory/README.md:85:line: one yes, one run), `fresh`, and the builder, asking nothing. A seed held with no spec
    plugins/factory/README.md:87:shown and asked. A released hold stops and asks instead, naming why, when `fresh` refuses, when
    plugins/factory/README.md:191:  yes brings it up to date on the base (as `fresh` does before a build) when the train begins,
    plugins/factory/README.md:706:  hand. A change is upgraded once and never back, and `fresh` holds an upgraded run where it is.
    plugins/factory/README.md:798:first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
    plugins/factory/README.md:1619:too, through pinned copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    plugins/factory/README.md:1651:beside it, the factory runs no command: it exits 1, saying why in one line. For `fresh`,
    plugins/factory/README.md:1737:the factory through `sdlc_path()`, so every factory command, not only `fresh`, `upgrade` and the

### Call 3

Command:
    python3 - <<'E'
    p="plugins/factory/README.md"
    s=open(p,encoding="utf-8").read()
    a="""and review. After your yes, `patch` records what the round is sent and the tree it opens on, `build/patch-<k>.ask.md`,
    then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    """
    b="""and review. After your yes, `patch` records what the round is sent and the tree it opens on,
    `build/patch-<k>.ask.md`,
    then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    """
    assert s.count(a)==1
    open(p,"w",encoding="utf-8",newline="\n").write(s.replace(a,b))
    E
    sed -n 796,804p plugins/factory/README.md; git status --short | grep -v "^ M"; git log --oneline -1
Exit: 0
Output:
    and at `stage: shipped` for a change a train put back. While a landing train still has the change
    to land, `start --for build`, `patch` and `restart` refuse, naming the train: finish it or stop it
    first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
    preview name each answer with your words for it, each kept line, a carried fix and the round's gate
    and review. After your yes, `patch` records what the round is sent and the tree it opens on,
    `build/patch-<k>.ask.md`,
    then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    only when it touches a `[review] sensitive` path or passes `[patch] review_lines`, and
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py
    0557a75b Close 522-handover-is-a-close-key

### Call 4

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_factory_gate.py
Exit: 0
Output:
    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    .....................................................................    [100%]
    213 passed in 55.48s

### Call 5

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    471 files already formatted

### Call 6

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py accept 523
Exit: 0
Output:
    {
      "change": "523-lifecycle-tables",
      "checks": [
        {
          "name": "the docs name each table",
          "command": "grep -q '^### The lifecycle tables$' docs/CONTRIBUTING.md && ! grep -q \"patch round's states\" docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE docs/CONTRIBUTING.md && grep -q PATCH_LIFECYCLE docs/CONTRIBUTING.md && grep -
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "0557a75b6687f7fb65dfc21527896a3eeefcc221",
      "problems": [],
      "warnings": []
    }

### Call 8

Command:
    ! git grep -n -e '`fresh`, `patch` and `restart`' -e "all refuse, naming the train" -- docs AGENTS.md README.md plugins/factory
Exit: 0
Output:
    (Bash completed with no output)

