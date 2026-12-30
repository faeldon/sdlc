# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d7c48375-6242-4c32-a060-5d84fd700de0
Task: build

### Call 1

Command:
    ls .sdlc/work/729-*/ && cat .sdlc/work/729-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Another's, standing still:** begin nothing, and leave the changes `ready`. With nothing else to
      do, end the run, naming the train and `/sdlc-factory:land` as the way on.

    Before that, a `ready` change whose `Close` commit is already on the base branch is placed `landed`.
    `--preview` warns when a train is under way, while the person is still there to finish it.

    **Ending a crashed run.** With no loop holding the lock and a state with no end, `--cancel` takes the
    lock and ends the run through `end_run()`, as a cancelled one, which writes the summary. It doesn't
    touch a train the run left. It names it with the two ways on, `/sdlc-factory:land` and
    `train --stop`. With no unfinished run it refuses as now.

    **Tests,** in `tests/test_autopilot.py` unless named above: two landed changes reach the cap; a cap,
    an hour limit and a cancel each reached mid-train send one `train --cancel`, with the right reason; a
    proposed train is left alone; each of the three cases of a train already there; a change that landed
    during a crash; `--cancel` on a dead run, then `--begin`. The README's *Autopilot* and the skill say
    what changed.
    ?? .sdlc/work/
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 2

Command:
    wc -l plugins/factory/scripts/autopilot.py tests/test_autopilot.py && ls .sdlc/work/729-*/build .sdlc/work/729-*/runs; grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    1857:def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:
    1899:def state_copy(state: dict) -> dict:
    1903:def cancelled(main: Path) -> bool:
    1908:def run_loop(main: Path) -> int:
    1922:def _run_loop(main: Path) -> int:
    1973:def end_reason(state: dict) -> str:
    1985:def hand_back(main: Path, state: dict) -> None:
    2008:def end_run(main: Path, state: dict) -> int:
    2026:def register_moved(main: Path, state: dict) -> dict | None:
    2042:def summary(main: Path, state: dict) -> dict:
    2072:def plan_lines(plans: list[dict]) -> list[str]:
    2089:def write_summary(main: Path, state: dict) -> Path:
    2177:DEPLOY_STOPPED = "a landing's deploy stopped the run"
    2180:def preview_question(
    2220:LOCAL_LANDS = "lands the rest in batches as by=autopilot"
    2224:PR_LANDS = (
    2230:def own_line(main: Path) -> str:
    2239:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    2324:def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    2356:def cmd_autopilot(

### Call 3

Command:
    sed -n 1,135p plugins/factory/scripts/autopilot.py && sed -n 160,360p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        return (when or _now()).strftime(TIME_FORMAT)


    def _since(stamp: str) -> float:
        """Seconds since `stamp`."""
        then = datetime.strptime(stamp, TIME_FORMAT).replace(tzinfo=UTC)
        return (_now() - then).total_seconds()


    # ---------------------------------------------------------------- the register's candidates


    def status_items(main: Path) -> tuple[list[dict], str | None]:
        """`sdlc.py status --json`'s `next_up` items, through the `sdlc.py` of the factory's own
        version, or why they can't be read (`status_read()`, without the direction)."""
        items, _, why = status_read(main)
        return items, why


    def candidates(

### Call 4

Command:
    sed -n 720,770p plugins/factory/scripts/autopilot.py && sed -n 830,915p plugins/factory/scripts/autopilot.py && sed -n 1490,1720p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                 if not (state["seeds"].get(s) or {}).get("change")]  # fmt: skip
        for s in mine.get("after") or []:
            change = (state["seeds"].get(s) or {}).get("change")
            if change and change.split("-")[0] not in mine["depends"]:
                mine["depends"].append(change.split("-")[0])
        base = factory._base(main)
        closed = list(factory.closes(main, base)[0]) if base else []
        for dep in mine["depends"]:
            if not any(factory.names_change(n, dep) for n in closed):
                waits.append(dep)
        return not waits, ", ".join(waits) or None


    def hold(main: Path, state: dict, name: str, why: str) -> None:
        mine = state["changes"][name]
        mine.update(place="held", why=why)
        note(main, state, name, f"held: {why}")


    def note(main: Path, state: dict, name: str, line: str) -> None:

### Call 5

Command:
    sed -n 1720,2180p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                  f"{json.dumps(risk['by_change'])}", "", "## Risks to weigh", ""]  # fmt: skip
        for name in data["landed"]:
            texts = [t for _, t in changes[name].get("signals") or []]
            lines.append(f"- {name}: {'; '.join(texts) or 'no signal'}")
        lines += ["- nothing landed"] if not data["landed"] else []
        lines += ["", "## Fixing a call", "", FIXED_FORWARD, ""]
        path = run_dir(main, state) / "summary.md"
        text = factory._placeholders("\n".join(lines), main)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    # ---------------------------------------------------------------- the command


    # The run's end when a landing's deploy stopped (448 R14, 488 R14).
    DEPLOY_STOPPED = "a landing's deploy stopped the run"


    def preview_question(

### Call 6

Command:
    sed -n 2180,2414p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                                 "goal": fixed, **({"ranking": ranked} if ranked else {})})  # fmt: skip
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

### Call 7

Command:
    grep -n "_autopilot_running" -A50 scripts/board.py | head -90; grep -n "def train_running\|def read_train\|TRAIN_STATE\|def train_state\|RUN_UNDER_WAY\|\"by\"\|def _train_lock\|def cmd_train\b\|def cmd_train" plugins/factory/scripts/train.py plugins/factory/scripts/factory.py plugins/factory/scripts/run_records.py scripts/run_records.py 2>/dev/null | head -40
Exit: 0
Stages: 2 0
Output:
    plugins/factory/scripts/train.py:3795:def train_running(root: Path) -> bool:
    plugins/factory/scripts/train.py:3816:            return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
    plugins/factory/scripts/train.py:3950:    fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
    plugins/factory/scripts/train.py:4242:                    if reading.get("by") == "autopilot" or spent >= MERGE_WAIT:
    plugins/factory/scripts/factory.py:4956:                 "answer": answer, "by": "autopilot"})  # fmt: skip
    plugins/factory/scripts/factory.py:9251:    row = {"by": "person", "words": words, "names": named, "until": None, "points": [],
    plugins/factory/scripts/factory.py:9304:        append_instruction(root, {"kind": "set", "id": ident, "by": "person", **given}, refuse)
    plugins/factory/scripts/factory.py:9366:        append_instruction(root, {"kind": "close", "id": ident, "by": "person", "why": "said"},
    plugins/factory/scripts/factory.py:13775:def read_train(root: Path) -> dict | None:
    scripts/run_records.py:309:TRAIN_STATE = "sdlc-factory-train.json"
    scripts/run_records.py:572:INSTRUCTION_LINE_KEYS = ("id", "at", "by", "words", "names", "until", "points")
    scripts/run_records.py:593:        need = {"line": INSTRUCTION_LINE_KEYS, "close": ("id", "at", "by", "why"),
    scripts/run_records.py:594:                "set": ("id", "at", "by")}.get(kind)  # fmt: skip
    scripts/run_records.py:723:            "by": field(OWED_BY_RE), "at": at}  # fmt: skip
    scripts/run_records.py:845:    `TRAIN_STATE`."""
    scripts/run_records.py:1163:            item = {"id": m.group(2), "by": m.group(3), "text": words}
    scripts/run_records.py:1175:                found["findings"].append({"id": m.group(2), "by": m.group(3), "text": m.group(5)})
    scripts/run_records.py:1179:            item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
    scripts/run_records.py:1725:def train_state(train: dict | None, held: bool) -> str | None:
    scripts/run_records.py:2028:    """Who opened a patch round, from its ask record's text (581 R5): `{"by": "train", "train":

### Call 8

Command:
    sed -n 210,240p plugins/factory/scripts/train.py; sed -n 3700,3830p plugins/factory/scripts/train.py; sed -n 13770,13790p plugins/factory/scripts/factory.py; sed -n 880,970p plugins/factory/scripts/train.py
Exit: 0
Output:
        # A far-behind change whose move `fresh` refused other than on a conflict is left out from
        # the start, as ejected on a refusal: nothing was stacked or committed, so there is nothing to
        # put back (415). One whose conflict git couldn't settle stays live, its conflict met at its
        # first stack (580).
        for name, reason in said.items():
            state["changes"][name]["ejected"] = reason
            state["ejections"].append({"change": name, "reason": reason, "cause": "refusal",
                                       "first": False})  # fmt: skip
        state["marshal"]["plan"] = "due" if len(train_live(state)) >= 2 else None
        write_train(main, state)
        _log_train(main, {"began": state["began"]})
        out = {"state": "begun", "order": state["order"], "by": by, "base": base, "tip": tip}
        if brought or left or kept:
            out["brought_up"] = brought
            out["left_out"] = [{"change": n, "reason": why} for n, why in said.items()]
            out["to_resolve"] = [{"change": n, "reason": why} for n, why in kept.items()]
        if pulls:
            out["pull"] = pulls
        # The checks still to run before each commit, read on the trees as brought up (632 R3).
        out["accept"] = []

### Call 9

Command:
    sed -n 970,990p plugins/factory/scripts/train.py; grep -n "def accept_due" -A30 plugins/factory/scripts/landing.py | head -40; grep -n "^def \|^@pytest.fixture" tests/test_autopilot.py | head -150
Exit: 0
Stages: 0 0
Output:
    3283:def test_a_goal_only_narrows_the_candidates() -> None:
    3315:def test_the_preview_proposes_a_goal_when_none_is_stated() -> None:
    3350:def test_the_preview_names_a_goal_from_the_direction_doc(
    3396:def _goal_state(goal: dict | None, level: int = 2) -> dict:
    3401:def test_the_wave_brief_names_the_goal() -> None:
    3414:def _reply(tmp_path: Path, text: str) -> dict:
    3432:def test_the_planner_places_every_candidate(tmp_path) -> None:
    3517:def _three_ranked() -> list[dict]:
    3533:def test_the_wave_brief_gives_the_approved_order() -> None:
    3553:def test_the_planner_keeps_the_approved_order(tmp_path) -> None:
    3581:def test_a_seed_the_planner_leaves_is_left_for_the_person(tmp_path, capsys, monkeypatch) -> None:
    3618:def test_the_intent_brief_carries_the_plan(tmp_path, capsys, monkeypatch) -> None:
    3641:def _register(root: Path, *ids: str) -> None:
    3649:def test_the_summary_says_whether_the_register_grew(tmp_path) -> None:
    3712:def test_the_summary_lists_the_ranking(tmp_path) -> None:
    3747:def test_a_run_begun_without_a_goal_resumes(tmp_path, capsys, monkeypatch) -> None:
    3774:def test_the_skill_quotes_the_preview_question() -> None:
    3790:def test_the_skill_drafts_the_ranking_the_script_reads() -> None:
    3841:def test_own_paths_are_the_running_plugins_dirs_inside_main() -> None:
    3851:def test_own_paths_are_none_for_a_plugin_read_from_outside(tmp_path) -> None:

### Call 10

Command:
    grep -n "^def \|^@pytest.fixture" tests/test_autopilot.py | sed -n 150,400p; sed -n 1441,1660p tests/test_autopilot.py
Exit: 0
Output:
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


    def test_a_ranked_run_leaves_the_register_as_it_was(tmp_path, capsys, monkeypatch) -> None:

### Call 11

Command:
    sed -n 2037,2100p tests/test_autopilot.py; sed -n 2552,2572p tests/test_autopilot.py; sed -n 4036,4081p tests/test_autopilot.py; sed -n 1,66p tests/test_autopilot.py
Exit: 0
Output:
    def _common(root: Path) -> Path:
        return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


    @pytest.fixture
    def no_env(monkeypatch):
        monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)


    def _under_lock(root: Path, monkeypatch):
        """The run lock held by this process, as the loop holds it, and the env its children get."""
        monkeypatch.setenv(
            factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.run_records.AUTOPILOT_RUN_LOCK)
        )
        return ap.autopilot_lock(root)


    # ---------------------------------------------------------------- A. who decided (R1–R5)

### Call 12

Command:
    grep -n "autopilot\|^def " tests/test_land_pr.py | grep -n "autopilot" | head -40; grep -n "test_the_bands_figures_are_autopilots" -r tests | head
Exit: 0
Stages: 0 0
Output:
    48:663:@pytest.mark.parametrize("by", ["person", "auto", "autopilot"])
    50:670:    if by == "autopilot":
    51:671:        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    61:792:    cancel is read between reads; a train begun by autopilot ends after one read; a merge seen
    62:816:    factory.train.write_train(root, {**state, "by": "autopilot"})
    72:1042:# ---------------------------------------------------------------- R20: autopilot
    73:1045:def test_autopilot_builds_on_while_a_proposal_waits(tmp_path, monkeypatch) -> None:
    74:1046:    """R20: a train stopped at `wait` is no stop to autopilot: no `train --stop`, the change
    75:1050:    ap = factory.autopilot
    103:1593:def test_autopilot_s_train_stops_on_a_red_check_and_moves_no_branch(
    104:1596:    """708 R10: autopilot's train, where today's rule ejects, stops on a red check: the branch is
    105:1599:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    106:1600:    tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys, "autopilot")
    tests/test_modules.py:3182:def test_the_bands_figures_are_autopilots(tmp_path) -> None:

### Call 13

Command:
    sed -n 1042,1130p tests/test_land_pr.py; sed -n 3150,3240p tests/test_modules.py
Exit: 0
Output:
        text = (folder / records.AUTOPILOT_NOTES).read_text(encoding="utf-8")
        found = [m.groups() for m in map(records.AUTOPILOT_NOTE_RE.match, text.splitlines()) if m]
        assert found == [("D3", "default", "50, one screen (a list)")], text


    def test_agents_md_names_every_state_write() -> None:
        """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
        its review rounds)."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for name in ("SHIP_MARKER", "UPDATE_CACHE", "CI_CACHE", "PR_CACHE", "REGISTER_CACHE"):
            assert name in agents, name
        updates = agents[agents.index("**Updates:") :]
        updates = " ".join(updates[: updates.index("\n\n")].split())
        assert "SHIP_MARKER" in updates and "six writes made with no WAIT" in updates
        assert "five writes made with no WAIT" not in updates
        # 558 R22: the register on GitHub issues' reading is the fifth.
        assert "PR_CACHE" in updates and "REGISTER_CACHE" in updates
        # 674 R12: the retrospective's test times reading is the sixth, and *Retrospectives* says so.
        assert "TESTS_READING" in updates
        retros = agents[agents.index("**Retrospectives:") :]

### Call 14

Command:
    grep -n "^def run_cost\|^def closes\b\|^def closes(" -A30 plugins/factory/scripts/factory.py | head -90; grep -n "^def cost\b\|^def cost(" -A30 scripts/run_records.py
Exit: 0
Output:
    2513-        try:
    2514-            row = json.loads(line)
    2515-        except ValueError:
    2516-            row = None
    2517-        if not isinstance(row, dict) or not isinstance(row.get("session"), str):
    2518-            unknown += 1 if line.strip() else 0
    2519-            continue
    2520-        runs += 1
    2521-        duration += row["duration_ms"] if isinstance(row.get("duration_ms"), int) else 0
    2522-        if isinstance(row.get("cost_usd"), int | float) or row["session"] not in last:
    2523-            last[row["session"]] = row
    2524-    usd, by_role, by_model = 0.0, {}, {}
    2525-    for row in last.values():
    2526-        value = row.get("cost_usd")
    2527-        if not isinstance(value, int | float):
    2528-            unknown += 1
    2529-            continue
    2530-        usd += value
    2531-        for split, key in ((by_role, "role"), (by_model, "model")):
    2532-            name = str(row.get(key) or "unknown")

### Call 15

Command:
    sed -n 11544,11560p plugins/factory/scripts/factory.py; grep -n "COSTS" plugins/factory/scripts/*.py scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/board.py:1347:        f"{work}/*/{sdlc.run_records.COSTS.as_posix()}",
    scripts/board.py:1360:        costs = sdlc._git(home, "show", f"{at}/{sdlc.run_records.COSTS.as_posix()}")
    scripts/closing.py:388:        costs = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.run_records.COSTS.as_posix()}")
    scripts/retro.py:1443:    "DECISION_FILE", "LEDGER_FILE", "CONFLICTS", "COSTS", "EJECTIONS", "MEND_CAUSES", "MENDED",
    scripts/run_records.py:370:COSTS = Path("runs") / "costs.jsonl"
    scripts/run_records.py:371:# What each row of `COSTS` was for, the parts that bought nothing, and the record of a train's
    scripts/run_records.py:951:        text = _text_or_empty(folder / COSTS)
    scripts/run_records.py:971:        text = _text_or_empty(folder / COSTS)
    scripts/run_records.py:2344:    `started` is the earliest start among `COSTS`' timed rows (`timed_rows()`), else
    scripts/run_records.py:2348:    rows = timed_rows(_text_or_empty(folder / COSTS))
    scripts/run_records.py:2507:    path = folder / COSTS
    scripts/run_records.py:2852:    (`SPEC_SESSIONS`) exists; `models`, the distinct, sorted models of the `COSTS` rows whose role
    scripts/run_records.py:2880:    for row in _json_rows(read(COSTS.as_posix()) or ""):
    scripts/run_records.py:3016:    for line in (show(COSTS.as_posix()) or "").splitlines():
    scripts/run_records.py:3035:    `SESSION_STARTS`, written as its session starts, else of `COSTS`, written as it ends; a row
    scripts/run_records.py:3038:    for rel in (SESSION_STARTS, COSTS):
    scripts/run_records.py:3146:    for row in _json_rows(show(COSTS.as_posix()) or ""):
    scripts/run_records.py:3322:    for row in _json_rows(show(COSTS.as_posix()) or ""):
    scripts/run_records.py:3453:    COSTS.as_posix(),
    scripts/run_records.py:4766:            read(COSTS.as_posix())

### Call 16

Command:
    sed -n 1340,1375p scripts/board.py; sed -n 3005,3030p scripts/run_records.py; sed -n 380,400p scripts/closing.py
Exit: 0
Output:
            ready = tip

        def before_landing(role: str, rows: list[tuple[datetime, datetime, str]]):
            done = [r for r in rows if r[2] == role and (landing is None or r[0] < landing)]
            return max(done)[1] if done else None

        if factory:
            costs = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.run_records.COSTS.as_posix()}")
            timed = sdlc.run_records.timed_rows(costs or "")
            source = "runs"
            if not timed:
                timed = [
                    (e["ts"], e["ts"] + timedelta(milliseconds=e["ms"]), e["role"])
                    for e in events
                    if e["kind"] == "subagent"
                ]
                source = "transcripts"
            if timed:
                first = min(r[0] for r in timed)
                return first, before_landing("approver", timed), landing, [r[:2] for r in timed], source

### Call 17

Command:
    grep -rn "_autopilot_running\|autopilot_band\|def _autopilot_read" tests scripts/board.py | head; grep -n "^def work_rel" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_board.py:5364:def test_the_autopilot_band_is_built_from_its_state() -> None:
    scripts/board.py:36:question. While `/sdlc-factory:autopilot` has run, `autopilot` is its band (`autopilot_band()`):
    scripts/board.py:231:        "changes": changes, "autopilot": autopilot_band(home, now),
    scripts/board.py:437:def _autopilot_read(home: Path) -> tuple[dict | None, str | None]:
    scripts/board.py:453:def autopilot_band(home: Path, now: float) -> dict | None:
    scripts/board.py:468:            return _autopilot_running(home, state, now)
    scripts/board.py:481:def _autopilot_running(home: Path, state: dict, now: float) -> dict:
    1562:def work_rel(root: Path) -> str:
    1563-    """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
    1564-    kept here because this script never imports that one."""
    1565-    return ".sdlc/work"
    1566-
    1567-
    1568-def max_runs(cfg: dict) -> int:
    1569-    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    1570-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An

### Call 18

Command:
    grep -n "BOARD\|board" tests/test_modules.py | head -20; sed -n 5364,5400p tests/test_board.py
Exit: 0
Output:
                         [("/autopilot?file=summary", ".sdlc/reports/autopilot/summary.md")],
                         [], []], links  # fmt: skip
        said = [_text(t) for t in got[1:]]
        assert said[0].startswith(f"autopilot running unattendedrun {RUN_ID}2.5h used, 3.5h left")
        assert "opened 4 · built 2 · landed 1 · parked 1" in said[0], said[0]
        assert said[1].startswith("autopilot endedt: budget spent"), said[1]
        assert said[2] == "autopilot stoppedits loop ended with no summary: interrupted"
        assert (got[4]["attrs"]["class"], said[3]) == (
            "autopilot-band quiet", "autopilot: its state won't read"
        )  # fmt: skip


    @needs_node
    def test_the_border_shows_only_while_autopilot_runs() -> None:
        """245 R17: the red border and the band come from `st.autopilot` alone: no run, neither; a
        run under way, both; an ended one, its band without the border; and none again."""
        running = {"running": True, "id": RUN_ID, "hours": {"used": 2.5, "limit": 6.0, "left": 3.5},
                   "usd": {"spent": 1.5, "limit": 50.0}, "debt": {"spent": 3, "limit": 40},
                   "risk": {"spent": 0, "limit": 30}, "wave": 2, "calls": 0,
                   "counts": {"opened": 4, "built": 2, "landed": 1, "parked": 1}}  # fmt: skip

### Call 19

Command:
    grep -n '"proposed"' plugins/factory/scripts/train.py | head -20; grep -n "def _run_loop" -A60 plugins/factory/scripts/train.py | grep -n "cancel\|proposed\|emit" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1280:    for name in [n for n in state["order"] if member_state(state, n) == "proposed"]:
    1283:            return done("wait", name, pr=mine["proposed"])
    2729:    if name is not None and factory.run_records.member_state(state, name) == "proposed":
    2731:        num, pr = name.split("-")[0], state["changes"][name]["proposed"]
    2868:        {"change": n, "number": state["changes"][n]["proposed"].get("number"),
    2870:        for n in state["order"] if factory.run_records.member_state(state, n) == "proposed"
    4067:            "proposed": [
    4068:                {"change": n, **{k: v for k, v in state["changes"][n]["proposed"].items()
    4070:                for n in state["order"] if member_state(state, n) == "proposed"
    4080:        summary = {k: reading.get(k) for k in keys} | {"proposed": []}
    3:4131-    (R4), a cancel between steps (R7), or the same step named twice with nothing changed. With
    11:4139-    cancel = where / TRAIN_CANCEL if where else None
    12:4140-    if cancel is not None:
    13:4141-        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    28:4156-        if cancel is not None and cancel.is_file():
    29:4157-            cancel.unlink(missing_ok=True)
    31:4159-                "next": "cancel", "change": None, "cause": None,
    32:4160-                "reason": "cancelled by train --cancel, after the step in flight",

### Call 20

Command:
    sed -n 4050,4090p plugins/factory/scripts/train.py; sed -n 4150,4170p plugins/factory/scripts/train.py
Exit: 0
Output:
        def end(stopped: dict | None = None) -> int:
            return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates, ruled)  # fmt: skip

        while True:
            if cancel is not None and cancel.is_file():
                cancel.unlink(missing_ok=True)
                return end({
                    "next": "cancel", "change": None, "cause": None,
                    "reason": "cancelled by train --cancel, after the step in flight",
                    "way_on": f"{RERUN} to go on, or {PUT_BACK}",
                })  # fmt: skip
            code, found, said = _run_one(main, ["train"], main)
            if found is None or code or found.get("refusals"):
                why = "; ".join((found or {}).get("refusals") or []) or said.strip()[-300:]
                return end({
                    "next": "train", "change": None, "cause": None,
                    "reason": why or f"train exited {code}", "way_on": f"run train, then {RERUN}",
                })  # fmt: skip
            reading = found

### Call 21

Command:
    sed -n 714,760p tests/test_autopilot.py; sed -n 954,1002p tests/test_autopilot.py; sed -n 2700,2725p tests/test_modules.py; grep -n "^sdlc = \|^from\|^import\|^def _load" tests/test_modules.py | head; grep -n "def write_train" -A12 plugins/factory/scripts/train.py
Exit: 0
Output:
    12:import importlib.util
    13:import json
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:from pathlib import Path
    243:def write_train(root: Path, state: dict | None) -> None:
    244-    """Write the train's state, or remove it (None): the train is over, and its end is logged
    245-    (`_log_train()`) with the `began` of the state it removes."""
    246-    path = train_path(root)
    247-    if path is None:
    248-        return
    249-    if state is None:
    250-        try:
    251-            began = json.loads(path.read_text(encoding="utf-8")).get("began")
    252-        except (OSError, ValueError, AttributeError):
    253-            began = None
    254-        path.unlink(missing_ok=True)
    255-        if began:

### Call 22

Command:
    tail -40 tests/test_autopilot.py; grep -n "^import threading\|^from datetime\|timedelta" tests/test_autopilot.py | head -3; grep -n "def _run\b\|def _run(" -A12 tests/factory_helpers.py
Exit: 0
Output:
        assert not got["held"], (got["held"], ran)
        assert ["train", "--begin", "001", "--by", "autopilot"] in ran, ran
        assert lp._git(root, "rev-parse", "main") == theirs
        assert fac.read_train(root)["base_tip"] == theirs
    1422:import threading  # noqa: E402
    2007:        since = ap._stamp(ap._now() - __import__("datetime").timedelta(seconds=near_for))
    2932:        from datetime import timedelta
    151:def _run(capsys, fn, *args) -> tuple[int, dict]:
    152-    code = fn(*args)
    153-    return code, json.loads(capsys.readouterr().out)
    154-
    155-
    156-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    157-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    158-    folder.mkdir(parents=True, exist_ok=True)
    159-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    160-    tail = EVIDENCE if role == "behaviour" else ""
    161-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    162-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    163-    if role == "behaviour":

### Call 23

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 729: budgets around a landing


    def _costs(folder: Path, usd: float) -> None:
        (folder / "runs").mkdir(parents=True, exist_ok=True)
        row = json.dumps({"session": f"s-{folder.name}", "cost_usd": usd})
        (folder / "runs" / "costs.jsonl").write_text(row + "\n", encoding="utf-8", newline="\n")


    def _landed_on_main(root: Path, name: str, usd: float) -> None:
        """Change `name`'s own commit on main holding its `runs/costs.jsonl`, then its `Close`, which
        removes the folder, as a landing leaves them."""
        folder = root / ".sdlc" / "work" / name
        _costs(folder, usd)
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", f"{name}: built")
        _git(root, "rm", "-rq", f".sdlc/work/{name}")
        _git(root, "commit", "-qm", f"Close {name}")


    def test_two_landed_changes_reach_the_cap(tmp_path, monkeypatch) -> None:
        """729 (2026-12-30-51): each change's cost is kept in the state as last read, and once it
        lands is read again from its own commit's `runs/costs.jsonl`, the higher figure kept; with
        both folders gone, two $15 changes reach a $20 cap, and the summary counts them."""
        root = _repo(tmp_path)
        gone = tmp_path / "gone"
        a, b = "001-aa", "002-bb"
        trees = {n: gone / n for n in (a, b)}
        for name, tree in trees.items():
            _costs(tree / ".sdlc" / "work" / name, 12.0)
        state = {"id": "20261230T010000Z", "started": ap._stamp(),
                 "bounds": {"usd": 20.0, "hours": 4.0},
                 "changes": {n: {"name": n, "worktree": str(t), "place": "ready"}
                             for n, t in trees.items()}}  # fmt: skip
        ap.keep_costs(state)
        assert [m["usd"] for m in state["changes"].values()] == [12.0, 12.0]
        for name in (a, b):
            _landed_on_main(root, name, 15.0)
        monkeypatch.setattr(ap, "pushed", lambda main, name: False)
        ap.apply_landing(root, state, {"held": {}, "landed": [a, b], "kinds": {}})
        shutil.rmtree(gone)
        assert [m["usd"] for m in state["changes"].values()] == [15.0, 15.0]
        assert ap.run_usd(root, state) == 30.0
        assert any("its cap $20.0" in w for w in ap.hard_stops(root, state))
        assert ap.summary(root, state)["usd"] == 30.0
        # A run whose state was written before 729 keeps no figure: a folder gone counts nothing.
        old = {**state, "changes": {n: {k: v for k, v in m.items() if k != "usd"}
                                    for n, m in state["changes"].items()}}  # fmt: skip
        assert ap.run_usd(root, old) == 0.0


    def test_a_landed_change_keeps_its_higher_figure(tmp_path, monkeypatch) -> None:
        """729: a commit's figure lower than the one last read never lowers it."""
        root = _repo(tmp_path)
        name = "001-aa"
        _landed_on_main(root, name, 3.0)
        state = {"changes": {name: {"name": name, "worktree": str(tmp_path / "gone"), "usd": 9.0,
                                    "place": "ready"}}}  # fmt: skip
        monkeypatch.setattr(ap, "pushed", lambda main, n: False)
        ap.apply_landing(root, state, {"held": {}, "landed": [name], "kinds": {}})
        assert state["changes"][name]["usd"] == 9.0


    def _stalled_train(steps: Steps, told: threading.Event, trigger) -> None:
        """`train --run` stands still until the loop sends `train --cancel`, after `trigger` runs;
        then it reports the cancel's stop."""

        def train(argv, cwd):
            if argv[1] == "--run":
                trigger(cwd)
                assert told.wait(10), "the loop never cancelled the train"
            if argv[1] == "--cancel":
                told.set()

        steps.hooks["train"] = train
        real_reply = steps.reply

        def reply(argv, cwd):
            if argv[:2] == ["train", "--run"]:
                stopped = {"next": "cancel", "reason": "cancelled by train --cancel"}
                return {"landed": [], "ejected": [], "stopped": stopped}
            return real_reply(argv, cwd)

        steps.reply = reply


    @pytest.mark.parametrize("cause", ["usd", "hours", "cancel"])
    def test_a_budget_or_cancel_reached_mid_train_stops_it_once(
        tmp_path, capsys, monkeypatch, cause
    ) -> None:
        """729 (2026-12-30-52): while only the train runs, the loop wakes every `PARK_SLICE` and
        reads the cancel file and the budgets: the dollar cap, the hours or a cancel reached mid-train
        sends one `train --cancel`; the run's reason is the real one, and a budget's stop is no
        cancel: each unlanded change names the budget."""
        monkeypatch.setattr(ap, "PARK_SLICE", 0.05)
        root = _repo(tmp_path)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        told = threading.Event()
        later = {"s": 0.0}
        real_now = ap._now
        monkeypatch.setattr(ap, "_now", lambda: real_now() + timedelta(seconds=later["s"]))

        def trigger(cwd):
            if cause == "usd":
                name = steps.batch[0]
                tree = root / ".claude" / "worktrees" / name
                _costs(tree / ".sdlc" / "work" / name, 80.0)
            elif cause == "hours":
                later["s"] = 5 * 3600
            else:
                (_common(root) / ap.AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8")

        _stalled_train(steps, told, trigger)
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        assert code == 0, out
        assert len(steps.ran("train", "--cancel")) == 1, steps.log
        want = {"usd": "the run cost $80", "hours": "hours are spent", "cancel": "cancelled"}[cause]
        assert want in out["reason"], out
        name, mine, _ = _only(root)
        assert mine["place"] == "held" and not out["landed"], mine
        state = ap.read_state(root)
        if cause != "cancel":
            assert state["cancel"] is False
            assert want in mine["why"], mine


    def test_a_cancelled_train_with_a_proposal_is_left_under_way(tmp_path, monkeypatch) -> None:
        """729: where a change is already proposed, a train the loop cancelled is left under way, its
        changes `proposed`, never stopped with `train --stop`."""
        a, b = "001-aa", "002-bb"
        pr = {"change": a, "number": 7, "url": "https://github.com/o/r/pull/7"}
        out = {"landed": [], "proposed": [pr],
               "stopped": {"next": "cancel", "reason": "cancelled by train --cancel"}}  # fmt: skip
        ran: list[list[str]] = []

        def step(main, argv, cwd):
            ran.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": out, "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.train_ran(tmp_path, [a, b])
        assert ["train", "--stop"] not in ran and not got["held"], (ran, got)
        assert got["proposed"] == {a: {"number": 7, "url": pr["url"]}, b: {}}, got
        assert not got["cancelled"], got


    def test_a_spent_budget_never_reads_the_proposed_train_again(tmp_path, monkeypatch) -> None:
        """729: once a budget is spent, the loop doesn't run the train left waiting again."""
        a = "001-aa"
        state = {"id": "r1", "started": ap._stamp(), "planned_out": "spent",
                 "changes": {a: {"place": "proposed", "worktree": str(tmp_path)}},
                 "config": {**ap.CONFIG, "land_batch": 1}}  # fmt: skip
        monkeypatch.setattr(ap, "spent", lambda main, state: ["the run cost $30, its cap $20"])
        monkeypatch.setattr(ap, "hard_stops", lambda main, state: ["the run cost $30, its cap $20"])
        assert "train" not in dict(ap.starts(tmp_path, state, {}, []))


    def _a_train(root: Path, by: str, order: list[str]) -> None:
        factory.train.write_train(root, {"base": "main", "by": by, "order": order,
                                         "changes": {n: {} for n in order}})  # fmt: skip


    def _ready_state(tmp_path: Path, names: list[str]) -> dict:
        return {"id": "r1", "started": ap._stamp(), "planned_out": "the plan is spent",
                "bounds": {"usd": 50.0, "hours": 4.0}, "calls": [], "waves": [],
                "changes": {n: {"name": n, "place": "ready", "worktree": str(tmp_path / n)}
                            for n in names},
                "config": {**ap.CONFIG, "land_batch": 3, "debt_weights": dict(ap.DEBT_WEIGHTS),
                           "risk_weights": dict(ap.RISK_WEIGHTS)}}  # fmt: skip


    def test_the_runs_own_train_still_there_is_run_again(tmp_path, monkeypatch) -> None:
        """729 (2026-12-30-53): a train begun by autopilot of this run's own changes, with no loop
        running, is run again: the checks still due first, then `train --run`, never `--begin`."""
        root = _repo(tmp_path)
        a, b = "001-aa", "002-bb"
        _a_train(root, "autopilot", [a, b])
        state = _ready_state(tmp_path, [a, b])
        monkeypatch.setattr(factory.landing, "accept_due", lambda tree, folder, checks: True)
        monkeypatch.setattr(factory.train, "train_live", lambda train: [b])
        ran: list[list[str]] = []

        def step(main, argv, cwd):
            ran.append(list(argv))
            out = {"landed": [a, b]} if argv[:2] == ["train", "--run"] else {"verdict": "PASS"}
            return {"argv": list(argv), "code": 0, "out": out, "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        found = dict(ap.starts(root, state, {}, []))
        got = found["train"]()
        assert ran == [["accept", "002"], ["train", "--run"]], ran
        assert got["landed"] == [a, b] and not got["held"], got


    @pytest.mark.parametrize("by", ["autopilot", "person"])
    def test_a_train_moving_holds_nothing_and_begins_nothing(tmp_path, monkeypatch, by) -> None:
        """729: a train under way with a loop running, the run's own or another's: nothing begins,
        the changes stay `ready`, and the run looks again later."""
        root = _repo(tmp_path)
        a = "001-aa"
        _a_train(root, by, [a] if by == "autopilot" else ["009-theirs"])
        monkeypatch.setattr(factory.train, "train_running", lambda main: True)
        state = _ready_state(tmp_path, [a])
        assert "train" not in dict(ap.starts(root, state, {}, []))
        assert state["changes"][a]["place"] == "ready"
        assert state["train_there"]["moving"] is True


    def test_a_train_standing_still_ends_the_run_naming_it(tmp_path, capsys, monkeypatch) -> None:
        """729: another's train moving is waited out as a park is; once it stands still, with nothing
        else to do, the run ends naming it and `/sdlc-factory:land`, its changes left `ready`."""
        root = _repo(tmp_path)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        _a_train(root, "person", ["009-theirs"])
        probes = iter([True, True])
        monkeypatch.setattr(factory.train, "train_running", lambda main: next(probes, False))
        paused: list[float] = []
        monkeypatch.setattr(ap, "_pause", lambda s: paused.append(s))
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        assert code == 0, out
        assert "009-theirs" in out["reason"] and "/sdlc-factory:land" in out["reason"], out
        assert paused and not steps.ran("train") and not steps.ran("land-check"), steps.log
        name, mine, _ = _only(root)
        assert mine["place"] == "ready", mine


    def test_a_change_landed_during_a_crash_counts_as_landed(tmp_path, monkeypatch) -> None:
        """729: a `ready` change whose `Close` commit is on the base branch is placed `landed` before
        any landing, and no train begins for it."""
        root = _repo(tmp_path)
        a = "001-aa"
        _landed_on_main(root, a, 4.0)
        monkeypatch.setattr(ap, "pushed", lambda main, name: False)
        state = _ready_state(tmp_path, [a])
        assert "train" not in dict(ap.starts(root, state, {}, []))
        assert state["changes"][a]["place"] == "landed" and state["changes"][a]["usd"] == 4.0


    def test_cancel_ends_a_crashed_run_and_begin_then_works(tmp_path, capsys, monkeypatch) -> None:
        """729 (2026-12-30-54): with no loop holding the lock and a run with no end, `--cancel` ends
        it as cancelled, with its summary, naming the train it left and the two ways on; `--begin`
        then works. With no unfinished run it refuses as before."""
        root = _repo(tmp_path)
        Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        _begin(root, capsys)
        _a_train(root, "autopilot", ["001-aa"])
        code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
        assert code == 0 and out["state"] == "ended", out
        assert out["reason"].startswith("cancelled"), out
        assert (root / out["summary"]).is_file()
        said = json.dumps(out["train"])
        assert "001-aa" in said and "/sdlc-factory:land" in said and "train --stop" in said, out
        assert factory.read_train(root) is not None, "the train is left as it was"
        assert ap.read_state(root)["ended"]["reason"].startswith("cancelled")
        _begin(root, capsys)
        ap.end_run(root, ap.read_state(root))
        capsys.readouterr()
        code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
        assert code == 1 and "no autopilot --run" in out["refusals"][0], out


    def test_the_preview_warns_of_a_train_under_way(tmp_path, capsys, fake_sdlc, no_env) -> None:
        """729: `--preview` warns while a train is under way, for the person to finish first."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        _a_train(root, "person", ["009-theirs"])
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
        assert code == 0, out
        assert any("009-theirs" in w and "/sdlc-factory:land" in w for w in out["warnings"]), out
    EOF
    grep -n "^import shutil\|^from datetime" tests/test_autopilot.py
Exit: 1
Output:

### Call 24

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    s=s.replace("import shlex\nimport subprocess\nfrom pathlib import Path\n","import shlex\nimport shutil\nimport subprocess\nfrom datetime import timedelta\nfrom pathlib import Path\n",1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "landed_changes_reach or higher_figure or mid_train or proposal_is_left or never_reads_the_proposed or own_train_still or moving_holds or standing_still or during_a_crash or crashed_run or warns_of_a_train" -p no:randomly 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'goal': {'source': 'register', 'arg': 'theme:drafts', 'title': 'the drafts theme', 'serves': [], ...}, 'alternatives'...rafts'], 'usd': 20.0, 'hours': 6.0, ...}, 'config': {'enabled': True, 'parallel': 3, 'wait': 30
    E       assert False
    E        +  where False = any(<generator object test_the_preview_warns_of_a_train_under_way.<locals>.<genexpr> at 0x10aa23510>)

    tests/test_autopilot.py:4898: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_two_landed_changes_reach_the_cap - Attri...
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[usd]
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[hours]
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[cancel]
    FAILED tests/test_autopilot.py::test_a_cancelled_train_with_a_proposal_is_left_under_way
    FAILED tests/test_autopilot.py::test_a_spent_budget_never_reads_the_proposed_train_again
    FAILED tests/test_autopilot.py::test_the_runs_own_train_still_there_is_run_again
    FAILED tests/test_autopilot.py::test_a_train_moving_holds_nothing_and_begins_nothing[autopilot]
    FAILED tests/test_autopilot.py::test_a_train_moving_holds_nothing_and_begins_nothing[person]
    FAILED tests/test_autopilot.py::test_a_train_standing_still_ends_the_run_naming_it
    FAILED tests/test_autopilot.py::test_a_change_landed_during_a_crash_counts_as_landed
    FAILED tests/test_autopilot.py::test_cancel_ends_a_crashed_run_and_begin_then_works
    FAILED tests/test_autopilot.py::test_the_preview_warns_of_a_train_under_way
    13 failed, 1 passed, 196 deselected in 34.00s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "landed_changes_reach or mid_train or proposal_is_left or never_reads_the_proposed or own_train_still or moving_holds or standing_still or during_a_crash or crashed_run" -p no:randomly 2>&1 | grep -E "^E  |^FAILED" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       assert [['land-check', '001', '002']] == [['accept', '...in', '--run']]
    E
    E         At index 0 diff: ['land-check', '001', '002'] != ['accept', '002']
    E         Right contains one more item: ['train', '--run']
    E         Use -v to get more diff
    E       AssertionError: assert 'train' not in {'train': <function starts.<locals>.<lambda> at 0x108181940>}
    E        +  where {'train': <function starts.<locals>.<lambda> at 0x108181940>} = dict([('train', <function starts.<locals>.<lambda> at 0x108181940>)])
    E        +    where [('train', <function starts.<locals>.<lambda> at 0x108181940>)] = <function starts at 0x107d242c0>(PosixPath('<tmp>/pytest-of-<user>/pytest-5839/test_a_train_moving_h
    E        +      where <function starts at 0x107d242c0> = ap.starts
    E       AssertionError: assert 'train' not in {'train': <function starts.<locals>.<lambda> at 0x1078b6160>}
    E        +  where {'train': <function starts.<locals>.<lambda> at 0x1078b6160>} = dict([('train', <function starts.<locals>.<lambda> at 0x1078b6160>)])
    E        +    where [('train', <function starts.<locals>.<lambda> at 0x1078b6160>)] = <function starts at 0x107d242c0>(PosixPath('<tmp>/pytest-of-<user>/pytest-5839/test_a_train_moving_h
    E        +      where <function starts at 0x107d242c0> = ap.starts
    E       AssertionError: {'refusals': ['a train --run is under way: wait for it to end, or train --cancel'], 'warnings': []}
    E       assert 1 == 0
    E       AssertionError: assert 'train' not in {'train': <function starts.<locals>.<lambda> at 0x1078b65c0>}
    E        +  where {'train': <function starts.<locals>.<lambda> at 0x1078b65c0>} = dict([('train', <function starts.<locals>.<lambda> at 0x1078b65c0>)])
    E        +    where [('train', <function starts.<locals>.<lambda> at 0x1078b65c0>)] = <function starts at 0x107d242c0>(PosixPath('<tmp>/pytest-of-<user>/pytest-5839/test_a_change_landed_
    E        +      where <function starts at 0x107d242c0> = ap.starts
    E       AssertionError: {'refusals': ['no autopilot --run is under way']}

### Call 26

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old='''    _a_train(root, "person", ["009-theirs"])
        probes = iter([True, True])
        monkeypatch.setattr(factory.train, "train_running", lambda main: next(probes, False))
        paused: list[float] = []
        monkeypatch.setattr(ap, "_pause", lambda s: paused.append(s))
        _begin(root, capsys)
    '''
    new='''    _a_train(root, "person", ["009-theirs"])
        _begin(root, capsys)
        probes = iter([True, True])
        monkeypatch.setattr(factory.train, "train_running", lambda main: next(probes, False))
        paused: list[float] = []
        monkeypatch.setattr(ap, "_pause", lambda s: paused.append(s))
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    grep -rn "run_cost" tests/*.py | grep -v "run_cost(" | head; grep -n "def _git\b\|^def _git(" -A15 plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_board.py:7507:def test_a_cards_foot_says_opened_run_cost_and_quiet() -> None:
    849:def _git(root: Path, *args: str) -> str | None:
    850-    """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    851-    code, out = _git_call(root, args, "text")
    852-    return out.strip() if code == 0 else None
    853-
    854-
    855-def _git_z(root: Path, *args: str) -> list[str] | None:
    856-    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    857-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    858-    is absent or the command fails."""
    859-    code, out = _git_call(root, args, "z")
    860-    return [f for f in out.split("\0") if f] if code == 0 else None
    861-
    862-
    863-def _utf8_streams() -> None:
    864-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no

### Call 28

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    bytes, so a line holding a byte that won't decode is one that doesn't parse (401)."""
        path = folder / run_records.COSTS
        last: dict[str, dict] = {}
        tokens = dict.fromkeys(USAGE_FIELDS, 0)
        runs = unknown = 0
        for line in path.read_bytes().splitlines() if path.is_file() else []:
    '''
    new='''    bytes, so a line holding a byte that won't decode is one that doesn't parse (401)."""
        path = folder / run_records.COSTS
        return costs_of(path.read_bytes() if path.is_file() else b"")


    def costs_of(data: bytes) -> dict:
        """`run_cost()` of a `runs/costs.jsonl` held as `data`, wherever it was read from: a folder,
        or a commit's copy of one (729)."""
        last: dict[str, dict] = {}
        tokens = dict.fromkeys(USAGE_FIELDS, 0)
        runs = unknown = 0
        for line in data.splitlines():
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''def run_usd(main: Path, state: dict) -> float:
        """What the run cost: each change it opened's `runs/costs.jsonl`, and its own sessions'."""
        total = factory.run_cost(run_path(main, state))["usd"]
        for mine in (state.get("changes") or {}).values():
            tree = Path(mine["worktree"])
            folder = tree / factory.work_rel(tree) / mine["name"]
            if folder.is_dir():
                total += factory.run_cost(folder)["usd"]
        return round(total, 4)
    '''
    new='''def run_usd(main: Path, state: dict) -> float:
        """What the run cost: its own sessions', and each change it opened's (`change_usd()`)."""
        total = factory.run_cost(run_path(main, state))["usd"]
        for mine in (state.get("changes") or {}).values():
            total += change_usd(mine)
        return round(total, 4)


    def change_usd(mine: dict) -> float:
        """A change's cost: its `runs/costs.jsonl` while its folder stands, never below the figure
        kept in its entry (`usd`, 729), which is all a landed change's removed folder leaves. A
        state written before 729 keeps none: a folder gone counts nothing."""
        tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / mine["name"]
        read = factory.run_cost(folder)["usd"] if folder.is_dir() else 0.0
        return max(read, mine.get("usd") or 0.0)


    def keep_costs(state: dict) -> None:
        """Each change's cost as last read, kept in its entry, each pass of the loop (729)."""
        for mine in (state.get("changes") or {}).values():
            mine["usd"] = round(change_usd(mine), 4)


    def landed_usd(main: Path, name: str) -> float:
        """What landed change `name` cost, read from `runs/costs.jsonl` at its own commit, the
        `Close` commit's parent, which holds its landing agents' runs too (729); 0 when none."""
        base = factory._base(main)
        rec = factory.closes(main, base)[0].get(name) if base else None
        if not rec:
            return 0.0
        rel = f"{factory.work_rel(main)}/{name}/{factory.run_records.COSTS.as_posix()}"
        text = factory._git(main, "show", f"{rec['commit']}:{rel}")
        return factory.costs_of(text.encode("utf-8"))["usd"] if text else 0.0
    '''
    assert old in s
    s=s.replace(old,new)
    old='''        stacked = mine.get("stacked") if mine.get("place") == "proposed" else got.get("stacked")
            mine.update(place="landed", signals=got["kinds"].get(name) or [], pr=None,
                        stacked=bool(stacked), pushed=pushed(main, name))  # fmt: skip
    '''
    new='''        stacked = mine.get("stacked") if mine.get("place") == "proposed" else got.get("stacked")
            mine.update(place="landed", signals=got["kinds"].get(name) or [], pr=None,
                        stacked=bool(stacked), pushed=pushed(main, name),
                        usd=round(max(change_usd(mine), landed_usd(main, name)), 4))  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "landed_changes_reach or higher_figure" -p no:randomly 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_two_landed_changes_reach_the_cap - KeyEr...
    1 failed, 1 passed, 208 deselected in 0.82s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "landed_changes_reach" -p no:randomly 2>&1 | grep -B5 KeyError | head -30
Exit: 0
Stages: 1 0 0
Output:
        def review_debt(state: dict) -> dict:
            """The run's review debt (245), the sum over its calls of each kind's weight, every call
            counted once by its kind, change and id."""
    >       weights = state["config"]["debt_weights"]
                      ^^^^^^^^^^^^^^^
    E       KeyError: 'config'

    scripts/run_records.py:4558: KeyError

### Call 31

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old='''    state = {"id": "20261230T010000Z", "started": ap._stamp(),
                 "bounds": {"usd": 20.0, "hours": 4.0},
    '''
    new='''    state = {"id": "20261230T010000Z", "started": ap._stamp(),
                 "bounds": {"usd": 20.0, "hours": 4.0}, "calls": [],
                 "config": {**ap.CONFIG, "debt_weights": dict(ap.DEBT_WEIGHTS),
                            "risk_weights": dict(ap.RISK_WEIGHTS)},
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "landed_changes_reach" -p no:randomly 2>&1 | grep -E "^E  " | head
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''def test_the_bands_figures_are_autopilots(tmp_path) -> None:
        """245 R13: the board's dollars are autopilot's own: `cost()` summed over the run's folder
        and its changes' is `run_usd()`."""
        records = _load("run_records_band", RECORDS_PY)
        factory = _load("factory_band_theirs", FACTORY_PY)
        main = tmp_path / "main"
        run = {"id": "20261204T010000Z", "changes": {
            "040-a": {"name": "040-a", "worktree": str(tmp_path / "t" / "040-a")},
            "041-b": {"name": "041-b", "worktree": str(tmp_path / "t" / "041-b")},
        }}  # fmt: skip
    '''
    new='''def test_the_bands_figures_are_autopilots(tmp_path) -> None:
        """245 R13: the board's dollars are autopilot's own: `cost()` summed over the run's folder
        and its changes' is `run_usd()`, and the board's band gives the same; a landed change whose
        folder is gone counts the figure its entry kept (729)."""
        records = _load("run_records_band", RECORDS_PY)
        factory = _load("factory_band_theirs", FACTORY_PY)
        sdlc = _load("sdlc_band_theirs", SDLC_PY)
        main = tmp_path / "main"
        run = {"id": "20261204T010000Z", "started": "2026-12-04T01:00:00Z", "bounds": {"usd": 9},
               "waves": [], "calls": [],
               "config": {"debt": 40, "risk": 30, "debt_weights": {}, "risk_weights": {}},
               "changes": {
            "040-a": {"name": "040-a", "worktree": str(tmp_path / "t" / "040-a"), "place": "ready"},
            "041-b": {"name": "041-b", "worktree": str(tmp_path / "t" / "041-b"), "place": "ready"},
            "042-c": {"name": "042-c", "worktree": str(tmp_path / "t" / "042-c"), "usd": 4.0,
                      "place": "landed"},
        }}  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,new)
    old='''    ours = round(sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders), 4)
        assert ours == factory.autopilot.run_usd(main, run) == 3.75
    '''
    new='''    ours = round(sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders), 4) + 4.0
        assert ours == factory.autopilot.run_usd(main, run) == 7.75
        band = sdlc._load_board()._autopilot_running(main, run, 0.0)
        assert band["usd"]["spent"] == ours, band
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k bands_figures 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'running': True, 'id': '20261204T010000Z', 'started': '2026-12-04T01:00:00Z', 'hours': {'used': 0.0, 'limit': None, 'left': None}, ...}
    E       assert 3.75 == 7.75
    1 failed, 228 deselected in 15.91s

### Call 33

Command:
    python3 - <<'EOF'
    p='scripts/board.py'
    s=open(p).read()
    old='''    """A live run's figures: its time against `bounds.hours`, its cost against `bounds.usd` (the
        run's own sessions and each change it opened, as `run_usd()` sums them), its two budgets,
        the wave under way, what it opened, built, landed and parked, and the calls it made."""
        records = sdlc.run_records
        bounds, changes = state["bounds"], state["changes"]
        used = max(0.0, (now - _since(state["started"])) / 3600)
        limit = bounds.get("hours") if isinstance(bounds.get("hours"), int | float) else None
        folders = [home / records.REPORTS / "autopilot" / state["id"]]
        for mine in changes.values():
            tree = Path(mine["worktree"])
            folders.append(tree / sdlc.work_rel(tree) / mine["name"])
        usd = sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders if f.is_dir())
    '''
    new='''    """A live run's figures: its time against `bounds.hours`, its cost against `bounds.usd` (the
        run's own sessions and each change it opened, as `run_usd()` sums them: a change's folder,
        never below the figure its entry kept, 729), its two budgets, the wave under way, what it
        opened, built, landed and parked, and the calls it made."""
        records = sdlc.run_records

        def usd_of(folder: Path) -> float:
            return (records.cost(folder) or {"usd": 0.0})["usd"] if folder.is_dir() else 0.0

        bounds, changes = state["bounds"], state["changes"]
        used = max(0.0, (now - _since(state["started"])) / 3600)
        limit = bounds.get("hours") if isinstance(bounds.get("hours"), int | float) else None
        usd = usd_of(home / records.REPORTS / "autopilot" / state["id"])
        for mine in changes.values():
            tree = Path(mine["worktree"])
            kept = mine.get("usd") if isinstance(mine.get("usd"), int | float) else 0.0
            usd += max(usd_of(tree / sdlc.work_rel(tree) / mine["name"]), kept)
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k bands_figures 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 228 deselected in 1.99s

### Call 34

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)

    # land_batch tail -> _land_train
    rep('''    if why := _failed(begin):
            return {"held": {**held, **dict.fromkeys(batch, f"train --begin: {why}")},
                    "landed": [], "results": results, "kinds": kinds}  # fmt: skip
        if stopped := accept_checks(main, state, batch, (begin["out"] or {}).get("accept") or [],
                                    held, results):  # fmt: skip
            results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
            for name in batch:
                held.setdefault(name, f"the train stopped at {stopped}")
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        return train_ran(main, batch, held, results, kinds)
    ''','''    if why := _failed(begin):
            return {"held": {**held, **dict.fromkeys(batch, f"train --begin: {why}")},
                    "landed": [], "results": results, "kinds": kinds}  # fmt: skip
        due = (begin["out"] or {}).get("accept") or []
        return _land_train(main, state, batch, due, held, results, kinds)


    def _land_train(
        main: Path, state: dict, batch: list[str], due: list[str], held: dict, results: list,
        kinds: dict,
    ) -> dict:  # fmt: skip
        """The train under way over `batch`, from its acceptance checks still `due` on: those run
        (`accept_checks()`), then `train --run` (`train_ran()`); an eject refused stops the train."""
        if stopped := accept_checks(main, state, batch, due, held, results):
            results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
            for name in batch:
                held.setdefault(name, f"the train stopped at {stopped}")
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        return train_ran(main, batch, held, results, kinds)


    def train_there(main: Path, state: dict) -> dict | None:
        """The train under way before the loop lands a batch (729), or None: its `order`, who began
        it, whether it is the run's `own` (begun by autopilot, every change in it one this run
        opened) and whether a `train --run` is `moving` it now."""
        train = factory.read_train(main)
        if train is None:
            return None
        order = [str(n) for n in train["order"]]
        own = train.get("by") == "autopilot" and all(n in state["changes"] for n in order)
        return {"order": order, "by": train.get("by"), "own": own,
                "moving": factory.train.train_running(main)}  # fmt: skip


    def train_there_said(there: dict) -> str:
        """The run's end on a train under way that isn't its own and stands still (729)."""
        return (f"a train of {', '.join(there['order'])}, begun by {there['by']}, is under way and "
                "standing still: autopilot begins no train past it; /sdlc-factory:land finishes it, "
                "or train --stop puts it back")  # fmt: skip


    def resume_train(main: Path, state: dict) -> dict:
        """The run's own train, still there with no loop running, as a run that stopped mid-landing
        leaves it (729): the acceptance checks still due on it run first, as after `--begin`, then
        `train --run` over it. A train gone meanwhile lands nothing here: the next pass reads what
        its closes left."""
        held, results = {}, []
        train = factory.read_train(main)
        if train is None:
            return {"held": held, "landed": [], "results": results, "kinds": {}}
        batch = [n for n in train["order"] if n in state["changes"]]
        kinds = {n: state["changes"][n].get("signals") or [] for n in batch}
        due = []
        for name in factory.train.train_live(train):
            if name not in batch:
                continue
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            checks = (train["changes"].get(name) or {}).get("checks") or []
            if factory.landing.accept_due(tree, folder, checks):
                due.append(name)
        return _land_train(main, state, batch, due, held, results, kinds)
    ''')

    # train_ran: a cancelled train with a proposal is left under way; put_back recorded
    rep('''    proposed: dict[str, dict] = {}
        if stopped and not ran["code"] and stopped.get("waiting"):
    ''','''    proposed: dict[str, dict] = {}
        put_back: list[str] = []
        # A cancel the loop sent, with a change already proposed, leaves the train under way, as at
        # a run's end (729): never `train --stop`, which would withdraw what GitHub holds.
        waits = stopped and not ran["code"] and stopped.get("waiting")
        if waits or stopped and stopped.get("next") == "cancel" and prs:
    ''')
    rep('''        for name in batch:
                if name not in landed and name not in held:
                    held[name] = f"the train stopped at {stopped.get('next')}: {stopped.get('reason')}"
        got = {"held": held, "landed": landed, "results": results, "kinds": kinds,
               "stacked": len(batch) > 1, "proposed": proposed,
    ''','''        for name in batch:
                if name not in landed and name not in held:
                    held[name] = f"the train stopped at {stopped.get('next')}: {stopped.get('reason')}"
                    put_back.append(name)
        got = {"held": held, "landed": landed, "results": results, "kinds": kinds,
               "stacked": len(batch) > 1, "proposed": proposed, "put_back": put_back,
    ''')

    # apply_landing
    rep('''def apply_landing(main: Path, state: dict, got: dict) -> None:
        for name, why in got["held"].items():
            if name in state["changes"]:
                hold(main, state, name, why)
        for name in got["landed"]:
            mine = state["changes"].get(name)
            if mine is None:
                continue
            stacked = mine.get("stacked") if mine.get("place") == "proposed" else got.get("stacked")
            mine.update(place="landed", signals=got["kinds"].get(name) or [], pr=None,
                        stacked=bool(stacked), pushed=pushed(main, name),
                        usd=round(max(change_usd(mine), landed_usd(main, name)), 4))  # fmt: skip
    ''','''def apply_landing(main: Path, state: dict, got: dict) -> None:
        """A landing onto the state. A train the loop stopped on a spent budget (`train_stopped`,
        729) is no cancel: each change it put back is held naming the budget."""
        held = dict(got["held"])
        budget = state.pop("train_stopped", None)
        if got.get("cancelled") and budget:
            held.update(dict.fromkeys(got.get("put_back") or [], f"the train was stopped: {budget}"))
        for name, why in held.items():
            if name in state["changes"]:
                hold(main, state, name, why)
        for name in got["landed"]:
            mine = state["changes"].get(name)
            if mine is None:
                continue
            stacked = mine.get("stacked") if mine.get("place") == "proposed" else got.get("stacked")
            landed(main, mine, got["kinds"].get(name) or [], bool(stacked))
    ''')
    rep('''    state["train_read"] = _stamp() if got.get("proposed") else None
        if got.get("cancelled"):
            state["cancel"] = True
    ''','''    state["train_read"] = _stamp() if got.get("proposed") else None
        if got.get("cancelled") and not budget:
            state["cancel"] = True
    ''')
    rep('''def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:''','''def landed(main: Path, mine: dict, signals: list, stacked: bool) -> None:
        """Change `mine` placed `landed`, its cost the higher of the figure kept and its own
        commit's (729)."""
        usd = round(max(change_usd(mine), landed_usd(main, mine["name"])), 4)
        mine.update(place="landed", signals=signals, pr=None, stacked=stacked,
                    pushed=pushed(main, mine["name"]), usd=usd)  # fmt: skip


    def landed_meanwhile(main: Path, state: dict) -> None:
        """Each `ready` change whose `Close` commit is already on the base branch, placed `landed`:
        one a train landed while no loop read it, as after a crash (729)."""
        ready = [n for n, m in state["changes"].items() if m["place"] == "ready"]
        base = factory._base(main) if ready else None
        closed = factory.closes(main, base)[0] if base else {}
        for name in [n for n in ready if n in closed]:
            mine = state["changes"][name]
            landed(main, mine, mine.get("signals") or [], bool(mine.get("stacked")))
            note(main, state, name, "landed while no loop read it: its Close is on the base branch")


    def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:''')

    rep('''    if "train" in running:
            return found
        if any(m["place"] == "proposed" for m in state["changes"].values()):
            # The train waits on a pull request: read again at most once in `MERGE_EVERY`, and no
            # other train begins meanwhile (555 R20).
            read = state.get("train_read")
            if read is None or _since(read) >= factory.train.MERGE_EVERY:
                found.append(("train", lambda: train_wait(main, state_copy(state))))
        elif not stops:
            due = landing_due(state, state["config"]["land_batch"])
            if due:
                found.append(("train", lambda d=due: land_batch(main, state_copy(state), d)))
        return found
    ''','''    state["train_there"] = None
        if "train" in running:
            return found
        landed_meanwhile(main, state)
        if any(m["place"] == "proposed" for m in state["changes"].values()):
            # The train waits on a pull request: read again at most once in `MERGE_EVERY`, and no
            # other train begins meanwhile (555 R20); never once a budget is spent (729).
            read = state.get("train_read")
            if not stops and (read is None or _since(read) >= factory.train.MERGE_EVERY):
                found.append(("train", lambda: train_wait(main, state_copy(state))))
        elif not stops and (due := landing_due(state, state["config"]["land_batch"])):
            # A train already under way begins none (729): the run's own, standing still, is run
            # again; any other, or one moving, is read again on a later pass.
            there = train_there(main, state)
            if there is None:
                found.append(("train", lambda d=due: land_batch(main, state_copy(state), d)))
            elif there["own"] and not there["moving"]:
                found.append(("train", lambda: resume_train(main, state_copy(state))))
            else:
                state["train_there"] = there
        return found
    ''')

    # the loop
    rep('''    state["cancel"] = False
        running: dict = {}
        workers = state["config"]["parallel"] + 2
    ''','''    state["cancel"] = False
        state.pop("train_stopped", None)
        running: dict = {}
        told = False  # `train --cancel` sent to the train in flight
        workers = state["config"]["parallel"] + 2
    ''')
    rep('''                else:
                        apply_change(main, state, key, got)
                write_state(main, state)
                if not state.get("code_changed") and (moved := code_changed(state)):
                    state["code_changed"] = moved
                ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
                if ends and not state["cancel"]:
                    state["cancel"] = True
                    if "train" in running:
                        run_step(main, list(TRAIN_COMMANDS["cancel"]), main)
    ''','''                else:
                        apply_change(main, state, key, got)
                keep_costs(state)
                write_state(main, state)
                told = told and "train" in running
                if not state.get("code_changed") and (moved := code_changed(state)):
                    state["code_changed"] = moved
                ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
                if ends and not state["cancel"]:
                    state["cancel"] = True
                    if "train" in running and not told:
                        run_step(main, list(TRAIN_COMMANDS["cancel"]), main)
                        told = True
                elif "train" in running and not told and (stops := spent(main, state)):
                    # A budget spent mid-train stops it after its step in flight (729, 216 R27):
                    # no cancel of the run's, so builds in flight still go on to `stage: test`.
                    state["train_stopped"] = "; ".join(stops)
                    run_step(main, list(TRAIN_COMMANDS["cancel"]), main)
                    told = True
    ''')
    rep('''            retries = [r for m in state["changes"].values() if (r := _retry_in(m)) is not None]
                parked = bool(retries) and not state["cancel"] and not hard_stops(main, state)
                if not running and not parked:
                    return end_run(main, state)
                slice_s = min([PARK_SLICE, *retries]) if parked else None
    ''','''            retries = [r for m in state["changes"].values() if (r := _retry_in(m)) is not None]
                # Another train moving is waited out as a park is (729).
                moving = bool((state.get("train_there") or {}).get("moving"))
                parked = (bool(retries) or moving) and not state["cancel"] and not hard_stops(
                    main, state
                )
                if not running and not parked:
                    return end_run(main, state)
                # While a train runs, the loop still wakes to read the cancel file and the budgets.
                timed = parked or "train" in running
                slice_s = min([PARK_SLICE, *retries]) if timed else None
    ''')
    rep('''    if state.get("stops"):
            return "; ".join(state["stops"])
        return state.get("planned_out") or "nothing left to take"
    ''','''    if state.get("stops"):
            return "; ".join(state["stops"])
        if there := state.get("train_there"):
            return train_there_said(there)
        return state.get("planned_out") or "nothing left to take"
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "landed_changes_reach or higher_figure or mid_train or proposal_is_left or never_reads_the_proposed or own_train_still or moving_holds or standing_still or during_a_crash" -p no:randomly 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    12 passed, 198 deselected in 2.44s

### Call 35

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''def end_run(main: Path, state: dict) -> int:
        where = factory._slot_dir(main)
    ''','''def end_run(main: Path, state: dict, extra: dict | None = None) -> int:
        where = factory._slot_dir(main)
    ''')
    rep('''                         "summary": path.relative_to(main).as_posix(),
                             **summary(main, state)})  # fmt: skip
    ''','''                         "summary": path.relative_to(main).as_posix(),
                             **summary(main, state), **(extra or {})})  # fmt: skip


    # The ways on from a train a run left (729).
    TRAIN_WAYS_ON = ["/sdlc-factory:land finishes it", "train --stop puts every change not landed back"]


    def end_stopped(main: Path, state: dict) -> int:
        """`--cancel` on a run no loop holds, as a crashed one leaves it (729): ended as cancelled,
        through `end_run()`, which writes the summary. A train the run left is named with the two
        ways on, never touched."""
        state["cancel"] = True
        train = factory.read_train(main)
        extra = None
        if train is not None:
            extra = {"train": {"order": list(train["order"]), "by": train.get("by"),
                               "ways_on": TRAIN_WAYS_ON}}  # fmt: skip
        return end_run(main, state, extra)
    ''')
    rep('''        with autopilot_lock(main) as held:
                if held or where is None:
                    return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
            (where / AUTOPILOT_CANCEL)''','''        with autopilot_lock(main) as held:
                state = read_state(main) if held and where is not None else None
                if state is not None and not state.get("ended"):
                    return end_stopped(main, state)
                if held or where is None:
                    return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
            (where / AUTOPILOT_CANCEL)''')
    rep('''    warnings += ranking_warnings(ranking, found)
    ''','''    warnings += ranking_warnings(ranking, found)
        if (train := factory.read_train(main)) is not None:
            # While the person is still there to finish it (729).
            warnings.append(
                f"a train of {', '.join(map(str, train['order']))} is under way, begun by "
                f"{train.get('by')}: autopilot begins no train past it; /sdlc-factory:land "
                "finishes it, or train --stop puts it back"
            )
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "crashed_run or warns_of_a_train" -p no:randomly 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 208 deselected in 0.30s

### Call 36

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_autopilot.py tests/test_land_pr.py tests/test_modules.py 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    1
    E       KeyError: 'name'

    plugins/factory/scripts/autopilot.py:740: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_land_batch_reads_a_deploy_stop - KeyErro...
    FAILED tests/test_autopilot.py::test_a_waiting_deploy_ends_the_run - KeyError...
    FAILED tests/test_land_pr.py::test_autopilot_builds_on_while_a_proposal_waits
    3 failed, 508 passed in 271.65s (0:04:31)

### Call 37

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    def rep(old,new,n=1):
        global s
        assert s.count(old)==n, (s.count(old), old[:80])
        s=s.replace(old,new)
    rep('''def change_usd(mine: dict) -> float:''','''def change_usd(mine: dict, name: str | None = None) -> float:''')
    rep('''    tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / mine["name"]
        read = factory.run_cost(folder)["usd"] if folder.is_dir() else 0.0''','''    tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / (name or mine["name"])
        read = factory.run_cost(folder)["usd"] if folder.is_dir() else 0.0''')
    rep('''    for mine in (state.get("changes") or {}).values():
            mine["usd"] = round(change_usd(mine), 4)''','''    for name, mine in (state.get("changes") or {}).items():
            mine["usd"] = round(change_usd(mine, name), 4)''')
    rep('''def landed(main: Path, mine: dict, signals: list, stacked: bool) -> None:
        """Change `mine` placed `landed`, its cost the higher of the figure kept and its own
        commit's (729)."""
        usd = round(max(change_usd(mine), landed_usd(main, mine["name"])), 4)
        mine.update(place="landed", signals=signals, pr=None, stacked=stacked,
                    pushed=pushed(main, mine["name"]), usd=usd)  # fmt: skip''','''def landed(main: Path, name: str, mine: dict, signals: list, stacked: bool) -> None:
        """Change `name` placed `landed`, its cost the higher of the figure kept and its own
        commit's (729)."""
        usd = round(max(change_usd(mine, name), landed_usd(main, name)), 4)
        mine.update(place="landed", signals=signals, pr=None, stacked=stacked,
                    pushed=pushed(main, name), usd=usd)  # fmt: skip''')
    rep('''        landed(main, mine, got["kinds"].get(name) or [], bool(stacked))''','''        landed(main, name, mine, got["kinds"].get(name) or [], bool(stacked))''')
    rep('''        landed(main, mine, mine.get("signals") or [], bool(mine.get("stacked")))''','''        landed(main, name, mine, mine.get("signals") or [], bool(mine.get("stacked")))''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py tests/test_land_pr.py -k "deploy_stop or waiting_deploy or builds_on_while" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    4 passed, 278 deselected in 0.83s

### Call 38

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''    for mine in (state.get("changes") or {}).values():
            total += change_usd(mine)'''
    assert s.count(old)==1
    s=s.replace(old,'''    for name, mine in (state.get("changes") or {}).items():
            total += change_usd(mine, name)''')
    open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/autopilot.py | 209 +++++++++++++++++++++++---
     plugins/factory/scripts/factory.py   |   8 +-
     scripts/board.py                     |  15 +-
     tests/test_autopilot.py              | 279 +++++++++++++++++++++++++++++++++++
     tests/test_modules.py                |  21 ++-
     5 files changed, 496 insertions(+), 36 deletions(-)

### Call 39

Command:
    uv run --group dev pytest -q tests/test_autopilot.py tests/test_modules.py -k "landed_changes_reach or bands_figures or mid_train" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       assert [12.0, 12.0] == [15.0, 15.0]
    E           AssertionError: the loop never cancelled the train
    E           assert False
    E           AssertionError: the loop never cancelled the train
    E           assert False
    E           AssertionError: the loop never cancelled the train
    E           assert False
    E       AssertionError: {'running': True, 'id': '20261204T010000Z', 'started': '2026-12-04T01:00:00Z', 'hours': {'used': 0.0, 'limit': None, 'left': None}, ...}
    E       assert 3.75 == 7.75
    FAILED tests/test_autopilot.py::test_two_landed_changes_reach_the_cap - asser...
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[usd]
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[hours]
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[cancel]
    FAILED tests/test_modules.py::test_the_bands_figures_are_autopilots - Asserti...
    5 failed, 434 deselected in 33.26s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "mid_train or proposal_is_left or never_reads_the_proposed" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'ended', 'reason': 'cancelled by autopilot --cancel', 'summary': '.sdlc/reports/autopilot/20261230T153005Z/summary.md', 'id': '20261230T153005Z', ...}
    E       assert 'the run cost $80' in 'cancelled by autopilot --cancel'
    E       AssertionError: {'state': 'ended', 'reason': 'cancelled by autopilot --cancel', 'summary': '.sdlc/reports/autopilot/20261230T153005Z/summary.md', 'id': '20261230T153005Z', ...}
    E       assert 'hours are spent' in 'cancelled by autopilot --cancel'
    E       AssertionError: ([['train', '--run'], ['train', '--stop']], {'held': {'001-aa': 'the train stopped at cancel: cancelled by train --can...ed': [{...}], 'stopped': {'next': 'cancel', 'reason': 'cancelled by train --cancel'}}, 'said':
    E       assert (['train', '--stop'] not in [['train', '--run'], ['train', '--stop']])
    E       AssertionError: assert 'train' not in {'train': <function starts.<locals>.<lambda> at 0x10b8776a0>}
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[usd]
    FAILED tests/test_autopilot.py::test_a_budget_or_cancel_reached_mid_train_stops_it_once[hours]
    FAILED tests/test_autopilot.py::test_a_cancelled_train_with_a_proposal_is_left_under_way
    FAILED tests/test_autopilot.py::test_a_spent_budget_never_reads_the_proposed_train_again
    4 failed, 1 passed, 205 deselected in 3.09s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "moving_holds or standing_still or during_a_crash or crashed_run or warns_of_a_train" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'train' not in {'train': <function starts.<locals>.<lambda> at 0x10baa7380>}
    E       AssertionError: assert 'train' not in {'train': <function starts.<locals>.<lambda> at 0x10bb57920>}
    E       AssertionError: {'state': 'ended', 'reason': 'no candidate is left within the bounds', 'summary': '.sdlc/reports/autopilot/20261230T153034Z/summary.md', 'id': '20261230T153034Z', ...}
    E       assert ('009-theirs' in 'no candidate is left within the bounds')
    E       AssertionError: assert 'train' not in {'train': <function starts.<locals>.<lambda> at 0x10baa7380>}
    E       AssertionError: {'refusals': ['no autopilot --run is under way']}
    E       assert (1 == 0)
    E       AssertionError: {'goal': {'source': 'register', 'arg': 'theme:drafts', 'title': 'the drafts theme', 'serves': [], ...}, 'alternatives'...rafts'], 'usd': 20.0, 'hours': 6.0, ...}, 'config': {'enabled': True, 'parallel': 3, 'wait': 30
    E       assert False
    FAILED tests/test_autopilot.py::test_a_train_moving_holds_nothing_and_begins_nothing[autopilot]
    FAILED tests/test_autopilot.py::test_a_train_moving_holds_nothing_and_begins_nothing[person]
    FAILED tests/test_autopilot.py::test_a_train_standing_still_ends_the_run_naming_it
    FAILED tests/test_autopilot.py::test_a_change_landed_during_a_crash_counts_as_landed
    FAILED tests/test_autopilot.py::test_cancel_ends_a_crashed_run_and_begin_then_works
    FAILED tests/test_autopilot.py::test_the_preview_warns_of_a_train_under_way
    6 failed, 204 deselected in 2.36s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "own_train_still or standing_still or landed_changes_reach" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert|Key)|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'usd'
    E       AssertionError: [['train', '--run']]
    E       assert [['train', '--run']] == [['accept', '...in', '--run']]
    E       AssertionError: {'state': 'ended', 'reason': 'no candidate is left within the bounds', 'summary': '.sdlc/reports/autopilot/20261230T153447Z/summary.md', 'id': '20261230T153447Z', ...}
    E       assert ('009-theirs' in 'no candidate is left within the bounds')
    FAILED tests/test_autopilot.py::test_two_landed_changes_reach_the_cap - KeyEr...
    FAILED tests/test_autopilot.py::test_the_runs_own_train_still_there_is_run_again
    FAILED tests/test_autopilot.py::test_a_train_standing_still_ends_the_run_naming_it
    3 failed, 207 deselected in 5.36s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "landed_changes_reach" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert|Key)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert [None, None] == [12.0, 12.0]
    1 failed, 209 deselected in 37.44s

### Call 44

Command:
    git diff -U0 plugins scripts | grep -nE "^\+.*(if False|if True:|^\+\s+pass$|for name in \[\]:)"; uv run --group dev pytest -q tests/test_autopilot.py tests/test_modules.py -k "landed_changes_reach or higher_figure or mid_train or proposal_is_left or never_reads_the_proposed or own_train_still or moving_holds or standing_still or during_a_crash or crashed_run or warns_of_a_train or bands_figures" -p no:randomly 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    15 passed, 424 deselected in 4.43s

### Call 45

Command:
    grep -n "cancel\|dollar\|cap\b\|run_usd\|costs" plugins/factory/skills/autopilot/SKILL.md | head -30; echo ---; awk '/^## Autopilot/,/^## [^A]/' plugins/factory/README.md | grep -n "cancel\|dollar\|cap\|train\|crash" | head -40
Exit: 0
Stages: 0 0 0
Output:
    84:`train --cancel` does, and is no approval of anything:
    87:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    97:(any, when they name none), a dollar cap and the hours it may run, both required, and the highest
    193:dollar cap or hours, with a candidate nobody ranked and no `--ranking`, or with a ranking that
    ---
    4:bounds it: which seeds or themes it may take, a dollar cap, the hours it may run, and the highest
    12:Each pass of the loop reads the off switch (`autopilot --cancel` writes
    13:`sdlc-factory-autopilot.cancel`, read between steps), the clock, the dollars spent and both
    23:lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    24:running each change's acceptance checks after its train begins, never before it: `factory.py
    27:gets, and taken out with `train --eject`, whose fault, where the train names none, is checks still
    30:refused there ends the train with `train --stop`. It waits up to `wait` minutes for a change
    33:requests, and a train stopped at `wait` is no stop: each change it proposed is placed `proposed`
    34:with its pull request, the run builds on, reads the train again at most once in `MERGE_EVERY` and
    35:begins no other train while it waits. At its end the train is left under way, and the summary
    108:excludes or the train stops on; one whose own acceptance checks failed, or ran out of time, which it
    130:Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
    131:flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
    136:cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    178:  behaviour review moves a catch to the landing rather than losing it. The retrospective's escape rate by

### Call 46

Command:
    n=$(grep -n "^## Autopilot" plugins/factory/README.md | head -1 | cut -d: -f1); sed -n "$n,$((n+40))p" plugins/factory/README.md; echo ----; sed -n "$((n+125)),$((n+140))p" plugins/factory/README.md; echo ----; sed -n 55,95p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --summary
    ```

    `config` says a broken `.sdlc/factory.toml` first, and gives `land`, the base branch's `[land]`:
    with `land.auto` off, autopilot refuses to begin, since it would land by another door. A
    `--summary` that refuses has no run to summarise; one that prints `running: true` means a run is
    under way: show its summary (what landed, what is in flight, what is held, the calls made, each
    budget) and offer to stop it, which writes only the cancel file the loop reads between steps, as
    `train --cancel` does, and is no approval of anything:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    ```

    Then stop: one run at a time.

    ## Step 1 — The bounds and the ranking (writes only the ranking)

    Ask the person, as plain text, for the run's goal and bounds: the goal (optional: a goal or
    milestone id from the direction doc, such as `M3`, a register theme as `theme:<name>`, or a goal in

### Call 47

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''Each pass of the loop reads the off switch (`autopilot --cancel` writes
    `sdlc-factory-autopilot.cancel`, read between steps), the clock, the dollars spent and both
    budgets; takes''','''Each pass of the loop reads the off switch (`autopilot --cancel` writes
    `sdlc-factory-autopilot.cancel`, read between steps), the clock, the dollars spent and both
    budgets, and while a train runs it wakes at least every `PARK_SLICE` seconds to read them; takes''')
    rep('''names each proposed change with its pull request and `/sdlc-factory:land` as the way on.
    ''','''names each proposed change with its pull request and `/sdlc-factory:land` as the way on.
    Before it lands a batch it reads the train already under way, if any. The run's own (begun by
    autopilot, every change in it one this run opened), standing still as a crash leaves it, is run
    again: its acceptance checks still due, then `train --run`. Any other, or one a `train --run` is
    moving, begins nothing and holds nothing: the ready changes wait, the run looks again on a later
    pass, sleeping as for a parked change when nothing else runs, and once another's train stands
    still with nothing else to do the run ends naming it, `/sdlc-factory:land` the way on. A ready
    change whose `Close` commit is already on the base branch is counted landed. `--preview` warns
    while a train is under way.
    ''')
    rep('''Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
    flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
    spent, no agent session starts at all. `--begin`''','''Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
    flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
    spent, no agent session starts at all. The dollars are each change's `runs/costs.jsonl`, kept in
    the run's state as last read, and once it lands read again from its own commit, its landing agents'
    included, so a change whose folder its close removed still counts. A budget, the dollars or the
    hours spent while a train runs, or a cancel, sends `train --cancel` once: the train stops after its
    step in flight, its unlanded changes put back at `stage: test` and held naming the budget, and the
    run never runs it again; where a change in it is already proposed, it is left under way instead,
    never `train --stop`. A budget's stop is no cancel, so builds in flight still reach `stage: test`.
    `--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on; `--begin` then works. `--begin`''')
    open(p,'w').write(s)

    p='plugins/factory/skills/autopilot/SKILL.md'
    s=open(p).read()
    rep('''spent nothing new starts and what is in flight is taken on to `stage: test` and left there
    unlanded; once the dollars or the hours are spent, no agent session starts at all. Then it writes''','''spent nothing new starts and what is in flight is taken on to `stage: test` and left there
    unlanded; once the dollars or the hours are spent, no agent session starts at all. The dollars
    count every change it opened, a landed one's landing included, and a train under way when a
    budget runs out, or when you cancel, stops after its step in flight. Then it writes''')
    rep('''budget) and offer to stop it, which writes only the cancel file the loop reads between steps, as
    `train --cancel` does, and is no approval of anything:
    ''','''budget) and offer to stop it, which writes only the cancel file the loop reads between steps, as
    `train --cancel` does, and is no approval of anything. One that prints `running: false` with no
    `ended` is a run whose loop stopped, a crash: the same `--cancel` ends it as cancelled, writing its
    summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the ways on;
    it starts, stops and lands nothing itself:
    ''')
    open(p,'w').write(s)

    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    rep('''common dir, never in a tree; `--run`, the loop, under `run_records.AUTOPILOT_RUN_LOCK`; `--cancel`,
    which writes `AUTOPILOT_CANCEL`, read between steps; and `--summary`, read-only.''','''common dir, never in a tree; `--run`, the loop, under `run_records.AUTOPILOT_RUN_LOCK`; `--cancel`,
    which writes `AUTOPILOT_CANCEL`, read between steps, or ends a run no loop holds
    (`end_stopped()`, 729); and `--summary`, read-only.''')
    open(p,'w').write(s)
    EOF
    grep -n "running\|interrupted" plugins/factory/scripts/autopilot.py | grep -n summary | head
Exit: 0
Stages: 0 0 0
Output:
    31:2570:            return factory.emit({"running": not held, **summary(main, state)})

### Call 48

Command:
    git grep -n "autopilot --cancel\|run_usd\|costs_of\|run_cost" -- README.md docs plugins/factory/README.md plugins/factory/skills scripts/board.py AGENTS.md | grep -v "^plugins/factory/README.md:\(1[0-9]\|2[0-9]\)" | head -20
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/skills/autopilot/SKILL.md:13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel)'
    plugins/factory/skills/autopilot/SKILL.md:92:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    scripts/board.py:483:    run's own sessions and each change it opened, as `run_usd()` sums them: a change's folder,

### Call 49

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    2093 +                 (bool(retries) or moving) and not state["cancel"] and not hard_stops(main, state)
    2094 |             )
         |

    1 file would be reformatted, 532 files already formatted

### Call 50

Command:
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py && uv run --group dev ruff format --check . | tail -1 && git diff --stat
Exit: 0
Output:
    1 file reformatted
    533 files already formatted
     plugins/factory/README.md                 |  21 ++-
     plugins/factory/scripts/autopilot.py      | 212 ++++++++++++++++++++---
     plugins/factory/scripts/factory.py        |   8 +-
     plugins/factory/skills/autopilot/SKILL.md |   9 +-
     scripts/board.py                          |  15 +-
     tests/test_autopilot.py                   | 279 ++++++++++++++++++++++++++++++
     tests/test_modules.py                     |  21 ++-
     7 files changed, 524 insertions(+), 41 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 51

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 729 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 81.059 tests/test_land_pr.py
    remote-gate-time 0.290 tests/test_lifecycles.py
    remote-gate-time 3.596 tests/test_metrics.py
    remote-gate-time 16.160 tests/test_patch_round.py
    remote-gate-time 1.617 tests/test_prompts.py
    remote-gate-time 30.252 tests/test_pull_review.py
    remote-gate-time 3.806 tests/test_register_edits.py
    remote-gate-time 5.066 tests/test_register_move.py
    remote-gate-time 0.274 tests/test_risk.py
    remote-gate-time 0.116 tests/test_run_records.py
    remote-gate-time 0.692 tests/test_ship_ledger.py
    remote-gate-time 2.668 tests/test_status.py
    remote-gate-time 1.289 tests/test_suite_cost.py
    remote-gate-time 14.438 tests/test_train_lifecycle.py
    remote-gate-time 2.509 tests/test_tune.py
    remote-gate-time 0.644 tests/test_upstream.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out - AssertionError: ['autopilot.end_stopped reads the state: list it', 'autopilot.preview reads the state: list it', 'autopilot.resume_train reads the state: lis
    Remote gate red (red at gate (1): pytest): run 52783184049

### Call 52

Command:
    grep -n "def test_no_reader_of_either_state_is_left_out" -B5 -A40 tests/test_train_lifecycle.py | head -80
Exit: 0
Stages: 0 0
Output:
    932-
    933-
    934-@pytest.mark.portable
    935:def test_no_reader_of_either_state_is_left_out() -> None:
    936-    """R9: every function in the scripts that reads the train's state or a change's in it is
    937-    listed, and none that no longer does. The finder is shown to catch a sample."""
    938-    sample = (
    939-        "def asked(root):\n    return factory.read_train(root)\n"
    940-        "def carded(card):\n    return card.get('loop_idle')\n"
    941-        "def taken(state):\n    return state['ejected']\n"
    942-        "def other(state):\n    return state['order']\n"
    943-    )
    944-    assert lifecycles.found_in("train", sample, _reads) == {
    945-        "train.asked", "train.carded", "train.taken"
    946-    }  # fmt: skip
    947-    assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
    948-    left = lifecycles.unlisted(
    949-        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
    950-    )
    951-    assert not left, left

### Call 53

Command:
    grep -n "^TRAIN_READERS\|^MEMBER_READERS\|^PASSES_ON\|^SCHEDULES\|autopilot\." tests/test_train_lifecycle.py | head -30
Exit: 0
Stages: 0 0
Output:
    580:MEMBER_READERS = {
    727:TRAIN_READERS = {
    775:    "autopilot.begin_refusals": (
    807:    return factory.autopilot.begin_refusals(root, bounds, {"enabled": True})
    811:PASSES_ON = {
    833:SCHEDULES = {

### Call 54

Command:
    sed -n 700,870p tests/test_train_lifecycle.py
Exit: 0
Output:
        "train.train_record": "a change's place and what it stacked on, for its commit",
        "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",
        "train._act": "acts on the marshal's checked ruling over the live changes (596)",
        "train._order_live": "puts the marshal's order in the live changes' places",
        "train._change_said": "a live change's line in the marshal's prompt",
        "train._reds_said": "the live changes' earlier reds, for the marshal's fault call",
        "train._marshal_due": "whether two or more live changes let the marshal be called",
        "train.marshal_check": "whether a ruling names a live change, before it is acted on",
        "train.order_refusal": "whether an order names exactly the live changes, in their order",
        "train._fault_refusal": "whether a fault's evidence names a path only that live change edits",
        "train.marshal_prompt": "the train's order and its live changes, for the marshal's prompt",
        "train._fault_proof": "which of two live changes each line of a fault's evidence proves, by "
        "the paths only one of them edits (614)",
        "train.pair_open": "whether a live upper change's round opens beside the lower's (614)",
        "train._paired_above": "the live change whose round runs beside a live change's (614)",
        "train._round_step": "a set-aside round waits for every live change below it to restack (614)",
        "train._train_aside": "sets aside a live change's paired round the reading named (614)",
        "landing._train_moved": "unstacks every live change once the base moved",
        "landing.finished": "records a merged change landed, unstacking the live ones if the base "
        "moved",

### Call 55

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    old='''    "factory._record_land": (lambda root, run: _placed(root), TREE_STATES),
    }  # fmt: skip
    '''
    new='''    "factory._record_land": (lambda root, run: _placed(root), TREE_STATES),
        "autopilot.train_there": (
            lambda root, run: (factory.autopilot.train_there(root, {"changes": {}}) or {}).get(
                "moving"), {None: None, "under way": False, "running": True}),
    }  # fmt: skip
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''    "landing.red_at_landing": "reads the train's gate entries for the change, whether one read "
        "red at landing (651 R1), deciding nothing by its state",
    '''
    new='''    "landing.red_at_landing": "reads the train's gate entries for the change, whether one read "
        "red at landing (651 R1), deciding nothing by its state",
        "autopilot.preview": "warns of a train under way (729), deciding nothing by its state",
        "autopilot.end_stopped": "names the train a crashed run left, with its ways on (729), "
        "touching nothing",
        "autopilot.resume_train": "the run's own train, which `train_there()` found standing still, "
        "its live changes' checks run and `train --run` (729)",
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_lifecycle.py -n 1 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    ERROR tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it
    32 passed, 11 errors in 23.52s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -n 1 2>&1 | grep -E "^E  " | sort | uniq | head
Exit: 0
Stages: 1 0 0 0 0
Output:
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/729-autopilot-keeps-to-its-budget-and-ends-cleanly/plugins/factory/scripts/train.py'> = factory.train
    E        +    where <function cmd_train at 0x108c92ca0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/729-autopilot-keeps-to-its-budget-and-ends-cleanly/plugins/factory/scripts/train.py'>.cmd_trai
    E        +  where 1 = <function cmd_train at 0x108c92ca0>(PosixPath('<tmp>/pytest-of-<user>/pytest-5968/popen-gw0/trains0/begun'), begin=['001', '002'], by='auto')
    E       AssertionError: assert 1 == 0

### Call 57

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -n 1 -x 2>&1 | grep -B30 "assert 1 == 0" | grep -v "^E   *+" | head -50
Exit: 0
Stages: 2 0 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    E
    ==================================== ERRORS ====================================
    _ ERROR at setup of test_the_trains_state_is_read_from_its_file_and_its_lock[None] _
    [gw0] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/729-autopilot-keeps-to-its-budget-and-ends-cleanly/.venv/bin/python

    tmp_path_factory = TempPathFactory(_given_basetemp=PosixPath('<tmp>/pytest-of-jafaeldo...7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-5972/popen-gw0'), _retention_count=3, _rete

        @pytest.fixture(scope="module")
        def made(tmp_path_factory) -> dict[str, Path]:
            """The repos every case copies: `ready`, two changes ready to land and no train; and `begun`,
            a train begun over both."""
            where = tmp_path_factory.mktemp("trains")
            ready = _three(where, n=2)[0]
            begun = lifecycles.copy_repo(ready, where / "begun")
    >       assert factory.train.cmd_train(begun, begin=["001", "002"], by="auto") == 0
    E       AssertionError: assert 1 == 0

### Call 58

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -n 1 -x 2>&1 | grep -i "refusal\|captured stdout" -A3 | head -20; env | grep -i "SDLC\|AGENT" | cut -c1-80
Exit: 0
Stages: 0 0 0
Output:
    ---------------------------- Captured stdout setup -----------------------------
      created  worktree <tmp>/pytest-of-<user>/pytest-5976/popen-gw0/trains0/host/.claude/worktrees/001-aa  (branch 001-aa, from main, main checkout /private/var/folders/77/7hp7dyv131s3j_278
      created  <tmp>/pytest-of-<user>/pytest-5976/popen-gw0/trains0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/intent.md  (plugin template)

    --
      "refusals": [
        "train --begin --by auto lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    AI_AGENT=claude-code_2-1-352_agent
    CLAUDE_CODE_AGENT=sdlc-factory:builder
    CLAUDE_CODE_CHILD_NOTES_DIR=/private/tmp/claude-501/-Users-<term>-projects-pe
    PWD=<path-to-clone>/.claude/worktrees/729-autopilot-keep
    SDLC_CPUS=1
    SDLC_MACHINE_HELD=1
    SDLC_FACTORY_AGENT_SESSION=1
    OLDPWD=<path-to-clone>/.claude/worktrees/729-autopilot-k

### Call 59

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_train_lifecycle.py -n 1 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...........................................                              [100%]
    43 passed in 32.32s

### Call 60

Command:
    uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 729 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    534 files already formatted

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 61

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 729 2>&1 | tail -4; git status --short
Exit: 0
Output:
    729-autopilot-keeps-to-its-budget-and-ends-cleanly: this code already passed an earlier check (2026-12-30T15:53:38Z), which the round's snapshot takes as its gate; nothing ran
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/autopilot/SKILL.md
     M scripts/board.py
     M tests/test_autopilot.py
     M tests/test_modules.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/

