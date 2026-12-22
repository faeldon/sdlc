# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: de332413-d326-4d97-8420-7080b580451c
Task: review

### Call 1

Command:
    ls .sdlc/work/523-lifecycle-tables .sdlc/work/523-lifecycle-tables/build .sdlc/work/523-lifecycle-tables/reviews; git log --oneline -8; git status --short | head; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    round-1.md
    0557a75b Close 522-handover-is-a-close-key
    0ed6a1c2 A change that sets `land_deploy_handover` is a `commands` signal at its landing
    438ee483 Close 521-board-page-tests-under-node
    6f695d18 The board's page-text tests that still read the page's source run its code under node instead
    dba21484 Close 520-autopilot-ranking-file-safe
    677c6d54 Autopilot's ranking file is ignored before it is written, and its ranking never pushes the bounds out of the dialog
    5d37c5e0 Close 519-patch-round-lifecycle
    de5a1210 A patch round's states are declared once, and every reader of them, the landing first, handles each
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
    cpus=1

### Call 2

Command:
    git diff --stat HEAD; git status --short; ls .sdlc/work/523-lifecycle-tables/runs; git log main --oneline -1
Exit: 0
Output:
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    217e4355 File 2026-12-22-12

### Call 3

Command:
    git diff HEAD -- scripts plugins/factory/scripts
Exit: 0
Output:
     # spec-writer's draft, shown before the run's one gate.
    -STARTS = {
    -    "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
    -}
    +STARTS = {"build": run_records.STAGE_LIFECYCLE["starts"]}
     # The approver's answer on a `checks.md` changed since the person's yes (`--task land-checks`).
     CHECKS_RE = re.compile(r"^CHECKS: (HARMLESS|ESCALATE)\s*$")
     # A problem in code the change didn't touch: filed for later, never reworked.
    @@ -2460,7 +2462,7 @@ SEEN_RE = re.compile(r"^SEEN: (.+?)\s*$")
     HOLD_POLL = 30
     HOLD_WAIT = 6600
     # Where a hold may start: a change no builder has started.
    -HOLDS = {(1, "plan"), (2, "plan"), (2, "design")}
    +HOLDS = run_records.STAGE_LIFECYCLE["holds"]
     DEP_ID_RE = re.compile(r"[^\s\[\],'\"]+")
     DEP_ITEM_RE = re.compile(r"^\s+-\s*(\S.*?)\s*$")
     NAMED_SPAN_RE = re.compile(r"`([^`\n]+)`")
    @@ -2556,6 +2558,21 @@ def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) ->
    ...
    </persisted-output>

### Call 4

Command:
    uv run --group dev pytest -q -n 1 --durations=15 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_feature_map.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 73%]
    ........................................................................ [ 97%]
    .......                                                                  [100%]
    ============================= slowest 15 durations =============================
    6.34s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    5.05s call     tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    4.11s call     tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    3.05s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    1.56s call     tests/test_deploy_lifecycle.py::test_a_close_goes_ahead_only_in_the_states_the_table_lets_it
    1.55s call     tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does
    1.47s call     tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1.46s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    1.36s call     tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]
    1.31s call     tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    1.27s call     tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    1.23s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.hold_wait]
    1.21s call     tests/test_patch_lifecycle.py::test_the_landing_takes_only_the_states_the_declaration_lets_land
    1.20s call     tests/test_modules.py::test_every_git_call_gets_git_env
    1.12s call     tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[restart]
    295 passed in 91.85s (0:01:31)

### Call 5

Command:
    grep -rnE "(factory\.py\"?|scripts/factory.py) stage |\bstage NNN|\"stage\", |cmd_stage\(|set_stage\(" plugins/factory --include=*.py --include=*.md | grep -v "^Binary"
Exit: 0
Output:
    plugins/factory/README.md:769:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every `stage`, it makes only a move `STAGE_LIFECYCLE` declares, never one back from `
    plugins/factory/scripts/autopilot.py:97:        ("stage", "{num}", "design"), ("stage", "{num}", "build"),
    plugins/factory/scripts/autopilot.py:99:    "start": (("stage", "{num}", "build"),),
    plugins/factory/scripts/autopilot.py:110:    "finish": (("stage", "{num}", "test"),),
    plugins/factory/scripts/factory.py:35:    uv run --script factory.py stage 008 test
    plugins/factory/scripts/factory.py:287:    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
    plugins/factory/scripts/factory.py:6969:def set_stage(text: str, stage: str, today: str) -> tuple[str, list[str]]:
    plugins/factory/scripts/factory.py:6990:def cmd_stage(root: Path, ident: str, stage: str) -> int:
    plugins/factory/scripts/factory.py:7001:    text, unplaced = set_stage(was, stage, date.today().isoformat())
    plugins/factory/scripts/factory.py:7031:    return cmd_stage(root, args.id, args.stage)
    plugins/factory/scripts/factory.py:7181:    out.update({k: data.get(k) for k in ("tier", "stage", "created", "kept")})
    plugins/factory/scripts/factory.py:7878:    text, unplaced = set_stage(intent.read_text(encoding="utf-8"), "build", today)
    plugins/factory/skills/build/SKILL.md:23:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
    plugins/factory/skills/build/SKILL.md:435:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
    plugins/factory/skills/build/SKILL.md:436:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
    plugins/factory/skills/build/SKILL.md:646:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test

### Call 6

Command:
    grep -nE "stage|patch|restart" plugins/factory/skills/build/SKILL.md | sed -n '1,200p'
Exit: 0
Output:
    427:change as `seed.md` says. With a `restart`, `rerun.md` says what runs in place of `write-spec` and
    428:`stage`; after the yes on a rerun whose `start` gave `reask`, or a `parked` with `expired` true,
    435:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
    436:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
    440:nothing, with no draft, off a Tier 2 at `stage: plan`, or once `spec.md` is no longer its scaffold;
    443:run only the last `stage`.
    457:It lists each change at `stage: build` with the step its supervisor owes (`next`), whose step
    499:   `words.md` says how it is recorded. A finding still open at `stage: test` is offered by
    504:     restart's or an upgrade's round has none: go back to step 1. At an upgrade's round the
    507:     the round limit counted from `P`. At a restart's round the builder is a fresh
    594:     never patch it.
    627:   - **`precheck`**: the decision is in, the change is still at `stage: build`, and it has a
    640:     for the change, reported; it stays at `stage: build`. Never run `factory.py accept` here: it
    642:   - **`handback`**: the decision is in and readable, and the change is still at `stage: build`.
    646:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    649:     A refusal is a stop for the change, reported; it stays at `stage: build`.
    650:   - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
    651:   - **`stop`**: report its `problems` for the change, and leave it. It stays at `stage: build`,
    654:     never patch a verdict in, and never reset a commit. **A stop whose
    702:what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split

### Call 7

Command:
    sed -n 80,140p plugins/factory/scripts/autopilot.py; sed -n 310,400p plugins/factory/scripts/patch_round.py; sed -n 7865,7895p plugins/factory/scripts/factory.py; grep -nE "cmd_start|\"restart\"|\"patch\"|start.*--for build" plugins/factory/scripts/autopilot.py | head -30
Exit: 0
Output:
        if words and read_restart_words(folder, words) is None:
            why = f"{words} isn't a `- [x] {words} (person, restart): …` line in decisions.md"
            return emit({"refusals": [why]}, 1)
        today = date.today().isoformat()
        text, unplaced = set_stage(intent.read_text(encoding="utf-8"), "build", today)
        if unplaced:
            return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
        archive = folder / restart["archive"]
        if not restart["under_way"]:
            if archive.exists():
                why = f"{restart['archive']} exists already: an archived decision is never written over"
                return emit({"refusals": [why]}, 1)
            record = folder / restart["record"]
            record.parent.mkdir(parents=True, exist_ok=True)
            body = f"RESTART: {restart['archive']}\n" + (f"WORDS: {words}\n" if words else "")
            record.write_text(body, encoding="utf-8", newline="\n")
            (folder / "decision.md").rename(archive)
        intent.write_text(text, encoding="utf-8", newline="\n")
        out = {"change": folder.name, "archive": restart["archive"], "round": restart["round"]}
        return emit(out | {"record": restart["record"], "words": words, "stage": "build"})

### Call 8

Command:
    grep -nE "stage|build" plugins/factory/skills/build/patch-round.md plugins/factory/skills/build/rerun.md plugins/factory/skills/build/seed.md 2>/dev/null | grep -E "stage <|factory.py stage|stage: (build|test)" 
Exit: 0
Output:
    plugins/factory/skills/build/patch-round.md:3:Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
    plugins/factory/skills/build/patch-round.md:8:A change at `stage: test` keeps its decision when an answer changes after its last build round, a
    plugins/factory/skills/build/rerun.md:20:resumed rather than new (a change at `stage: build`, an upgraded run, a reask), since Fable starts
    plugins/factory/skills/build/rerun.md:26:**An escalated change can go back to the factory.** At `stage: test` with a `decision.md` that opens
    plugins/factory/skills/build/rerun.md:37:On a run stopped at `stage: build` whose reading names a stop with `way` `reask`, `start` also gives
    plugins/factory/skills/build/rerun.md:76:`build/round-<R>.restart.md`, renames `decision.md` to `decision-<n>.md` and sets `stage: build`,

### Call 9

Command:
    grep -nE "def (spec_step|_spec|start_step|_start)\b|\"spec\"|\"start\"|AUTOPILOT_STEPS\[" plugins/factory/scripts/autopilot.py | head -30
Exit: 0
Output:
    64:DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}
    85:PLACES = ("waiting", "spec", "start", "building", "ready", "landed", "held")
    95:    "spec": (
    96:        ("agent", "{num}", "--task", "spec"), ("write-spec", "{num}", "--by", "autopilot"),
    99:    "start": (("stage", "{num}", "build"),),
    841:    """`AUTOPILOT_STEPS[step]` filled, one argv a template; a `{role}` template once a role."""
    843:    for template in AUTOPILOT_STEPS[step]:
    886:    if mine["place"] in ("spec", "start"):
    891:        copied = {"kind": "spec", "change": name, "id": "spec", "text": "spec.md copied unseen",
    893:        calls = [copied] if mine["place"] == "spec" else []
    918:    if nxt in ("stop", "upgrade", "spec", "move", "amend", "rewrite"):
    921:               "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip
    1781:                mine["place"] = "spec" if mine["tier"] == 2 else "start"
    1784:        if mine["place"] in ("spec", "start", "building") and not hard:
    1933:    start = list(reg.get("start") or [])
    1937:    return {"start": len(start), "end": len(end), "filed": filed, "drained": drained,
    2258:                 "config": cfg, "goal": fixed, "register": {"start": register_ids(main)},

### Call 10

Command:
    sed -n 870,930p plugins/factory/scripts/autopilot.py; sed -n 1760,1800p plugins/factory/scripts/autopilot.py; grep -nE "def cmd_write_spec" -A40 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    7127-        written = not _scaffold(spec.read_text(encoding="utf-8"))
    7128-    except OSError:
    7129-        written = True
    7130-    if written:
    7131-        refusals.append("spec.md is no longer the scaffold: a person's text is never written over")
    7132-    if refusals:
    7133-        return emit({"change": folder.name, "refusals": refusals}, 1)
    7134-    shutil.copyfile(draft, spec)
    7135-    return emit({"change": folder.name, "to": spec.relative_to(root).as_posix()})
    7136-
    7137-
    7138-@command(
    7139-    "write-spec",
    7140-    "copy runs/spec-draft.md into spec.md, once",
    7141-    arg("id"),
    7142-    arg("--by", choices=("autopilot",), help="autopilot's run, under its lock: no other value"),
    7143-)
    7144-def cli_write_spec(root: Path, args) -> int:
    7145-    return cmd_write_spec(root, args.id, args.by)
    7146-

### Call 11

Command:
    grep -niE "stage|shipped|hand ?back|Step 4" plugins/factory/skills/build/patch-round.md; sed -n 222,234p plugins/factory/skills/build/SKILL.md; grep -rn "set_stage\|stage: shipped\|\"stage\"" plugins/factory/scripts/train.py plugins/factory/scripts/landing.py | head -30
Exit: 0
Output:
    confirm-before-writing, as ship's `base` is: it moves only the change's own branch, never stashes,
    merges the base or forces, and prints the command that undoes it. Its `state`: `current`,
    `fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run
    that stopped part way at `stage: build`, one upgraded to Tier 2 at any stage, or a change `start`
    gave a `patch`, which moves
    nothing, since its rounds were gated and reviewed on
    the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
    was. A conflict git can't settle is aborted and refused, naming its files: the person resolves it
    with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before the run's yes.
    **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not `start`'s: it is
    plugins/factory/scripts/landing.py:2314:    if meta.get("stage") not in prechecks:
    plugins/factory/scripts/landing.py:2384:        "stage"
    plugins/factory/scripts/landing.py:2674:    if meta.get("stage") not in lands or decision is None:
    plugins/factory/scripts/landing.py:2677:        meta.get("stage") == "shipped"
    plugins/factory/scripts/landing.py:2684:        # A commit a person made, `stage: shipped` in it: never amended into or committed over.
    plugins/factory/scripts/landing.py:2703:    at_test = meta.get("stage") == "test"
    plugins/factory/scripts/landing.py:2746:    landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    plugins/factory/scripts/landing.py:2751:    if meta.get("stage") == "test":
    plugins/factory/scripts/landing.py:2828:    elif meta.get("stage") == "shipped" and factory.patch_round.patch_unamended(root, folder):
    plugins/factory/scripts/landing.py:3311:        if base is None or t["stage"] == "dropped" or record is None:

### Call 12

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main repo && cd repo && git config user.email t@example.com && git config user.name t && git commit -q --allow-empty -m init && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables && uv run --quiet --script "$P"/scripts/sdlc.py new reopen-drafts --tier 1; echo "new=$?"; git worktree list; echo "$S"
Exit: 0
Output:
      created  <tmp>/tmp.98W6Ca226G/repo/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)

    ■ 001-reopen-drafts — tier 1, stage: plan
        next: fill in <tmp>/tmp.98W6Ca226G/repo/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome → Approach)
    new=0
    <tmp>/tmp.98W6Ca226G/repo  a6e70fb [main]
    <tmp>/tmp.98W6Ca226G
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 13

Command:
    cd <tmp>/tmp.98W6Ca226G/repo && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 test; echo "stage-test=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "stage-build=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "rerun=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md
Exit: 0
Output:
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    stage-test=1
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    stage-build=1
    {
      "refusals": [
        "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"
      ]
    }
    rerun=1
    stage: plan
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 14

Command:
    cd <tmp>/tmp.98W6Ca226G/repo && git checkout -q -b 001-reopen-drafts && git add -A && git commit -qm new && echo ok
Exit: 0
Output:
    ok
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 15

Command:
    cd <tmp>/tmp.98W6Ca226G/repo && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 test; echo "plan-to-test=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "plan-to-build=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "rerun=$?"; git commit -qam build; uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; git log --oneline -3; grep stage: .sdlc/work/001-reopen-drafts/intent.md
Exit: 0
Output:
      "change": "001-reopen-drafts",
      "stage": "build"
    }
    rerun=0
    {
      "change": "001-reopen-drafts",
      "reached": "build",
      "paths": [],
      "refusals": [
        ".sdlc/work/001-reopen-drafts/intent.md has no `## Dropped` section saying why, or it's still a prompt"
      ],
      "done": [],
      "worktree": "<tmp>/tmp.98W6Ca226G/repo"
    }
    drop=1
    b856b64 build
    4a2ab9d new
    a6e70fb init
    stage: build
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 16

Command:
    cd <tmp>/tmp.98W6Ca226G/repo && P=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; printf '\n## Dropped\n\nNot needed any more.\n' >> .sdlc/work/001-reopen-drafts/intent.md && uv run --quiet --script "$P"/scripts/sdlc.py drop 001; echo "drop=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; uv run --quiet --script "$P"/scripts/sdlc.py ship 001; echo "ship=$?"; uv run --quiet --script "$P"/plugins/factory/scripts/factory.py stage 001 build; echo "stage-dropped=$?"; grep stage: .sdlc/work/001-reopen-drafts/intent.md; git status --short
Exit: 0
Output:
      "refusals": [],
      "done": [
        "stamp",
        "add",
        "commit"
      ],
      "worktree": "<tmp>/tmp.98W6Ca226G/repo"
    }
    drop=0
    stage: dropped
    ⚠  001-reopen-drafts is dropped: /sdlc:close 001 records it. Not stamping.
    ship=1
    {
      "refusals": [
        "001-reopen-drafts is at stage: dropped, which this moves to nowhere, never to build"
      ]
    }
    stage-dropped=1
    stage: dropped
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/523-lifecycle-tables

### Call 17

Command:
    git diff HEAD -- AGENTS.md docs/CONTRIBUTING.md plugins/factory/README.md README.md docs/PROCESS.md
Exit: 0
Output:
     ESCALATE whose only reasons are answers to build (nothing open, no `## Reconsider the approach`),
    -and at `stage: shipped` for a change a train put back. Its question and preview name each answer
    +and at `stage: shipped` for a change a train put back. While a landing train still has the change
    +to land, `start --for build`, `patch` and `restart` all refuse, naming the train: finish it or
    +stop it first. Its question and preview name each answer
     with your words for it, each kept line, a carried fix and the round's gate and review. After your
     yes, `patch` records what the round is sent and the tree it opens on, `build/patch-<k>.ask.md`,
     then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    @@ -1699,8 +1701,9 @@ listed in this repo's `[review] sensitive` too; it commits nothing, leaving ever
     `landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in
     `scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
     `factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    -`run_records.py`. Each docstring is its module's
    -rules: change a rule
    +`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    +`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
    +`docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule
     there, not here.

     The build loop's one reading, `loop_state()`, which `verdicts` prints and `agent` builds its

