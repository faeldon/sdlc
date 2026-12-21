# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 45307524-2a1a-49dc-a110-b4532b36cc0a
Task: build

### Call 1

Command:
    ls .sdlc/work/513-autopilot-takes-scoped-seeds && cat .sdlc/work/513-autopilot-takes-scoped-seeds/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **A ranking only for the unranked seeds, placed among the rest by `next_up`'s order.** The intent's Outcome asks for "an order across the run's candidates". One order for the whole run is what the person approves and what the planner foll
    - **`low` means "only if there is room", enforced by the script.** That would be a second rule beside the order, and the order already puts `low` seeds last. It is left to the person as open question 3.

    ## Verification

    - `./check.sh` passes: ruff, the format check, the whole suite, and `claude plugin validate --strict`. The new and changed tests of R1–R16 are among those collected. A run that collects none of them is a failure.
    - `uv run --group dev pytest tests/test_autopilot.py tests/test_skills.py -q` passes. Healthy output lists no failure and no error, and `test_autopilot_grants_no_other_skills_writes` and `test_only_autopilot_names_by_autopilot` pass unedite
    - Each `checks.md` section of R17 exits 0 through `factory.py accept`.
    - **The person's:**
      - In a session on this checkout (`claude --plugin-dir <path-to-clone>`), run `/sdlc-factory:autopilot` with `--seeds` naming two or more unranked ideas, and a goal. Check four things:
        - The first preview says a ranking is needed and asks nothing.
        - The session drafts the ranking and the harness asks to allow the write.
        - The second preview's `shown` holds the ranking right after the goal, and the dialog offers `yes`, `change the ranking` and `no`.
        - `change the ranking` approves nothing and comes back with the ranking changed.
      - Then answer `no`. Nothing is written but the ranking file. An overnight run under a ranking is a paid run and the person's alone. Its `summary.md` should hold a `## Ranking` section, and `git diff` on `.sdlc/work/inbox.md` should be emp

    ?? .sdlc/work/513-autopilot-takes-scoped-seeds/
    722da0b5 Close 508-supervisor-reads-less
    81bb84e0 The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files
    c5d92be7 File 2026-12-21-8

### Call 2

Command:
    wc -l plugins/factory/scripts/autopilot.py tests/test_autopilot.py plugins/factory/skills/autopilot/SKILL.md plugins/factory/agents/autopilot-planner.md plugins/factory/README.md && ls .sdlc/work/513-autopilot-takes-scoped-seeds/runs && grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    1510:def apply_wave(main: Path, state: dict, got: dict) -> None:
    1537:def apply_landing(main: Path, state: dict, got: dict) -> None:
    1553:def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:
    1586:def state_copy(state: dict) -> dict:
    1590:def cancelled(main: Path) -> bool:
    1595:def run_loop(main: Path) -> int:
    1609:def _run_loop(main: Path) -> int:
    1660:def end_reason(state: dict) -> str:
    1672:def hand_back(main: Path, state: dict) -> None:
    1695:def end_run(main: Path, state: dict) -> int:
    1713:def register_moved(main: Path, state: dict) -> dict | None:
    1729:def summary(main: Path, state: dict) -> dict:
    1756:def plan_lines(plans: list[dict]) -> list[str]:
    1773:def write_summary(main: Path, state: dict) -> Path:
    1852:DEPLOY_STOPPED = "a landing's deploy stopped the run"
    1855:def preview_question(
    1885:def own_line(main: Path) -> str:
    1894:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    1961:def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    1993:def cmd_autopilot(

### Call 3

Command:
    sed -n 1,60p plugins/factory/scripts/autopilot.py && sed -n 250,560p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    def spent(main: Path, state: dict) -> list[str]:
        """Why nothing new may start (R27): a budget reached, the dollar cap or the hours spent."""
        why = []
        debt, risk = factory.run_records.review_debt(state), factory.run_records.change_risk(state)
        if debt["spent"] >= debt["limit"]:
            why.append(f"review debt {debt['spent']} reached its limit {debt['limit']}")
        if risk["spent"] >= risk["limit"]:
            why.append(f"change risk {risk['spent']} reached its limit {risk['limit']}")
        return why + hard_stops(main, state)


    def hard_stops(main: Path, state: dict) -> list[str]:
        """The dollar cap and the hours: once either is spent, no agent session starts at all."""
        why = []
        usd = run_usd(main, state)
        if usd >= state["bounds"]["usd"]:
            why.append(f"the run cost ${usd}, its cap ${state['bounds']['usd']}")
        if _since(state["started"]) >= state["bounds"]["hours"] * 3600:
            why.append(f"the run's {state['bounds']['hours']} hours are spent")

### Call 4

Command:
    sed -n 896,1065p plugins/factory/scripts/autopilot.py && sed -n 1233,1256p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        # The product doc's open outcomes and the direction's goals, read once for the wave (253).
        _, direction, _ = status_read(main) if planned["wave"] else ([], {}, None)
        opened, done = {s: m["change"] for s, m in state["seeds"].items() if m.get("change")}, []
        issues = {i.get("id"): i.get("issues", []) for i in items}
        lines = {w["seed"]: w for w in (planned.get("plan") or {}).get("wave") or []}
        for seed in planned["wave"]:
            if spent(main, state):
                break
            got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed), direction)
            if got.get("change"):
                opened[seed] = got["change"]
                state["calls"].append(got["call"])
            done.append(got)
        return {**planned, "opened": done}


    # ---------------------------------------------------------------- landing (R15, R21)


    def near(mine: dict) -> bool:

### Call 5

Command:
    sed -n 1553,1660p plugins/factory/scripts/autopilot.py && sed -n 1695,2042p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                                 "goal": fixed})  # fmt: skip
        if mode == "cancel":
            where = factory._slot_dir(main)
            with autopilot_lock(main) as held:
                if held or where is None:
                    return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
            (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
            return factory.emit({"state": "cancelling", "after": "the steps in flight"})
        state = read_state(main)
        if mode == "summary":
            if state is None:
                return factory.emit({"refusals": ["no autopilot run to summarise"]}, 1)
            with autopilot_lock(main) as held:
                return factory.emit({"running": not held, **summary(main, state)})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            return run_loop(main)

### Call 6

Command:
    grep -n "autopilot" plugins/factory/scripts/factory.py | grep -n "arg(\|cmd_autopilot\|add_parser\|goal" | head -30 && grep -n "^def \|^ITEMS\|^@pytest.fixture" tests/test_autopilot.py | head -150
Exit: 0
Output:
    3206:def test_the_running_code_cause_names_five_paths_at_most(tmp_path, monkeypatch) -> None:
    3214:def test_the_code_changed_reason_names_five_files_at_most(tmp_path, monkeypatch) -> None:
    3228:def test_a_train_in_flight_is_cancelled_once_when_the_code_changes(
    3273:def test_autopilot_holds_a_change_at_direct(tmp_path, monkeypatch) -> None:
    3290:def test_a_parked_build_step_takes_no_snapshot(tmp_path, monkeypatch, nxt) -> None:
    3314:def test_child_env_strips_the_agent_session_marker(monkeypatch) -> None:
    3323:def test_autopilot_never_answers_a_finding(tmp_path, capsys, monkeypatch) -> None:
    3336:def test_autopilot_holds_an_unseen_finding(tmp_path) -> None:
    3349:def test_autopilot_holds_an_open_look_and_never_answers_one(tmp_path, capsys, monkeypatch) -> None:
    3381:def test_autopilot_lands_shown_notes_as_its_own(tmp_path) -> None:
    3403:def test_autopilot_holds_its_own_amendment_answer(tmp_path) -> None:
    3424:def test_autopilots_replies_are_filed_redacted(tmp_path, capsys, monkeypatch, task, redact) -> None:
    3452:def test_autopilots_sessions_get_their_effort(tmp_path, capsys, monkeypatch, task) -> None:
    3486:def test_the_preview_question_names_the_deploy(tmp_path, capsys, fake_sdlc, no_env) -> None:
    3503:def test_land_batch_reads_a_deploy_stop(tmp_path, monkeypatch) -> None:
    3542:def test_a_deploy_stop_ends_the_run_and_begins_no_train_after(
    3574:def test_autopilot_never_answers_a_before_build_step(tmp_path, capsys, monkeypatch) -> None:
    3603:def test_the_preview_question_names_the_cleanup(tmp_path, capsys, fake_sdlc, no_env) -> None:
    3631:def test_land_batch_holds_a_change_that_sets_a_close_key(tmp_path, monkeypatch) -> None:
    3663:def test_autopilot_reads_a_parked_agent_as_no_failure(tmp_path, monkeypatch) -> None:

### Call 7

Command:
    cat plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --run
    ```

    Say that autopilot is running, its bounds, that `/sdlc-factory:autopilot` again shows where it
    stands and offers to stop it, and that its summary will be at
    `.sdlc/reports/autopilot/<id>/summary.md`. When the loop exits, read its JSON (`reason`, `goal`,
    `landed`, `in_flight`, `held`, `left`, `calls`, `debt`, `risk`, `register`, `usd`, `hours`,
    `summary`) and report it: why it ended, the goal, what landed, what is held and why, each seed left
    for the person as already fixed or wrong, each budget against its limit, whether the register grew
    faster than the run drained it, and where the summary and `escalations.md` are. Say plainly that every call in them was autopilot's, for the person to
    review, and that a call they disagree with is fixed forward.

    ## Out of scope

    - Approving anything but this one run: no other skill's WAIT, no standing permission.
    - Running any step of the loop in this session: the script runs every step, each as its own
      process, and this session only starts it, shows where it stands and stops it.
    - Writing or editing the run's records, a change's ledger or its summary.

### Call 8

Command:
    cat plugins/factory/agents/autopilot-planner.md
Exit: 0
Output:
    ```

    - **`- WAVE: <seed> — tier <1|2> — <why this order>`** opens the seed now, in the order of the
      lines. Its tier is your read of its size, never past the level; the intent-writer's own draft
      still decides it. Its why says the files it shares with what comes before or after it. No two
      WAVE seeds, and no WAVE seed and a change in flight, should touch the same code, so the wave
      lands without conflicts. Never more WAVE lines than the room.
    - **`- WAITS: <seed> — <why>`** keeps the seed for a later wave: what it waits on, or why it
      matters less to the goal now.
    - **`- LEAVE: <seed> — fixed|wrong|off-goal — <what shows it>`**, anywhere: `fixed` when the code
      already does what the seed asks, `wrong` when the seed misreads the code, each citing the
      repo-relative path that shows it (the script checks the path exists); `off-goal` when it doesn't
      serve the goal. A seed you leave is the person's to check: the run never retires, files or edits
      it, and no later wave offers it again.

    Place every candidate in exactly one line. A plan with no WAVE line opens nothing this wave: say,
    in each WAITS and LEAVE line, why. Never name a seed the brief doesn't list.

    You never edit, write, commit or run anything: autopilot's loop does every step, and the person
    reviews every call it made, and every seed you left, from its summary.

### Call 9

Command:
    sed -n 1,57p tests/test_autopilot.py && sed -n 515,725p tests/test_autopilot.py
Exit: 0
Output:
            "source": "register",
            "arg": "theme:drafts",
            "title": "the drafts theme",
            "serves": [],
            "scope": ["2026-11-21-1"],
        }, state["goal"]
        assert state["register"] == {"start": [S1]}, "a fenced example is no entry"
        assert state["bounds"] == {
            "seeds": [],
            "themes": ["drafts"],
            "usd": 10.0,
            "hours": 2.0,
            "level": 2,
        }
        assert state["config"]["debt"] == 12 and state["config"]["enabled"] is True
        assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"
        assert not list(root.glob(".sdlc/reports/**/*")), "nothing in a tree"


    def test_autopilot_config_is_read_from_the_base_branch(tmp_path, capsys, fake_sdlc, no_env) -> None:

### Call 10

Command:
    sed -n 860,1082p tests/test_autopilot.py
Exit: 0
Output:
        code, out = _loop(root, capsys)
        assert code == 0, out
        assert {p: (root / p).read_bytes() for p in kept} == kept, "231 R9: never written"
        state = ap.read_state(root)
        names = sorted(state["changes"])
        first, second = names
        assert [state["changes"][n]["place"] for n in names] == ["landed", "landed"], state["changes"]
        order = [(c, a[:2]) for c, a in steps.log]
        close_first = next(i for i, (c, a) in enumerate(steps.log) if a[:2] == ["train", "--run"])
        second_starts = next(i for i, (c, a) in enumerate(steps.log) if c == second)
        assert second_starts > close_first, order
        begins = steps.ran("train", "--begin")
        assert all(a[-2:] == ["--by", "autopilot"] for _, a in begins)
        intent = root / ".claude" / "worktrees" / second / ".sdlc" / "work" / second / "intent.md"
        text = intent.read_text(encoding="utf-8")
        assert f"depends_on: [{first.split('-')[0]}]" in text and "opened_by: autopilot" in text
        summary = (root / out["summary"]).read_text(encoding="utf-8")
        assert first in summary and second in summary and "2 hours" not in summary
        assert summary.count("(intent)") == 2
        assert not steps.ran("cases") and not steps.ran("run-cases") and not steps.ran("upgrade")

### Call 11

Command:
    sed -n 830,860p tests/test_autopilot.py && sed -n 2583,2640p tests/test_autopilot.py && sed -n 2718,2760p tests/test_autopilot.py && sed -n 2899,3035p tests/test_autopilot.py
Exit: 0
Output:
    import hashlib  # noqa: E402

    RUNS_IT = "touches the code this run runs:"
    OWN_IN_THIS_REPO = [
        "scripts/",
        "templates/",
        "guide/",
        "hooks/",
        ".claude-plugin/",
        "plugins/factory/scripts/",
        "plugins/factory/agents/",
        "plugins/factory/prompts/",
        "plugins/factory/.claude-plugin/",
    ]


    @pytest.mark.portable
    def test_own_paths_are_the_running_plugins_dirs_inside_main() -> None:
        """248 R1: read in place from this repo, the running code is the sdlc root's and the factory
        root's own directories, each one there, and nothing a step never executes."""

### Call 12

Command:
    grep -n "^GOAL_ITEMS\|^GOAL_DIRECTION\|^DIRECTION" tests/test_autopilot.py && sed -n "$(grep -n '^GOAL_ITEMS' tests/test_autopilot.py | cut -d: -f1),+20p" tests/test_autopilot.py && sed -n 2637,2716p tests/test_autopilot.py && sed -n 2760,2840p tests/test_autopilot.py
Exit: 0
Output:
            "no path": "names no repo path",
            "a path not there": "names no repo path",
            "a path outside": "names no repo path",
            "no kind": "needs a kind",
            "not a candidate": "not candidates: 2026-01-01-9",
            "past the room": "past the room for 1",
            "NONE": f"placed in no line: {S1}",
            "empty WAVE reason": "gives no reason",
            "empty LEAVE reason": "gives no reason",
        }
        for case, text in bad.items():
            level, room = (
                (1, 2) if case == "past the level" else (2, 1 if case == "past the room" else 2)
            )
            plan, why = ap.read_plan(tmp_path, _reply(tmp_path, text), found, room, level)
            assert plan is None and why and said[case] in why, (case, why)


    def test_a_seed_the_planner_leaves_is_left_for_the_person(tmp_path, capsys, monkeypatch) -> None:
        """R9: a seed the planner leaves as fixed is kept in the state with its kind and reason, never

### Call 13

Command:
    grep -n "^def _reports" -A15 plugins/factory/scripts/factory.py && grep -n "^REPORTS\|^ENTRY_RE" plugins/factory/scripts/../../../scripts/run_records.py && grep -n "FENCE_RE =" plugins/factory/scripts/factory.py && grep -n '"group"' scripts/sdlc.py | head -20
Exit: 0
Output:
    11504-    if not ignore.is_file():
    11505-        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    11506-    return reports
    11507-
    11508-
    11509-# ---------------------------------------------------------------- a seed built in one answer (261)
    11510-#
    11511-# `/sdlc-factory:build <seed id> …` opens and builds one register seed, or a group of them as one
    11512-# change (285), behind one question. Before the yes, everything is a private draft in the folder
    11513-# of the group's first id, its lead, under `.sdlc/reports/`, which ignores itself: `seed` writes
    11514-# `entry.md` (every entry, in order: the group's one record), the supervisor its draft `intent.md`
    3284:REPORTS = Path(".sdlc") / "reports"
    3400:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
    11352:FENCE_RE = re.compile(r"^\s*(```|~~~)")
    104:    return ("group", required, args)
    129:            if spec[0] == "group":
    3719:    arg("group", nargs="+", help='one group each: "<id> … as <slug> tier <n>"'),
    10667:                item["group"] = "ready" if rule in READY_RULES else "decide"
    14135:            ready = [i for i in nxt["items"] if i.get("group") == "ready"]
    14136:            decide = [i for i in nxt["items"] if i.get("group") != "ready"]

### Call 14

Command:
    cat .gitignore; grep -rn "sdlc/reports" scripts/sdlc.py | head -10; grep -n "A file with two or more\|_sha\b\|^def _sha" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    __pycache__/
    .pytest_cache/
    .ruff_cache/
    .claude/worktrees/
    .sdlc/terms.local
    .sdlc/hosts.local
    scripts/sdlc.py:4172:# left under `.sdlc/reports/shots/<change>/<label>/<role>/`.
    scripts/sdlc.py:5166:# `.sdlc/reports/` and is never pre-approved, like `accept`: each run is a paid model call.
    scripts/sdlc.py:5168:REPORTS = ".sdlc/reports"
    scripts/sdlc.py:5848:    """`.sdlc/reports/` in `home`, made when missing with its `*` `.gitignore`, so nothing written
    scripts/sdlc.py:5859:    """A fresh `cases-<date>-<n>` under `.sdlc/reports/`, which ignores itself, as `factory.py`'s
    scripts/sdlc.py:5994:    a fresh folder under `.sdlc/reports/`, and print each case's verdict, the scores beside the
    scripts/sdlc.py:10032:    ".sdlc/reports/harness-<date>.json, never committed",
    10124:    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None
    12263:def _sha(path: Path) -> str:
    12473:    shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
    12475:             "notes": _sha(notes) if notes.is_file() else None}  # fmt: skip
    12550:    elif tier == "2" and (not spec.is_file() or shown.get("spec") != _sha(spec)):
    12553:    if not intent.is_file() or shown.get("intent") != _sha(intent):
    12558:    if shown.get("notes") != (_sha(notes) if notes.is_file() else None):

### Call 15

Command:
    sed -n 12263,12270p plugins/factory/scripts/factory.py && sed -n 13370,13410p plugins/factory/scripts/factory.py && grep -n "autopilot" plugins/factory/scripts/factory.py | sed -n 1,200p | grep -n "add_parser\|\"autopilot\"" 
Exit: 0
Output:
    26:4373:        for d in ledger if d["decided_by"] == "autopilot"
    37:4470:        None if by == "autopilot" else "answer needs --by autopilot"
    39:4494:                 "answer": answer, "by": "autopilot"})  # fmt: skip
    41:4502:    arg("--by", choices=("autopilot",), required=True),
    54:6269:BY_VALUES = ("auto", "person", "autopilot")
    59:6323:    return BY_AUTOPILOT_REFUSED if by == "autopilot" and not autopilot_running(root) else None
    65:7047:    arg("--by", choices=("autopilot",), help="autopilot's run, under its lock: no other value"),
    67:7111:    robot = [d["id"] for d in move_answers(read_ledger(folder), "autopilot")]
    70:7154:    robot = [d["id"] for d in amend_answers(read_ledger(folder), "autopilot")]
    74:8005:                 "revise": "words", "recheck": "", "autopilot": "policy", "seed": "",
    75:8008:                  "upgraded": "decision answer round rel", "autopilot": "policy"},
    76:8021:                    "undone": "", "irreversible": "base touched", "autopilot": "policy",
    77:8041:        "autopilot": {"wave": "brief", "intent": "brief seed template"},
    78:8060:    "wave": ("autopilot",), "intent": ("autopilot",),
    101:10433:    return prompt_part(task, "autopilot", policy=policy)
    103:10439:        return prompt_part("autopilot", "wave", brief=brief)
    104:10440:    return prompt_part("autopilot", "intent", brief=brief, seed=seed, template=template)
    111:10471:    run = main / run_records.REPORTS / "autopilot" / state["id"]
    114:10516:                    {"purpose": "autopilot", "task": task}, effort=effort)  # fmt: skip
    134:13380:    "autopilot",

### Call 16

Command:
    grep -rn "rank order\|ready seeds\|ready group\|decide group" plugins/factory/prompts plugins/factory/README.md plugins/factory/skills docs README.md AGENTS.md plugins/factory/agents | head -30
Exit: 0
Output:
    plugins/factory/prompts/orienting.md:166:**Focus priorities.** One line for each ranked instruction, in rank order: its id, its short name
    plugins/factory/prompts/autopilot.md:10:You are autopilot's planner, while the person is away. Read ${brief}: the run's goal, its level (the highest tier it opens), the room it has, its candidates in rank order, already narrowed to the goal
    plugins/factory/README.md:1458:**What it takes.** The register's ready seeds within the bounds and the goal, in `next_up`'s
    plugins/factory/skills/autopilot/SKILL.md:109:register's ready seeds within the bounds, in rank order; a seed with an `Issue:` line only when

### Call 17

Command:
    sed -n 1,30p plugins/factory/prompts/autopilot.md && grep -n "autopilot.md\|prompts/autopilot" tests/*.py | head && sed -n 1430,1520p plugins/factory/README.md
Exit: 0
Output:
    each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,
    the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    it, and the risks to weigh. A call you disagree with is
    fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
    a session on Fable: `--begin` refuses while the base branch's `[models]` names it.

    ### Why these defaults

    The light depth's reviewers and the reviewers' model were chosen from what four light factory
    runs' landings caught that their build rounds had passed, read from each change's records (its
    `runs/costs.jsonl` for the models, its `reviews/` for what each round and each landing round kept):

    | Change | Tier | Build rounds | Ran in the rounds | The landing kept | A build round would have caught it with |
    |---|---|---|---|---|---|
    | 124 | 1 | 2 | code, ui, ux on haiku | ui: a heading outranking the drawer's title; ux: an unlabelled checkbox | the same ui and ux reviewers, on sonnet |
    | 125 | 1 | 1 | code on haiku | behaviour: "no gate configured" said when no base branch was read | the behaviour reviewer, absent from the light depth |
    | 129 | 2 | 1 | code, test on sonnet | test: no test for a rule the landing's rebase added | none: the code it named came with the rebase |
    | 131 | 1 | 1 | code on haiku | nothing; its landing gate failed on a machine path in a record | none: not a review's miss |

    - **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs

### Call 18

Command:
    git grep -n -i "eight\b" -- AGENTS.md docs README.md plugins/factory/README.md .sdlc/SDLC.md .sdlc/REVIEW.md tests | grep -iv "weight" | head -20
Exit: 0
Output:
    AGENTS.md:123:**Writes before a WAIT.** Eight, each a named exception to confirm-before-writing: ship's `base` and
    AGENTS.md:296:`review_rounds_of()`), are the three writes made with no WAIT outside the eight above, since each is
    plugins/factory/README.md:1360:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    tests/test_board_browser.py:416:        page = chromium.new_page(viewport={"width": width, "height": 900})
    tests/test_board_browser.py:454:    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    tests/test_board_browser.py:477:    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    tests/test_board_browser.py:515:    heights = [(lines.nth(i).bounding_box() or {"height": 0})["height"] for i in range(n)]
    tests/test_board_browser.py:579:    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    tests/test_board_browser.py:623:    context = chromium.new_context(viewport={"width": 1280, "height": 900}, permissions=permissions)
    tests/test_board_browser.py:669:    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    tests/test_board_browser.py:700:        viewport={"width": 1280, "height": 900}, permissions=["clipboard-read", "clipboard-write"]
    tests/test_board_browser.py:726:    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    tests/test_board_browser.py:763:    page = chromium.new_page(viewport={"width": 1280, "height": 900})
    tests/test_modules.py:391:    """The modules bound to `factory.py` but `name`: all eight others (500 R6)."""
    tests/test_modules.py:1076:    rules to its docstring: neither names a function it defines but the eight they named before."""

### Call 19

Command:
    git grep -n -i "writes\? before a WAIT\|write before a WAIT" | head; grep -n "Autopilot\b" plugins/factory/README.md | head; ls .sdlc/work/; cat .sdlc/work/513-autopilot-takes-scoped-seeds/runs/spec-questions.md | head -40
Exit: 0
Output:
    inbox.md

    **Resolved from the code**
    - **Why a named seed was dropped.** `candidates()` (`plugins/factory/scripts/autopilot.py`) skips every item whose `group` isn't `ready`, before it reads `bounds["seeds"]`. `decide` is `next_up`'s `idea` and `low` rules (`READY_RULES` in `s
    - **A theme goal would hide named seeds.** A theme goal's scope (`goal_scope()`) also lists only `ready` seeds. A named unranked seed would have been narrowed out under `theme:<name>`, so R4 widens the scope and leaves the naming rule to `c
    - **Open question 1, where the ranking lives.** It is a file in the main checkout's `.sdlc/reports/`, like `instruction.md`. The preview can't write a `shown` file (pinned write-free), so its hash goes back through `--begin --ranking`.
    - **Open question 2, which seeds the ranking covers.** It covers the whole run: every candidate, `ready` ones too, in one order, as the intent's Outcome says ("an order across the run's candidates").
    - **Open question 4, named or judged.** Yes. Each line carries `named` or `judged`, and the preview says "named by you" or "judged in scope by the supervisor", so the yes covers each.
    - **Open question 5, how to change the ranking.** It is a dialog answer, `change the ranking`, the third of three. It approves nothing.
    - **Seeds naming can't bring in.** A named seed that is waiting on an `After:`, or taken by an open change, is still no candidate: `next_up` leaves it out of its items, and this change doesn't override that.

    **Left for you**
    - **Open question 3, what priority does.** This draft has the order alone decide, with priority only shown and given to the planner. The other choice is `low` meaning "only if there is room". That would mean a script rule, for example: a `l
    - **A ninth write before a WAIT.** The skill's session writes the ranking file before the question, and AGENTS.md's list goes from eight to nine. That is a policy edit and yours to approve.
    - **No `Write` grant.** The draft keeps `Write` out of autopilot's `allowed-tools` (216 R7), so you get a permission prompt each time the ranking is drafted or redrafted. Granting it would mean editing that test, and letting this skill writ
    - **Begin removes the ranking file.** `--begin` deletes it after fixing the ranking into the state, as `instruct` deletes the files it reads. The other choice is keeping it, and letting a stale one block the next preview until it is rewritt

    **Nits:** the prompt offered none, the intent names none, and none is taken in, so the Requirements section has no `Nits taken in:` line.

    **Design notes:** every decision in them is a requirement (R1, R5–R13, R14) or listed under *Alternatives rejected*. They don't disagree with the intent, and they name no image or file I couldn't read.

### Call 20

Command:
    sed -n 1465,1490p tests/test_factory_seed.py; grep -n "def test_autopilot_grants_no_other_skills_writes" -A25 tests/*.py | head -40
Exit: 0
Output:
    tests/test_skills.py-2873-    said = sorted(r[len(prefix) : -1] for r in rules)
    tests/test_skills.py-2874-    assert said == sorted([
    tests/test_skills.py-2875-        "config *", "autopilot --preview *", "autopilot --begin *", "autopilot --run",
    tests/test_skills.py-2876-        "autopilot --summary", "autopilot --cancel",
    tests/test_skills.py-2877-    ]), said  # fmt: skip
    tests/test_skills.py-2878-    script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'
    tests/test_skills.py-2879-    for rule in map(_rule_regex, rules):
    tests/test_skills.py-2880-        for word in OTHER_WRITES:
    tests/test_skills.py-2881-            for tail in ("", " 012", " --run", " 012 --by autopilot"):
    tests/test_skills.py-2882-                assert not rule.match(f"{script} {word}{tail}"), (rule.pattern, word)
    tests/test_skills.py-2883-    tools = frontmatter.load(BY_ID["sdlc-factory:autopilot"])["allowed-tools"]
    tests/test_skills.py-2884-    assert not {"Write", "Edit", "Agent"} & set(tools), tools
    tests/test_skills.py-2885-
    tests/test_skills.py-2886-
    tests/test_skills.py-2887-def test_ship_s_context_pass_leaves_false_docs_to_the_docs_review() -> None:
    tests/test_skills.py-2888-    """227 R10: Step 3 names `docs.md`, and pass 4 hands its first question to `sdlc:docs` when
    tests/test_skills.py-2889-    the side file is named."""
    tests/test_skills.py-2890-    text = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_skills.py-2891-    step3 = " ".join(text.split("## Step 3")[1].split("\n## ")[0].split())
    tests/test_skills.py-2892-    assert "the docs review in `docs.md`" in step3

### Call 21

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "ready_group_within_bounds or unnamed_unranked or only_from_its_ranking or theme_goal_keeps" 2>&1 | tail -15
Exit: 0
Output:
            seed of the theme stays in; an unnamed one is still no candidate."""
            goal = ap.resolve_goal("theme:drafts", {"goals": [], "milestones": []}, ITEMS)[0]
    >       assert goal["scope"] == ["2026-11-21-1", "2026-11-21-3"], goal["scope"]
    E       AssertionError: ['2026-11-21-1']
    E       assert ['2026-11-21-1'] == ['2026-11-21-...2026-11-21-3']
    E
    E         Right contains one more item: '2026-11-21-3'
    E         Use -v to get more diff

    tests/test_autopilot.py:628: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_candidates_are_the_ready_group_within_bounds
    FAILED tests/test_autopilot.py::test_a_run_takes_an_unranked_seed_only_from_its_ranking
    FAILED tests/test_autopilot.py::test_a_theme_goal_keeps_a_named_unranked_seed
    3 failed, 1 passed, 139 deselected in 28.72s

### Call 22

Command:
    grep -n '"theme:tabs": \[\],\|"scope": \["2026-11-21-1"\],' tests/test_autopilot.py
Exit: 0
Output:
    753:        "scope": ["2026-11-21-1"],
    2662:        "theme:tabs": [],

### Call 23

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 50%]
    .......................................................................  [100%]
    143 passed in 25.42s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "ranking_orders" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 143 deselected in 26.89s

### Call 25

Command:
    grep -n "candidates(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:345:def candidates(
    plugins/factory/scripts/autopilot.py:429:    group, so a named unranked seed of it isn't narrowed out (`candidates()` lets in only the
    plugins/factory/scripts/autopilot.py:482:    found = candidates(items, bounds)
    plugins/factory/scripts/autopilot.py:486:        if goal and (n := len(candidates(items, bounds, None, goal))):
    plugins/factory/scripts/autopilot.py:929:    found = candidates(items, state["bounds"], state, state.get("goal"))
    plugins/factory/scripts/autopilot.py:1919:        pool = [*([{**proposed, "count": len(candidates(items, bounds, None, proposed))}]
    plugins/factory/scripts/autopilot.py:1924:    found = candidates(items, bounds, None, goal)

### Call 26

Command:
    grep -n "^import hashlib\|^import" tests/test_autopilot.py | head
Exit: 0
Output:
    12:import json
    13:import os
    14:import re
    15:import shlex
    16:import subprocess
    19:import pytest
    1012:import contextlib  # noqa: E402
    1013:import io  # noqa: E402
    1014:import threading  # noqa: E402
    3182:import hashlib  # noqa: E402

### Call 27

Command:
    sed -n 3178,3186p tests/test_autopilot.py
Exit: 0
Output:
    # ---------------------------------------------------------------- 248. the code the run runs


    import hashlib  # noqa: E402

    RUNS_IT = "touches the code this run runs:"
    OWN_IN_THIS_REPO = [
        "scripts/",

### Call 28

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "several_shapes or ranking_problem" 2>&1 | tail -4
Exit: 0
Output:
    FAILED tests/test_autopilot.py::test_each_ranking_problem_says_how_to_fix_it[twice]
    FAILED tests/test_autopilot.py::test_each_ranking_problem_says_how_to_fix_it[not a candidate]
    FAILED tests/test_autopilot.py::test_each_ranking_problem_says_how_to_fix_it[left out]
    15 failed, 144 deselected in 2.01s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "several_shapes or ranking_problem" 2>&1 | tail -15
Exit: 0
Output:
            path = _ranking(tmp_path, text)
            lines, problems, sha = ap.read_ranking(tmp_path, found)
    >       assert problems == [] and lines == RANKED, (shape, problems, lines)
    E       AssertionError: ('double dashes', [], [{'seed': '2026-11-21-3', 'place': 1, 'priority': 'high', 'by': 'judged', ...}, {'seed': '2026-11-21-1', 'place': 2, 'priority': 'normal', 'by': 'named', ...}])
    E       assert ([] == []
    E
    E         Use -v to get more diff and [{'seed': '20...'named', ...}] == [{'seed': '20...'named', ...}]
    E
    E         At index 0 diff: {'seed': '2026-11-21-3', 'place': 1, 'priority': 'high', 'by': 'judged', 'why': 'fixes the crash -- the one the instruction led with'} != {'seed': '2026-11-21-3', 'place': 1, 'priority': 'high', 'by': 'judged', 'w
    E         Use -v to get more diff)

    tests/test_autopilot.py:692: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_the_ranking_reads_in_several_shapes[double dashes]
    1 failed, 14 passed, 144 deselected in 0.19s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "several_shapes or ranking_problem" 2>&1 | tail -3
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 144 deselected in 0.36s

### Call 31

Command:
    grep -n "^def _change" -A25 tests/factory_helpers.py | head -40
Exit: 0
Output:
    110-) -> Path:
    111-    root = tmp_path / "repo"
    112-    root.mkdir(parents=True)
    113-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    114-    if config is not None:
    115-        (root / ".sdlc").mkdir()
    116-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    117-    _git(root, "init", "-q", "-b", "main")
    118-    _git(root, "add", "-A")
    119-    _git(root, "commit", "-q", "-m", "init")
    120-    _git(root, "checkout", "-q", "-b", branch)
    121-    folder = root / ".sdlc" / "work" / NAME
    122-    folder.mkdir(parents=True)
    123-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    124-    # Each as its writer leaves it, so the output checks (428) pass: a spec holds a requirement.
    125-    (folder / "spec.md").write_text(
    126-        "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
    127-    )
    128-    (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
    129-    return root

### Call 32

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "shows_the_ranking or asks_nothing_without or change_of_ranking or preview_writes_nothing" 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_autopilot_preview_writes_nothing - KeyEr...
    FAILED tests/test_autopilot.py::test_the_preview_shows_the_ranking - KeyError...
    FAILED tests/test_autopilot.py::test_the_preview_asks_nothing_without_a_needed_ranking
    FAILED tests/test_autopilot.py::test_the_question_offers_a_change_of_ranking
    4 failed, 158 deselected in 3.94s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "shows_the_ranking or asks_nothing_without or change_of_ranking or preview_writes_nothing or quotes_the_preview" 2>&1 | tail -15
Exit: 75
Output:
    513-autopilot-takes-scoped-seeds: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 34

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "shows_the_ranking or asks_nothing_without or change_of_ranking or preview_writes_nothing or quotes_the_preview" 2>&1 | tail -15
Exit: 75
Output:
    513-autopilot-takes-scoped-seeds: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 35

Command:
    grep -n "^def _run" -A12 tests/factory_helpers.py
Exit: 0
Output:
    132:def _run(capsys, fn, *args) -> tuple[int, dict]:
    133-    code = fn(*args)
    134-    return code, json.loads(capsys.readouterr().out)
    135-
    136-
    137-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    138-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    139-    folder.mkdir(parents=True, exist_ok=True)
    140-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    141-    tail = EVIDENCE if role == "behaviour" else ""
    142-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    143-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    144-    if role == "behaviour":

### Call 36

Command:
    grep -n '("a closed milestone", "M2 isn' -A40 tests/test_autopilot.py | head -45
Exit: 0
Output:
    933-    args = (ap.cmd_autopilot, root, "begin", None, None, usd, hours, None, goal)
    934-    if case in lock:
    935-        with lock[case](root) as held:
    936-            assert held
    937-            code, out = _run(capsys, *args)
    938-    else:
    939-        code, out = _run(capsys, *args)
    940-    assert code == 1 and any(why in r for r in out["refusals"]), out
    941-    assert _tree_state(root) == before, "nothing written"
    942-
    943-
    944-def test_autopilot_begin_writes_the_state_once(tmp_path, capsys, fake_sdlc, no_env) -> None:
    945-    root = _change(tmp_path)
    946-    _on_main(root, ENABLED)
    947-    (root / ".sdlc" / "work" / "inbox.md").write_text(
    948-        f"# Inbox\n\n> The register.\n\n```\n## [2026-01-01-1] [idea] An example\n```\n\n"
    949-        f"## [{S1}] [idea] Keep drafts\n\nKeep them.\n\n### [2026-11-21-8] not an entry\n",
    950-        encoding="utf-8",
    951-    )
    952-    code, out = _run(

### Call 37

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "shows_the_ranking or asks_nothing_without or change_of_ranking or preview_writes_nothing or quotes_the_preview or begin_refusals or begin_fixes or begin_writes" 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[a train runs-a train --run is under way]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[an autopilot runs-an autopilot --run is under way]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[no dollars-a dollar cap]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[no hours-need hours]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[a run is begun-an autopilot run is under way]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[no goal-the bounds need a goal (--goal), the one --preview named]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[a closed milestone-M2 isn't an open goal or milestone in the direction doc]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[unranked, no --ranking-2026-11-21-3 nobody ranked in the register, and no --ranking]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[--ranking, no file-holds no ranking: run --preview again and ask again]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[a changed ranking-the ranking changed since the preview showed it: run --preview again and ask again]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[a ranking with problems-priority "urgent" is none of high, normal or low]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[a ranking shown, no --ranking-and no --ranking: pass the hash --preview printed]
    FAILED tests/test_autopilot.py::test_autopilot_begin_refusals[--ranking not a hash---ranking is the sha256 --preview printed]
    FAILED tests/test_autopilot.py::test_begin_fixes_the_ranking_and_removes_its_file
    17 failed, 7 passed, 145 deselected in 43.02s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "begin_refusals or begin_fixes or begin_writes" 2>&1 | tail -15
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed, 150 deselected in 35.57s

### Call 39

Command:
    grep -n "^def test_a_seed_the_planner_leaves_is_left_for_the_person" tests/test_autopilot.py
Exit: 0
Output:
    3129:def test_a_seed_the_planner_leaves_is_left_for_the_person(tmp_path, capsys, monkeypatch) -> None:

### Call 40

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "gives_the_approved_order or keeps_the_approved_order" 2>&1 | tail -5
Exit: 75
Output:
    513-autopilot-takes-scoped-seeds: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 41

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "gives_the_approved_order or keeps_the_approved_order or places_every_candidate or wave_brief" 2>&1 | tail -5
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 167 deselected in 0.48s

### Call 42

Command:
    grep -n "^def _placeholders" -A20 plugins/factory/scripts/factory.py; grep -n "def test_summary_names_every_call_and_no_machine" -A38 tests/test_autopilot.py | head -45
Exit: 0
Output:
    2155-        "cost $",
    2156-        "## Landed",
    2157-        f"- {name}:",
    2158-        "## Calls autopilot made",
    2159-        f"{name} D2 (blocking)",
    2160-        f"{name} D1 (default)",
    2161-        f"{name} {S1} (intent)",
    2162-        "## Budgets",
    2163-        "Review debt: 5 of 12",
    2164-        "Change risk:",
    2165-        "## Risks to weigh",
    2166-        "fixed forward",
    2167-    ):
    2168-        assert said in summary, (said, summary)
    2169-    assert home not in summary and str(root) not in summary and "<home>" in summary
    2170-    escalations = (root / out["summary"]).with_name("escalations.md").read_text("utf-8")
    2171-    assert home not in escalations
    2172-
    2173-
    2174-def test_a_spent_budget_starts_nothing_and_lands_nothing_more(

### Call 43

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "ranked_run_leaves or summary_lists_the_ranking" 2>&1 | tail -25
Exit: 0
Output:
            """513 R15: `summary()`'s `ranking` is the state's lines, and `summary.md`'s `## Ranking`,
            right after `## Goal`, gives each as the preview showed it, defused like the rest; with no
            ranking, an empty list and the line saying the register's order was kept."""
            root = _repo(tmp_path)
            home = Path.home().as_posix()
            ranking = [{"seed": S3, "place": 1, "priority": "high", "by": "judged",
                        "why": f"the logs fill {home}/logs"},
                       {"seed": S1, "place": 2, "priority": "low", "by": "named", "why": "tonight"}]  # fmt: skip
            state = {"id": "20261122T000000Z", "started": "2026-11-22T00:00:00Z", "bounds": {},
                     "config": _config(), "goal": None, "plans": [], "seeds": {}, "changes": {},
                     "calls": [], "ranking": ranking}  # fmt: skip
    >       assert ap.summary(root, state)["ranking"] == ranking
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'ranking'

    tests/test_autopilot.py:3356: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_ranked_run_leaves_the_register_as_it_was
    FAILED tests/test_autopilot.py::test_the_summary_lists_the_ranking - KeyError...
    2 failed, 171 deselected in 20.09s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "ranked_run_leaves" 2>&1 | grep -E "^E |Error" | head -15
Exit: 0
Output:
    E       KeyError: 'ranking'
    tests/test_autopilot.py:1399: KeyError

### Call 45

Command:
    grep -n "the ranking it ran under\|What the run did, as data" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    1919:    """What the run did, as data: its time and cost, its goal and plans, each change by where it

### Call 46

Command:
    sed -n 1918,1923p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    def summary(main: Path, state: dict) -> dict:
        """What the run did, as data: its time and cost, its goal and plans, each change by where it
        stands, the seeds left for the person, its calls, the budgets and what spent them, each
        landed change's signals, and how the register moved."""
        changes = state.get("changes") or {}
        by_place = {p: [n for n, m in changes.items() if m["place"] == p] for p in PLACES}

### Call 47

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 41%]
    ........................................................................ [ 83%]
    .............................                                            [100%]
    173 passed in 25.17s

### Call 48

Command:
    grep -n "autopilot" tests/test_skills.py | head -30; grep -rn "Step 1 — The bounds" tests/ plugins/ docs/ | head
Exit: 0
Output:
    2820:BY_AUTOPILOT_RE = re.compile(r"(--)?by[ =]autopilot")
    2823:def test_only_autopilot_names_by_autopilot() -> None:
    2824:    """216 R6: no skill but autopilot's, side files included, holds `by autopilot`, `--by
    2825:    autopilot` or `by=autopilot`; and autopilot's own bash blocks never pass it, which only the
    2829:        if _id(skill) == "sdlc-factory:autopilot":
    2837:    own = _block_commands(_skill_text(BY_ID["sdlc-factory:autopilot"]))
    2844:    autopilot's script names neither."""
    2858:    autopilot = (ROOT / "plugins" / "factory" / "scripts" / "autopilot.py").read_text("utf-8")
    2859:    assert "reask" not in autopilot
    2862:# The writing commands of the other skills autopilot's rules must never reach.
    2867:def test_autopilot_grants_no_other_skills_writes() -> None:
    2868:    """216 R7: autopilot's `allowed-tools` holds a rule for each `factory.py` command it runs and
    2870:    rules = _bash_rules(BY_ID["sdlc-factory:autopilot"])
    2875:        "config *", "autopilot --preview *", "autopilot --begin *", "autopilot --run",
    2876:        "autopilot --summary", "autopilot --cancel",
    2881:            for tail in ("", " 012", " --run", " 012 --by autopilot"):
    2883:    tools = frontmatter.load(BY_ID["sdlc-factory:autopilot"])["allowed-tools"]
    2896:def test_autopilot_single_quotes_the_goal() -> None:
    2899:    text = (ROOT / "plugins" / "factory" / "skills" / "autopilot" / "SKILL.md").read_text(
    plugins/factory/skills/autopilot/SKILL.md:89:## Step 1 — The bounds (writes nothing)

### Call 49

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "drafts_the_ranking" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: the path the script reads
    E       assert '`.sdlc/reports/autopilot-ranking.md`' in " — The bounds (writes nothing) Ask the person, as plain text, for the run's goal and bounds: the goal (optional: a go... is null too) means asking the person for one and running `--p
    1 failed, 173 deselected in 0.40s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_autopilot.py tests/test_skills.py -k "autopilot or skill" 2>&1 | grep -E "^E |passed|failed|FAILED" | head -15
Exit: 0
Output:
    750 passed in 53.61s

### Call 51

Command:
    grep -rn "prompts/autopilot.md\|\"autopilot.md\"\|PROMPT_SHA\|prompt_sha" tests/*.py | head -5
Exit: 0
Output:
    tests/test_autopilot.py:292:    (folder / "runs" / "autopilot.md").write_text(
    tests/test_autopilot.py:1506:    record = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8")
    tests/test_autopilot.py:1813:    assert "decided by autopilot: D2" in (folder / "runs" / "autopilot.md").read_text("utf-8")
    tests/test_autopilot.py:2052:    record = (tree / ".sdlc" / "work" / first / "runs" / "autopilot.md").read_text("utf-8")
    tests/test_autopilot.py:2142:    record = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8")

### Call 52

Command:
    grep -n "\-\-begin\|autopilot --preview\|yes / no" plugins/factory/README.md | head -20; sed -n 1401,1430p plugins/factory/README.md
Exit: 0
Output:
    Each pass of the loop reads the off switch (`autopilot --cancel` writes
    `sdlc-factory-autopilot.cancel`, read between steps), the clock, the dollars spent and both
    budgets; takes one step for each change in flight, at most `parallel` at once, each as a
    subprocess of `factory.py`: `verdicts`' next step, through the same commands the build skill runs
    (`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its
    `Close` commit, a Tier 2's spec drafted and copied (`write-spec --by autopilot`); asks the planner
    for the next wave's plan while there is room (`agent --task wave`, its reply checked by the script)
    and the intent-writer for each seed's intent (`agent --task intent --seed`, its brief carrying the
    plan's tier and reason), opened by `sdlc.py new` with `idea:`, `serves:` (the goal's open
    outcomes, else the writer's, else `none`), the seed's `origin:`, its number in the heading and
    `opened_by: autopilot`; and
    lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.

    **No WAIT stops it, and none of its calls is yours.** An open default is answered as its default,
    a blocking call with its raiser's first option (`answer --by autopilot`), each
    ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's
    `escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    one, and holds a change with an open look (`a look only the person answers: D<n>`). `--by autopilot` is

### Call 53

Command:
    sed -n 123,140p AGENTS.md && sed -n 292,298p AGENTS.md
Exit: 0
Output:
    `land`'s WAIT, so the yes approves a failed case it has seen (`cmd_cases()`); and `/sdlc:bug`'s
    input file for a bug in the plugin, `UPSTREAM_INPUT` in the git common dir, which `upstream
    --render` turns into the exact body the WAIT shows, and which decides nothing and dirties no
    checkout. Its record, `UPSTREAM_RECORD`, is written only after the yes, and an upstream number never
    enters the host's issue records (`upstream_send()`). And the factory's seed path,
    `/sdlc-factory:build <register id> …`, which drafts a seed group's intent, the supervisor's
    design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves
    them to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command
    that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's
    `start --for build` on an approving hold that doesn't start for a reason other than still waiting
    ship's marker of the step a ship by hand is at, `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`,
    written by `base`, `resolve`, `preflight`, `accept` and `findings` only with `--shipping`, removed
    by `ship`, read by `shipping_of()` for the board and `status`, and holding ship's review rounds,
    which `findings --shipping` records and `preflight --fixes` and the question read,
    `review_rounds_of()`), are the three writes made with no WAIT outside the eight above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.

### Call 54

Command:
    sed -n 140,146p AGENTS.md
Exit: 0
Output:
    `start --for build` on an approving hold that doesn't start for a reason other than still waiting
    on its changes (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,
    vouched, before the build question: it only takes the earlier yes away, and never under autopilot
    (`cmd_start()`, `spend_hold()`). Never a stash (the stack is shared
    across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
    first-parent line, where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.

### Call 55

Command:
    grep -rn "reports" defaults/ skills/setup/ 2>/dev/null | head -5; grep -n "_reports(main)\|_reports(root)" plugins/factory/scripts/factory.py | head -5; grep -n "def cmd_config" -A30 plugins/factory/scripts/factory.py | grep -n "_reports" 
Exit: 0
Output:
    defaults/PRODUCT.md:13:> - ~~O2. Exports open in a spreadsheet~~ Done: 0 failed-export reports since 1.4.0
    skills/setup/drafts.md:34:**`product` or `project`**: that doc is the one item to draft, even though `readiness` reports
    skills/setup/drafts.md:140:  a change's artifacts are committed with it, and `readiness` reports an ignored `.sdlc/work/`. A
    skills/setup/drafts.md:160:- **The health doc** (`docs.health`, `.sdlc/HEALTH.md`), when `readiness` reports it
    skills/setup/drafts.md:163:  it reports: each finding, what it means here, and the response tier it usually gets. Fill its
    2558:        _reports(root)
    11969:    _reports(main)
    13003:    where = _reports(root) / "shots" / folder.name / label / role
    13085:    reports = _reports(root)

### Call 56

Command:
    grep -n "^\*\*Autopilot: " -A4 AGENTS.md | head -6
Exit: 0
Output:
    386:**Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
    387-approves a bounded run in which intents are opened and specs copied and built on unseen. Its state
    388-(`AUTOPILOT_STATE`) and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is
    389-a subprocess told by `AUTOPILOT_RUN_ENV`, which `factory.py` takes out of its own env as it starts
    390-(`take_markers()`), as it does `TRAIN_RUN_ENV`, so no host command, `sdlc.py`, git hook or agent it

### Call 57

Command:
    grep -n "autopilot-ranking.md" plugins/factory/README.md
Exit: 0
Output:
    1468:<why>`, and writes it to `.sdlc/reports/autopilot-ranking.md` in the main checkout (ignored by the

### Call 58

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py accept --help 2>&1 | head -15
Exit: 0
Output:
    usage: factory.py accept [-h] id

    positional arguments:
      id

    options:
      -h, --help  show this help message and exit

### Call 59

Command:
    f=plugins/factory/agents/autopilot-planner.md && tr -s '[:space:]' ' ' < "$f" | grep -qF 'in the order the person approved' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'only with a WAITS or LEAVE line saying why' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'out of the approved order'
Exit: 0
Output:
    (Bash completed with no output)

### Call 60

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'and the named `decide` seeds' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '.sdlc/reports/autopilot-ranking.md' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`--begin --ranking <hash>`' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'out of the approved order'
Exit: 0
Output:
    (Bash completed with no output)

### Call 61

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Writes before a WAIT.** Nine, each a named exception' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "And autopilot's ranking, \`.sdlc/reports/autopilot-ranking.md\`" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'outside the nine above'
Exit: 0
Output:
    (Bash completed with no output)

### Call 62

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_an_unnamed_unranked_seed_stays_out 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: (None, ['2026-11-21-1', '2026-11-21-2', '2026-11-21-3'])
    E           assert ('2026-11-21-3' not in ['2026-11-21-1', '2026-11-21-2', '2026-11-21-3'])
    1 failed in 0.14s

### Call 63

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_run_takes_an_unranked_seed_only_from_its_ranking 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: ('no key', [{'id': '2026-11-21-2', 'title': 'Keep tabs', 'group': 'ready', 'rule': 'priority', ...}, {'id': '2026-11-21-3', 'title': 'Maybe export', 'group': 'decide', 'rule': 'idea', ...}])
    E           assert ['2026-11-21-...2026-11-21-3'] == ['2026-11-21-2']
    E

### Call 64

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_ranking_orders_the_candidates 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ['2026-11-21-1', '2026-11-21-2', '2026-11-21-3']
    E       assert ['2026-11-21-...2026-11-21-3'] == ['2026-11-21-...2026-11-21-2']
    E

### Call 65

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_theme_goal_keeps_a_named_unranked_seed 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ['2026-11-21-1']
    E       assert ['2026-11-21-1'] == ['2026-11-21-...2026-11-21-3']
    E

### Call 66

Command:
    uv run --group dev pytest -q "tests/test_autopilot.py::test_the_ranking_reads_in_several_shapes[backticks]" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ('backticks', [], [])
    E       assert ([] == []
    E

### Call 67

Command:
    uv run --group dev pytest -q "tests/test_autopilot.py::test_each_ranking_problem_says_how_to_fix_it[left out]" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ('left out', [])
    E       assert ('d2bcd7c0f49f839ede099d165825892d07133266bc811e4b872481150132417b' and 0 == 1)
    E        +  where 0 = len([])

### Call 68

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_preview_shows_the_ranking 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ['Goal:', '- Keep drafts "Keep drafts", stated in the bounds: 2 candidates within the bounds', '- or theme:drafts "the...w with --goal <it>, and this question asked again', 'Bounds:', '- seeds: 2026-11-21-1, 2026-11-
    E       assert ['Bounds:', '... parallel: 3'] == ['Ranking (pr...y the person']
    E

### Call 69

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_preview_asks_nothing_without_a_needed_ranking 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'goal': {'source': 'stated', 'arg': 'Keep drafts', 'title': 'Keep drafts', 'serves': [], ...}, 'alternatives': [{'arg...es': [], 'usd': 20.0, 'hours': 6.0, ...}, 'config': {'enabled': True, 'parallel': 3, 'wait': 30
    E       assert (0 == 0 and 'Run autopilot toward Keep drafts "Keep drafts" (stated) until $20.0 or 6.0 hours are spent, review debt reaches 12 or...what touches a guard or a contract, and lands the rest in batches as by=autopilot, pushed as
    1 failed in 0.24s

### Call 70

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_question_offers_a_change_of_ranking 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: Run autopilot toward M1 "Drafts reopen" (direction) until $5.0 or 1.0 hours are spent, review debt reaches 40 or change risk 30, or you turn it off: it plans seeds from the register toward that goal within these boun
    E       assert (('within these bounds' + ", in the order of the ranking shown (the run's own, never written to the register)") + ', opens their intents') in 'Run autopilot toward M1 "Drafts reopen" (direction) until $5.0 or 1.0 hours are sp
    1 failed in 0.14s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "test_autopilot_begin_refusals and changed" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
            513 R10: a ranking needed and not passed, passed with no file, changed since the preview, or
    E       AssertionError: {'state': 'begun', 'id': '20261221T151030Z', 'bounds': {'seeds': ['2026-11-21-1', '2026-11-21-3'], 'themes': [], 'usd'...'hours': 2.0, ...}, 'goal': {'source': 'stated', 'arg': 'Keep drafts', 'title': 'Keep drafts',
    E       assert (0 == 1)

### Call 72

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_begin_fixes_the_ranking_and_removes_its_file 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: the file is taken into the state
    E       assert not True
    E        +  where True = exists()

### Call 73

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_wave_brief_gives_the_approved_order 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       IndexError: list index out of range
    1 failed in 0.15s

### Call 74

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_wave_brief_gives_the_approved_order 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: - 2026-11-21-1 [None] Keep drafts (idea, theme none)
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x10745c930>('— high, named by the person: named for tonight')

### Call 75

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_planner_keeps_the_approved_order 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E               AssertionError: None
    E               assert ({'groups': [{'risk': 'Drafts get lost', 'wave': [{'seed': '2026-11-21-2', 'tier': 1, 'why': 'first', 'group': 'Drafts ...'Drafts get lost'}], 'waits': [{'seed': '2026-11-21-3', 'why': 'after them', 'group': 'Drafts g
    1 failed in 0.42s

### Call 76

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_ranked_run_leaves_the_register_as_it_was 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: the register is read only
    E       assert b'# Inbox\n\n...ority: high\n' == b'# Inbox\n\n...gs\n\nTrim.\n'
    E

### Call 77

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_summary_lists_the_ranking 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError:
    E         - none: the candidates kept the register's order
    E

### Call 78

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_skill_drafts_the_ranking_the_script_reads 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ['  - \'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --begin *)\'', 'uv run --qui...ory.py autopilot --begin --usd <usd> --hours <hours> --goal <goal.arg> --themes <theme…> --seed
    E       assert (2 == 1)
    E        +  where 2 = len(['  - \'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --begin *)\'', 'uv run --qui...ory.py autopilot --begin --usd <usd> --hours <hours> --goal <goal.arg> --themes <theme…> --se

### Call 79

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_skill_drafts_the_ranking_the_script_reads 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ['uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --begin --usd <usd> --hours <hours> --goal <goal.arg> --themes <theme…> --seeds <id…> --level <tier>']
    E       assert (1 == 1 and False)
    E        +  where 1 = len(['uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --begin --usd <usd> --hours <hours> --goal <goal.arg> --themes <theme…> --seeds <id…> --level <tier>'])

### Call 80

Command:
    git diff --stat && git diff plugins/factory/scripts/autopilot.py | grep -n "and False\|if not r else\|ranking_lines(\[\])\|Priority: high\|not ranking\[\"lines\"\] else" ; echo "---"; grep -n "and False" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
     AGENTS.md                                   |  14 +-
     plugins/factory/README.md                   |  27 +-
     plugins/factory/agents/autopilot-planner.md |   7 +
     plugins/factory/prompts/autopilot.md        |   2 +-
     plugins/factory/scripts/autopilot.py        | 305 ++++++++++++++++---
     plugins/factory/scripts/factory.py          |   6 +-
     plugins/factory/skills/autopilot/SKILL.md   |  65 +++--
     tests/test_autopilot.py                     | 437 +++++++++++++++++++++++++++-
     8 files changed, 786 insertions(+), 77 deletions(-)
    ---

### Call 81

Command:
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py tests/test_autopilot.py && uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py tests/test_autopilot.py
Exit: 1
Output:
    3353 |     ranking = [{"seed": S3, "place": 1, "priority": "high", "by": "judged",
    3354 |                 "why": f"the logs fill {home}/logs"},
    3355 |                {"seed": S1, "place": 2, "priority": "low", "by": "named", "why": "tonight"}]  # fmt: skip
         |                                                                                                     ^^^^^
    3356 |     state = {"id": "20261122T000000Z", "started": "2026-11-22T00:00:00Z", "bounds": {},
    3357 |              "config": _config(), "goal": None, "plans": [], "seeds": {}, "changes": {},
         |

    E501 Line too long (102 > 100)
        --> tests/test_autopilot.py:3429:101
         |
    3427 |     assert f"`{ap.RANKING_FILE.as_posix()}`" in step1, "the path the script reads"
    3428 |     for said in ("`ranking.needed`", "`ranking.path`", "`Write`", "every candidate", "`high`",
    3429 |                  "`normal`", "`low`", "`named`", "`judged`", "why", "`--preview` again"):  # fmt: skip
         |                                                                                                     ^^
    3430 |         assert said in step1, said
    3431 |     assert "`<n>. <seed> — <high|normal|low> — <named|judged> — <why>`" in step1
         |

    Found 8 errors.

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fixes = {
        "plugins/factory/scripts/autopilot.py": [445, 511, 514],
        "tests/test_autopilot.py": [686, 1399, 3165, 3355, 3429],
    }
    for f, lines in fixes.items():
        p = Path(f)
        text = p.read_text(encoding="utf-8").split("\n")
        for n in lines:
            line = text[n - 1]
            if line.endswith("  # fmt: skip"):
                text[n - 1] = line[: -len("  # fmt: skip")]
            else:
                print("no skip tail at", f, n, repr(line[-30:]))
        p.write_text("\n".join(text), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 15, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    2 files left unchanged

### Call 83

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    fixes = {
        "plugins/factory/scripts/autopilot.py": [445, 511, 514],
        "tests/test_autopilot.py": [686, 1399, 3165, 3355, 3429],
    }
    for f, lines in fixes.items():
        p = Path(f)
        text = p.read_text(encoding="utf-8").split("\n")
        for n in lines:
            line = text[n - 1]
            if line.endswith("  # fmt: skip"):
                text[n - 1] = line[: -len("  # fmt: skip")]
            else:
                print("no skip tail at", f, n, repr(line[-30:]))
        p.write_text("\n".join(text), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py tests/test_autopilot.py
Exit: 1
Output:
    no skip tail at tests/test_autopilot.py 686 '  1.   2026-11-21-3  —  high")'
    2 files reformatted
    E501 Line too long (102 > 100)
       --> tests/test_autopilot.py:686:101
        |
    684 |         "any case": RANKING_TEXT.replace("— high — judged", "— HIGH — Judged").replace(
    685 |             "normal — named", "Normal — NAMED"),
    686 |         "extra spaces": RANKING_TEXT.replace("1. 2026-11-21-3 — high", "  1.   2026-11-21-3  —  high")
        |                                                                                                     ^^
    687 |         .replace("— named — named by", "—   named  —  named by"),
    688 |         "with a fence": RANKING_TEXT + "\n```\n3. 2026-11-21-2 — low — judged — an example\n```\n",
        |

    Found 1 error.

### Call 84

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    443 files already formatted
    All checks passed!

### Call 85

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_factory_seed.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 10%]
    ........................................................................ [ 16%]
    ........................................................................ [ 21%]
    ........................................................................ [ 26%]
    ........................................................................ [ 32%]
    ........................................................................ [ 37%]
    ........................................................................ [ 43%]
    ........................................................................ [ 48%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 70%]
    ........................................................................ [ 75%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 91%]
    ........................................................................ [ 97%]
    .......................................                                  [100%]
    1335 passed in 87.94s (0:01:27)

### Call 86

Command:
    git grep -n -e "--goal" -- docs README.md plugins/factory/README.md AGENTS.md | head -20
Exit: 0
Output:
    plugins/factory/README.md:1439:**What it runs toward.** One goal (`--goal`), from one of three sources: stated by you (any text);

### Call 87

Command:
    ! git grep -n -i -e "Writes before a WAIT\.\*\* Eight" -e "outside the eight above" -- AGENTS.md docs README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 88

Command:
    ! git grep -n -e "register's ready seeds within the bounds and the goal, in \`next_up\`'s$" -e "a theme's, its ready seeds" -- docs README.md plugins/factory/README.md plugins/factory/scripts/autopilot.py plugins/factory/skills
Exit: 1
Output:
    plugins/factory/README.md:1463:**What it takes.** The register's ready seeds within the bounds and the goal, in `next_up`'s

### Call 89

Command:
    ! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "in \`next_up\`'s order; a seed whose"
Exit: 0
Output:
    (Bash completed with no output)

### Call 90

Command:
    ! git grep -n "a theme's, its ready seeds" -- plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 91

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 513
Exit: 1
Output:
    E         ...Full output truncated (3 lines hidden), use '-vv' to show

    tests/test_prompts.py:607: AssertionError
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw2] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [147] == []
    E
    E         Left contains one more item: 147
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[autopilot-wave]
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    2 failed, 7625 passed, 69 skipped in 462.13s (0:07:42)

### Call 92

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[autopilot-wave]" 2>&1 | tail -2; git diff tests/prompts/autopilot-wave.txt | grep "^[-+]" | cut -c1-200
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[autopilot-wave]
    1 failed in 0.07s
    --- a/tests/prompts/autopilot-wave.txt
    +++ b/tests/prompts/autopilot-wave.txt
    -You are autopilot's planner, while the person is away. Read .sdlc/reports/autopilot/20261121T000000Z/briefs/wave.md: the run's goal, its level (the highest tier it opens), the room it has, its candid
    +You are autopilot's planner, while the person is away. Read .sdlc/reports/autopilot/20261121T000000Z/briefs/wave.md: the run's goal, its level (the highest tier it opens), the room it has, its candid

### Call 93

Command:
    uv run --group dev pytest -q tests/test_prompts.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 60%]
    ...............................................                          [100%]
    119 passed in 3.84s

### Call 94

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '**Writes before a WAIT.** Nine, each a named exception' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "And autopilot's ranking, \`.sdlc/reports/autopilot-ranking.md\`" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'outside the nine above'
Exit: 0
Output:
    (Bash completed with no output)

### Call 95

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 513
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 96

Command:
    git status --short && git log --oneline -1
Exit: 75
Output:
    513-autopilot-takes-scoped-seeds: the machine's slots stayed short for 302.7s, so the command didn't run

