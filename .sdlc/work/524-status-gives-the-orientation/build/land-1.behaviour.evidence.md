# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9bf26ba1-164c-4cab-96eb-e46fd6e91f0a
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation; ls -R .sdlc/work/524-status-gives-the-orientation; git log --oneline 2e006de77b5790d2fb83cb1d97549b7e37edd7b8..HEAD; git diff --stat 2e006de77b5790d2fb83cb1d97549b7e37edd7b8...HEAD; git status --short
Exit: 0
Output:
     docs/FEATURES.md                                   |    6 +-
     docs/REFERENCE.md                                  |   25 +-
     plugins/factory/README.md                          |   14 +-
     plugins/factory/prompts/orienting.md               |   53 +-
     scripts/run_records.py                             |   35 +-
     scripts/sdlc.py                                    |  150 +-
     skills/status/SKILL.md                             |  126 +-
     skills/status/factory.md                           |   59 +
     tests/test_modules.py                              |    3 +-
     tests/test_stage_lifecycle.py                      |    1 +
     tests/test_stalled.py                              |  126 +-
     tests/test_status.py                               |  165 ++
     tests/test_train_lifecycle.py                      |   77 +-
     62 files changed, 5688 insertions(+), 142 deletions(-)
     M .sdlc/work/524-status-gives-the-orientation/build/land-accept.md
     M .sdlc/work/524-status-gives-the-orientation/runs/land-step.md
     M .sdlc/work/524-status-gives-the-orientation/runs/land-times.jsonl
     M .sdlc/work/524-status-gives-the-orientation/runs/machine-use.jsonl
     M .sdlc/work/524-status-gives-the-orientation/runs/reviewer-behaviour.sessions
     M .sdlc/work/524-status-gives-the-orientation/runs/session-start.jsonl

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation/.sdlc/work/524-status-gives-the-orientation; cat intent.md spec.md checks.md decision.md
Exit: 0
Output:
    There are two answers to "where do things stand, and what's next for me?", and the more useful one
    has no command. `/sdlc:status` (`skills/status/SKILL.md`) ends its report with a shape line, any
    problems, one recommended next step and at most two runners-up. The factory's supervisor gives a
    fuller update from `plugins/factory/prompts/orienting.md`: the person's ranked instructions first,
    then **Where things stand** in status groups (in progress, blocked) and **Next for you** as
    numbered steps, each with its command, so every step waiting on the person is in front of them and
    they can say "do 2". But that update exists only in a supervisor session, which the person gets by
    asking in their own words ("orient"); asked for the official command, there was none to give.

    The person's words: they want to "just invoke the status skill", whether the factory is enabled or
    not, and get more information when it is: "one command to remember, since status is such a common
    command", rather than a new one for orientation.

    Two lines constrain how. `/sdlc:status` is a core skill every host uses, with or without the
    factory, and an sdlc skill never runs `factory.py` (`test_sdlc_loads_nothing_from_plugins`, and
    AGENTS.md's *The factory*). And the orientation reads `factory.py sweep`, `train` and
    `instruct --list` beside `sdlc.py status`, though `status` already prints most of what they hold:
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation/.sdlc/work/524-status-gives-the-orientation; cat reviews/round-2/behaviour.md findings.md build/round-2.md build/land-accept.md; head -40 build/round-2.gate.md; tail -30 build/round-2.gate.md; ls -lt build
Exit: 0
Output:
          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    total 456
    -rw-r--r--@ 1 jafaeldon  staff    2118 Dec 22 19:07 land-accept.md
    -rw-r--r--@ 1 jafaeldon  staff    1685 Dec 22 18:59 round-2.md
    -rw-r--r--@ 1 jafaeldon  staff    4863 Dec 22 18:59 round-2.gate.md
    -rw-r--r--@ 1 jafaeldon  staff    1320 Dec 22 18:59 round-2.files
    -rw-r--r--@ 1 jafaeldon  staff    8149 Dec 22 18:59 round-2.evidence.md
    -rw-r--r--@ 1 jafaeldon  staff    7038 Dec 22 18:59 round-2.behaviour.evidence.md
    -rw-r--r--@ 1 jafaeldon  staff    4067 Dec 22 18:59 round-1.md
    -rw-r--r--@ 1 jafaeldon  staff    4862 Dec 22 18:59 round-1.gate.md
    -rw-r--r--@ 1 jafaeldon  staff    1320 Dec 22 18:59 round-1.files
    -rw-r--r--@ 1 jafaeldon  staff  158072 Dec 22 18:59 round-1.evidence.md
    -rw-r--r--@ 1 jafaeldon  staff   17979 Dec 22 18:59 round-1.behaviour.evidence.md

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/524-status-gives-the-orientation; ls -l /tmp/b524.Zveybd/ ; cat .sdlc/work/524-status-gives-the-orientation/runs/land-step.md .sdlc/work/524-status-gives-the-orientation/decision.md
Exit: 0
Output:
    TRAIN: 1 of 2
    DECISION: READY

    **Why:** R1–R18 are each covered by a suite test or a `checks.md` section, and round 2 is `VERDICT: PASS` from code, test, docs and behaviour. Both round-1 changes were made. The round 2 gate is green at round scope, and the builder's last

    **Open items:** no unresolved CHANGE. Four nits, two from test and two from docs, are recorded in `findings.md` as `minor`. None would stop a later run.

    **Decisions to confirm:** none.

    **What the person should see at the landing:**
    - SHOWN: a factory change at `build` with no owed record, idle for more than 10 minutes, now shows under Stalled in `status`, `--json` and the board — an old or interrupted run that sat under Building will move there.
    - SHOWN: the rework lets every pick 2 landing give its step however recently the change was touched, `/sdlc:close` in a host without the factory included — this is slightly wider than the factory Ready case the review raised.

    **For the person at ship:**
    - **Look first:** read Step 3 of `skills/status/SKILL.md` and the new `skills/status/factory.md`. No test reads how a model follows them, so your three `/sdlc:status` sessions are what show it.
    - **Then:** look at `stalled_of()` and `_stall_reading()` for the no-record stall, and `train_of()` for the Train section.
    - **Published interfaces:** `status` gains the `■ Factory: enabled` line and the `■ Train` section, and `status --json` gains `train`. The approved spec names these in R1, R5 and R6.
    - **Also changed:** `status` now runs its `git status` without the optional lock, so a reading never rewrites the index. The plan explains this.

    - IMPACT: minor — `/sdlc:status` now gives ranked instructions, grouped standing and numbered next steps, and `status` shows the factory line, a train under way and runs that stalled before their first record.

### Call 5

Command:
    cat /tmp/b524.Zveybd/e2e.sh
Exit: 0
Output:
      d=.claude/worktrees/$n/.sdlc/work/$n
      mkdir -p $d/runs
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nstage: build\ncreated: 2026-12-01\nupdated: 2026-12-01\n---\n\n# %s\n\n## Problem\n\nx\n' ${n%%-*} ${n#*-} $n > $d/intent.md
      printf 'STEP: gate\nROUND: 1\n' > $d/runs/step.md
      find $d -exec touch -t 202612010000 {} +
    done
    run() { echo "===== $1"; shift; uv run --quiet --script $P/scripts/sdlc.py "$@"; }
    snap() { find $R -type f -not -path '*/__pycache__/*' -exec stat -f '%N %m %z' {} + | sort; }
    run "no settings" status
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": false}}\n' > .claude/settings.json
    run "disabled" status | grep -ic factory || true
    printf '{"enabledPlugins": {"sdlc-factory@sdlc": true}}\n' > .claude/settings.json
    printf '{"order": ["002-sort-drafts", "003-tag-drafts", "001-reopen-drafts"], "changes": {"002-sort-drafts": {"landed": true}, "003-tag-drafts": {"ejected": true}, "001-reopen-drafts": {}}}' > .git/sdlc-factory-train.json
    snap > $S/before
    run "enabled, train" status
    run "json" status --json
    snap > $S/after
    echo "===== tree diff"; diff $S/before $S/after && echo unchanged
    printf 'not json' > .git/sdlc-factory-train.json
    run "garbled train" status

### Call 6

Command:
    bash /tmp/b524.Zveybd/e2e.sh
Exit: 0
Output:
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/002-sort-drafts/.sdlc/work/002-sort-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
        ⚠  .claude/worktrees/003-tag-drafts/.sdlc/work/003-tag-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.

    ■ Stalled: 3
        001  T1 build     21d  reopen-drafts                intent  · quiet, touched 21d ago
                                  001-reopen-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 001
        002  T1 build     21d  sort-drafts                  intent  · quiet, touched 21d ago
                                  002-sort-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 002
        003  T1 build     21d  tag-drafts                   intent  · quiet, touched 21d ago
                                  003-tag-drafts
                                  stalled at gate for 21 days: /sdlc-factory:build 003

    ■ Needs you: 0
        nothing

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py status
Exit: 0
Output:
          idea  [landing] PR landing: pick a change up from its remote branch  (0d)  → /sdlc-factory:build 2026-12-22-14
          idea  [landing] PR landing: release through a pull request  (0d)  → /sdlc-factory:build 2026-12-22-15
          idea  [landing] PR landing: the board and status for teams  (0d)  → /sdlc-factory:build 2026-12-22-16
          idea  [landing] PR landing: review a teammate's pull request  (0d)  → /sdlc-factory:build 2026-12-22-17
        Themes:
          landing  6 (1 bug, 5 ideas), oldest 0d
          status  1 (1 idea), oldest 0d
          docs  1 (1 nit), oldest 0d
        1 being built
        M33 has nothing left in its groups: /sdlc:retro decides whether it's done
        M34 has nothing left in its groups: /sdlc:retro decides whether it's done
        M35 has nothing left in its groups: /sdlc:retro decides whether it's done

    ■ Release due: major change 517; 6 changes of minor impact or higher  /sdlc:release

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 8

Command:
    uv run --group dev pytest -q -n 2 tests/test_skills.py::test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate tests/test_skills.py::test_skills_run_the_script_through_uv tests/test_skills.py::test_status_reads_next_up_s_two_groups
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 0.55s

### Call 9

Command:
    git diff 2e006de77b5790d2fb83cb1d97549b7e37edd7b8...HEAD -- skills plugins scripts README.md docs AGENTS.md
Exit: 0
Output:
     **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
     and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
     (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    -settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    -`yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, nor `sdlc` runs
    -`factory.py`: each reads the other's files with copies of its parsing, pinned by tests, and the
    -factory README's *What sdlc reads and writes of the factory's* lists all `sdlc` touches. A run's
    -records are the exception, read in `scripts/run_records.py` alone, which both scripts load, the
    -factory through `sdlc_path()`, so every factory command needs the `sdlc` of its own version beside
    -it. Agents that judge have no Write; only the builder and the resolver edit (the resolver only the
    -files a train conflict names), no agent commits, and no agent but the builder runs `checks.md`
    -(`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place the factory
    -runs `claude`, and `_run_check()` (`gate`, `check`) the one place it runs a host's command, but for
    -`open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose
    -`SDLC-PROBE:` line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and
    -every git call `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship`
    -and `close`, so a host's deploy runs only through close; a batch lands as a train (`train.py`),
    -which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.
    ...
    </persisted-output>

### Call 10

Command:
    git diff 2e006de77b5790d2fb83cb1d97549b7e37edd7b8...HEAD -- skills
Exit: 0
Output:
    +  Each says land it now.
    +- **What is in flight**: another change nearly ready may land with it in one train. One with an open
    +  question, a stop or a red gate may be hours away, and isn't worth waiting for.
    +- **An open deploy**: nothing else closes until it is done, so that step comes first.
    +- **A train under way**: a second can't begin. While its loop is running, wait for it.
    +- **The machine**: a landing's gate on a full machine, or behind a long gate queue, waits its turn.
    +
    +It is a recommendation: the landing asks its own question, and the person decides there.
    +
    +## A train with no loop
    +
    +When `■ Train` says no loop runs it, the command on that line is a step under pick 2, ahead of any
    +other landing: it takes the train on from its last step. Its changes under Needs you for the same
    +reason are that one step, not one each.
    +
    +## Two changes that overlap
    +
    +Two changes overlap when one would change what the other builds on: a rule one rewrites and the other
    +relies on, a name one removes and the other uses. Say which should land first, and why. A file both
    +touch is not an overlap by itself: the landing's question lists those, and the train settles them.

### Call 11

Command:
    git diff 2e006de77b5790d2fb83cb1d97549b7e37edd7b8...HEAD -- scripts
Exit: 0
Output:
             lines, _ = instructions(home, cfg["git"]["base"], alive)
    -        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
    +        # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
    +        # train under way as the text shows it, or null (524).
             print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                           "seeds": found["seeds"], "startable": found["startable"]},
                               "direction": direction_open(home, cfg),
                               "outcomes": outcomes, "instructions": lines,
    -                          "changes": _stalled_changes(root, home, a),
    -                          "deploys": deploys_of(home)}))  # fmt: skip
    +                          "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
    +                          "train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip
             return 0
         a["ready"] = ready_to_close(root) + held_by_rebase(home)
         a["deploys"] = deploys_of(home)
    +    a["factory"] = factory_enabled(home)[0]
    +    a["train"] = train_of(home)
         # Unconfigured, status shows only a count, so the intents behind it aren't read.
         cfg = load_config(home)[0]
         a["trunk"] = cfg["git"]["base"]

### Call 12

Command:
    git diff 2e006de77b5790d2fb83cb1d97549b7e37edd7b8...HEAD -- plugins docs README.md AGENTS.md
Exit: 0
Output:
    +  read*).
    +- **A command only the person can run** (outside the session's permissions, or one a step reserved
    +  for them) carries `!` before it, as they'd type it.
    +- **A step done since the last update** is dropped, and said in the next update's other parts if it
    +  matters.
    +
    +Keep it to what bears on a pick: a list the person won't read is no update. What goes in each part
    +fits what is being reported: an instruction may have no milestones, and an item may be a change, a
    +seed, a task or a step.

     ### When nothing changed

    @@ -212,7 +211,7 @@ The supervisor reuses what Claude Code already has rather than building its own.
     a bounded stretch the person sets ("until 010 lands"), and a self-paced `/loop` may be a fallback
     heartbeat between events: both optional, both the person's to start, never the supervisor's.
     Claude Code's task list is not used: it is off on current models, and it isn't a record the next
    -session can read. *Next for you* is a numbered list in the reply's markdown.
    +session can read. The update is plain markdown in the reply.

     ### After a summary

### Call 13

Command:
    grep -n -A28 "^def _close_line" scripts/sdlc.py; git log --oneline -3 2e006de77b5790d2fb83cb1d97549b7e37edd7b8; git log -1 -S"def _close_line" --format='%h %s' -- scripts/sdlc.py
Exit: 0
Output:
    14195-
    14196-def print_status(a: dict) -> None:
    14197-    print(f"{a['work']} — {len(a['open'])} open, {len(a['changes'])} total   today: {a['today']}")
    14198-    # What the status skill reads its side file for (524): said only when it is enabled, so a host
    14199-    # without the factory is told nothing of it.
    14200-    if a.get("factory"):
    14201-        print("■ Factory: enabled")
    14202-
    14203-    states = _by_state(a)
    14204-    # A landed change's deploy its close still runs is on its way, under Landing; every other
    14205-    # open deploy is the person's, under Needs you (488 R9).
    14206-    running = [d for d in a.get("deploys") or [] if d.get("running")]
    14207-    # The `~` legend once, after the last section that showed one.
    14208-    tildes = [k for k, (recs, _) in states.items() if any(r["unfilled"] for r in recs)]
    14209-    for key, label in STATUS_STATES:
    14210-        recs, closing = states[key]
    2e006de7 File 2026-12-22-18
    856d6961 Close 523-lifecycle-tables
    6234b975 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests
    f48f2ebd7 status groups its sections by the board's columns

### Call 14

Command:
    grep -n -A26 "^def put_back\b" scripts/sdlc.py scripts/run_records.py; grep -n -B3 -A20 "def held_by_rebase" scripts/sdlc.py
Exit: 0
Output:
    6990-    """Shipped or dropped changes a stopped rebase holds (a landing's, on a conflict its builder
    6991-    resolves), shaped as `ready_to_close()`'s: their worktree's HEAD is detached, so it can't see
    6992-    them, and the board keeps their cards (`rebasing_branches()`). Read-only."""
    6993-    trees = _change_trees(root)
    6994-    held = rebasing_branches(root, trees)
    6995-    out = []
    6996-    for tree, branch in trees:
    6997-        m = DIR_RE.match(branch)
    6998-        if branch not in held or not m:
    6999-            continue
    7000-        kind = _stage(work_dir(tree) / branch)
    7001-        if kind in ("shipped", "dropped"):
    7002-            out.append(
    7003-                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
    7004-                 "kind": kind}
    7005-            )  # fmt: skip
    7006-    return out
    7007-
    7008-
    7009-def put_back(home: Path, branch: str, trunk: str | None) -> bool:

