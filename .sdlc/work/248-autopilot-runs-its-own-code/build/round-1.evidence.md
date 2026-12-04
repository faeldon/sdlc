# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bf3b0948-1451-4d6b-9c28-6816926cb8d5
Task: build

### Call 1

Command:
    ls .sdlc/work/248-autopilot-runs-its-own-code/ && cat .sdlc/work/248-autopilot-runs-its-own-code/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    uv run --group dev pytest tests/test_modules.py tests/test_windows.py tests/test_skills.py -q -n auto
    uv run --group dev pytest -q -m portable
    ./check.sh
    ```

    Healthy: every test passes, the new ones from R1–R9 included. `./check.sh` ends green, with ruff,
    the format check, pytest and `claude plugin validate --strict` all clean.

    The person's checks, which no requirement rests on:

    - In this repo, run `factory.py autopilot --preview` and read the new *Budgets* line. It should
      name `scripts/`, `templates/`, `guide/`, `hooks/`, `.claude-plugin/` and
      `plugins/factory/{scripts,agents,prompts,.claude-plugin}/`.
    - On the next bounded run (M25), a seed that edits the factory should show `held: touches the code
      this run runs: …` in `escalations.md` and the summary.

    ?? .sdlc/work/248-autopilot-runs-its-own-code/
    d570c77 File 2026-12-04-23
    dd00c4b Close 245-board-shows-what-runs
    61ea88e The board shows what is running, and only what needs you under Needs you

### Call 2

Command:
    wc -l plugins/factory/scripts/autopilot.py tests/test_autopilot.py && grep -n "^def \|^    def \|^[A-Z_]* = " plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    1211:def hold(main: Path, state: dict, name: str, why: str) -> None:
    1217:def note(main: Path, state: dict, name: str, line: str) -> None:
    1235:def record_calls(main: Path, state: dict, calls: list[dict]) -> None:
    1262:def apply_change(main: Path, state: dict, name: str, got: dict) -> None:
    1302:def apply_wave(main: Path, state: dict, got: dict) -> None:
    1329:def apply_landing(main: Path, state: dict, got: dict) -> None:
    1343:def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:
    1376:def state_copy(state: dict) -> dict:
    1380:def cancelled(main: Path) -> bool:
    1385:def run_loop(main: Path) -> int:
    1439:def end_reason(state: dict) -> str:
    1447:def end_run(main: Path, state: dict) -> int:
    1464:def register_moved(main: Path, state: dict) -> dict | None:
    1480:def summary(main: Path, state: dict) -> dict:
    1506:def plan_lines(plans: list[dict]) -> list[str]:
    1523:def write_summary(main: Path, state: dict) -> Path:
    1601:def preview_question(goal: dict, bounds: dict, cfg: dict) -> str:
    1616:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    1681:def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    1706:def cmd_autopilot(

### Call 3

Command:
    sed -n 1,60p plugins/factory/scripts/autopilot.py && sed -n 200,300p plugins/factory/scripts/autopilot.py && sed -n 575,800p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    def contract_lines(folder: Path) -> list[str]:
        """Each `- CONTRACT:` or `- RELAX:` line an agent's reply in the change's folder holds."""
        found = []
        for path in sorted(folder.rglob("*.md")):
            rel = path.relative_to(folder).as_posix()
            if not rel.startswith(("build/", "reviews/", "decision", "runs/spec-draft")):
                continue
            for m in CONTRACT_RE.finditer(path.read_text(encoding="utf-8", errors="replace")):
                found.append(f"{rel}: {m.group(1)}: {m.group(2)}")
        return found


    # ---------------------------------------------------------------- opening seeds (R11, R12)


    def plan_wave(main: Path, state: dict, items: list[dict], room: int) -> dict:
        """The planner's next plan (231 R8) toward the run's goal: every candidate placed, at most
        `room` of them in its WAVE lines, which are the wave, in order. The script refuses a reply
        `read_plan()` won't read and asks once more with the refusal (the planner's mend); a second

### Call 4

Command:
    sed -n 1205,1240p plugins/factory/scripts/autopilot.py && sed -n 1340,1760p plugins/factory/scripts/autopilot.py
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

### Call 5

Command:
    sed -n 1,200p tests/test_autopilot.py; grep -n "^def \|^class \|FACTORY_ROOT\|portable" tests/test_autopilot.py
Exit: 0
Output:
    1581:def test_autopilot_waits_out_a_park_and_holds_past_its_deadline(
    1650:def _whole_host(tmp_path: Path) -> tuple[Path, Path]:
    1673:def _autopilot(root: Path, *args: str) -> subprocess.CompletedProcess:
    1681:def test_fake_claudes_marker_names_are_the_factorys() -> None:
    1691:def test_autopilot_run_lands_a_seed_through_real_subprocesses(tmp_path, monkeypatch) -> None:
    1774:def test_goals_come_from_the_real_status_json(tmp_path) -> None:
    1823:def test_a_goal_is_read_by_its_form() -> None:
    1845:def test_a_goal_only_narrows_the_candidates() -> None:
    1877:def test_the_preview_proposes_a_goal_when_none_is_stated() -> None:
    1910:def test_the_preview_names_a_goal_from_the_direction_doc(
    1951:def _goal_state(goal: dict | None, level: int = 2) -> dict:
    1956:def test_the_wave_brief_names_the_goal() -> None:
    1969:def _reply(tmp_path: Path, text: str) -> dict:
    1987:def test_the_planner_places_every_candidate(tmp_path) -> None:
    2064:def test_a_seed_the_planner_leaves_is_left_for_the_person(tmp_path, capsys, monkeypatch) -> None:
    2093:def test_the_intent_brief_carries_the_plan(tmp_path, capsys, monkeypatch) -> None:
    2111:def _register(root: Path, *ids: str) -> None:
    2119:def test_the_summary_says_whether_the_register_grew(tmp_path) -> None:
    2156:def test_a_run_begun_without_a_goal_resumes(tmp_path, capsys, monkeypatch) -> None:
    2182:def test_the_skill_quotes_the_preview_question() -> None:

### Call 6

Command:
    sed -n 340,560p tests/test_autopilot.py
Exit: 0
Output:
        _on_main(root, '[review]\nsensitive = ["scripts/closing.py"]\nirreversible = ["db/*.sql"]\n',
                 "config.toml")  # fmt: skip
        (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["mine/**"]\n', "utf-8")
        cfg, _ = ap.autopilot_config(root)
        assert cfg["guards"] == [".sdlc/SDLC.md", ".sdlc/REVIEW.md", "db/*.sql", "scripts/closing.py"]


    # ---------------------------------------------------------------- B. the judges (R11)


    WRITES = {"Write", "Edit", "Bash", "NotebookEdit", "MultiEdit"}


    def test_new_agents_have_no_write() -> None:
        """R11: the planner and the intent-writer read and reply; neither lists a tool that writes or
        runs, and each says it never commits."""
        import frontmatter as fm

        for name in ("autopilot-planner", "intent-writer"):
            post = fm.load(ROOT / "plugins" / "factory" / "agents" / f"{name}.md")

### Call 7

Command:
    sed -n 590,1000p tests/test_autopilot.py && sed -n 1180,1260p tests/test_autopilot.py
Exit: 0
Output:
            )
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        state = ap.read_state(root)
        first, second = sorted(state["changes"])
        assert state["changes"][first]["place"] == "held", state["changes"][first]
        assert why in state["changes"][first]["why"], state["changes"][first]["why"]
        assert state["changes"][second]["place"] == "waiting", "its dependent never builds"
        assert not [a for c, a in steps.log if c == second]
        assert not steps.ran("train", "--run") or first not in (out["landed"] or [])
        tree = root / ".claude" / "worktrees" / first
        record = (tree / ".sdlc" / "work" / first / "runs" / "autopilot.md").read_text("utf-8")
        assert "held: " in record and why in record
        summary = (root / out["summary"]).read_text(encoding="utf-8")
        assert f"- {first}: " in summary.split("## Held")[1]


    def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
        """R21: acceptance checks every one of which `read_only_command()` passes run through
        `accept` before the train; one it refuses holds the change; `cases` and `run-cases` never

### Call 8

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^FACTORY_ROOT\|^FACTORY_SCRIPT\|^PROMPTS_DIR\|^def sdlc_path\|^def _changed_paths\|^def risk_paths\|^def _base\b\|^def _base(" $F; n=$(grep -n "^def sdlc_path" $F | cut -d: -f1); sed -n "${n},$((n+30))p" $F; n=$(grep -n "^def _changed_paths" $F | cut -d: -f1); sed -n "${n},$((n+20))p" $F; n=$(grep -n "^def risk_paths" $F | cut -d: -f1); sed -n "${n},$((n+30))p" $F
Exit: 0
Output:
        return [p for p in paths if named(p)]


    def depth(
        root: Path, cfg: dict, rounds: list[dict], starts: list[int] = (), tier: int | None = None
    ) -> dict:
        """The depth this run reviews at, from the diff as it stands: `full` with no sensitive list
        (every run, as before there was a choice), when the diff touches a listed path, or once any
        round ran beyond `[light]` (a run never lightens); `light` otherwise. A round's place against
        `[light]`'s rounds is its place in its own run, counted from the newest restart at or before
        it (`starts`, the restarts' rounds), so a restart never deepens a light run. The tier says only
        which reviewers the light depth expects (`light_reviewers()`), never which depth runs, so a
        Tier 2's own test reviewer never counts as beyond `[light]`. Writes nothing."""

        def place(n: int) -> int:
            return n - max((s for s in starts if s <= n), default=1) + 1

        base = _base(root)
        listed = _sensitive(root, base) if base else []
        changed = _changed_paths(root, base) if base else []

### Call 9

Command:
    grep -n "autopilot.py\|_bind\|class _Live\|def __getattr__" plugins/factory/scripts/factory.py | head -20; ls scripts plugins/factory plugins/factory/scripts; ls -a; git check-ignore -v scripts/__pycache__/x.pyc
Exit: 0
Output:
    .sdlc
    agents
    AGENTS.md
    check.sh
    defaults
    docs
    evals
    guide
    hooks
    LICENSE
    NOTICE
    plugins
    pyproject.toml
    README.md
    scripts
    skills
    templates
    tests
    uv.lock
    .gitignore:2:__pycache__/	scripts/__pycache__/x.pyc

### Call 10

Command:
    ls -a plugins/factory; sed -n 7895,7925p plugins/factory/scripts/factory.py; grep -n "D8\|guards" plugins/factory/README.md | head -30; grep -n -i "guard\|hold" plugins/factory/skills/autopilot/SKILL.md | head -30
Exit: 0
Output:
        exclusive(
            arg("--preview", dest="mode", action="store_const", const="preview"),
            arg("--begin", dest="mode", action="store_const", const="begin"),
            arg("--run", dest="mode", action="store_const", const="run"),
            arg("--cancel", dest="mode", action="store_const", const="cancel"),
            arg("--summary", dest="mode", action="store_const", const="summary"),
    553:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    652:The goal only narrows what the run takes, never the bounds, the guards or what it holds.
    671:`guards` (unset, the policy and review docs, `[review] irreversible` and `[review] sensitive`, so
    3:description: Start the factory's autopilot for while you're away — behind one approval of its goal and bounds (a goal from the direction doc, a register theme or your own, the seeds or themes, a dollar cap, hours, the highest tier), the s
    28:**The script is the scheduler, never this session.** `factory.py autopilot --run` holds the queue,
    41:**holds** (leaves unlanded, under Needs you, nothing that depends on it built) a change that
    42:touches a path in the base branch's `[autopilot] guards` (unset, its policy and review docs and
    51:state. The goal only narrows what the run takes, never the bounds, the guards or the holds. The
    101:backtick or a `"` in it stays literal. `--preview` writes nothing. A `--goal` id the direction doc doesn't hold open is
    106:`enabled`, `parallel`, `wait`, `debt`, `risk`, the weights and the `guards`), `candidates` (the
    118:> `Run autopilot toward <goal.arg> "<goal.title>" (<goal.source>) until $<usd> or <hours> hours are spent, review debt reaches <debt> or change risk <risk>, or you turn it off: it plans seeds from the register toward that goal within th
    124:file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    126:text, answers in parentheses, right after what the preview holds, and stop.
    142:no `--goal`, with a goal or milestone the direction doc no longer holds open, when the base

### Call 11

Command:
    sed -n 545,560p plugins/factory/README.md; sed -n 640,700p plugins/factory/README.md; sed -n 36,55p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    `runs/costs.jsonl` for the models, its `reviews/` for what each round and each landing round kept):
    **What it decides, and how it is recorded.** It answers an escalated default as its default, a look
    as seen, and a blocking call with the option its raiser recommended, each as autopilot's, never
    yours: the ledger's line says so, each call is in the change's `runs/autopilot.md` and the run's
    `escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`. It never upgrades a change
    to Tier 2, never runs the skills' cases or an acceptance check the read-only list refuses, and it
    **holds** (leaves unlanded, under Needs you, nothing that depends on it built) a change that
    touches a path in the base branch's `[autopilot] guards` (unset, its policy and review docs and
    its `[review] irreversible` and `sensitive` paths), one any agent says can only be built by
    breaking a contract or would be far simpler with one relaxed, one the approver asks to rethink,
    one with a reviewer's or the approver's default no later build made, or one the train or
    `land-check` won't take. A call you disagree with is fixed forward, by a revert or
    a new seed through `/sdlc:idea`, never mid-run.

    **What it runs toward.** One goal, which the yes approves with the bounds: a goal or milestone the
    last retrospective set in the direction doc, a register theme the open seeds point at, or one you
    state. The goal only narrows what the run takes, never the bounds, the guards or the holds. The
    planner groups the candidates by the risk each lowers for the goal, reads the code each points at,
    leaves one already fixed or wrong for you (never retiring it), orders the rest by the files they
    share, and says what waits and why.

### Call 12

Command:
    grep -n "^def _change" -A40 tests/factory_helpers.py | head -60; grep -n "FACTORY_ROOT" plugins/factory/scripts/*.py | head -30; grep -n '"cancel"\]' plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    88-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    89-    folder.mkdir(parents=True, exist_ok=True)
    90-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    91-    tail = EVIDENCE if role == "behaviour" else ""
    92-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    93-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    94-
    95-
    96-# What a builder report and a behaviour check end with: each command, its output's tail, its exit.
    97-EVIDENCE = "\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    plugins/factory/scripts/factory.py:6626:FACTORY_ROOT = Path(__file__).resolve().parents[1]
    plugins/factory/scripts/factory.py:6628:PROMPTS_DIR = FACTORY_ROOT / "prompts"
    plugins/factory/scripts/factory.py:6698:def sdlc_path(factory: Path = FACTORY_ROOT) -> tuple[Path | None, str | None]:
    1340:        state["cancel"] = True
    1398:    state["cancel"] = False
    1415:            if cancelled(main) and not state["cancel"]:
    1416:                state["cancel"] = True
    1418:                    run_step(main, list(TRAIN_COMMANDS["cancel"]), main)
    1419:            if not state["cancel"]:
    1429:            parked = bool(retries) and not state["cancel"] and not hard_stops(main, state)

### Call 13

Command:
    sed -n 1329,1342p plugins/factory/scripts/autopilot.py; grep -n "^import\|^from\|hashlib" plugins/factory/scripts/autopilot.py | head; grep -n "autopilot" tests/test_modules.py | head
Exit: 0
Output:
    27:from __future__ import annotations
    29:import json
    30:import os
    31:import re
    32:import subprocess
    33:import sys
    34:import time
    35:from collections.abc import Iterator
    36:from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
    37:from contextlib import contextmanager
    25:AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"
    138:# 216: autopilot's command, its run's named state, and its loop. `factory.py` keeps the lock and
    139:# what other modules read (`autopilot_running()`, `answer`, the agent's change-less tasks).
    141:    "cmd_autopilot",
    145:    "autopilot_lock",
    146:    "autopilot_config",
    202:        "autopilot",
    206:        id="autopilot",
    270:        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
    407:    assert factory.autopilot.factory.__dict__ is vars(factory)

### Call 14

Command:
    sed -n 130,215p tests/test_modules.py; sed -n 255,300p tests/test_modules.py
Exit: 0
Output:
    def test_close_push_and_the_lock_live_in_closing() -> None:
        """R1, by its own name."""
        test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)


    def test_close_is_a_sequence_of_named_steps() -> None:
        """172 R1, R2: `cmd_close` is a short run of named steps, with no step nested inside it, and
        no function in `closing.py` is long enough to make a review of it a long read."""
        functions = _functions(_tree(CLOSING_PY))
        close = functions["cmd_close"]
        nested = [n.name for n in ast.walk(close) if n is not close and isinstance(n, ast.FunctionDef)]
        assert not nested, f"cmd_close defines {nested}: make each a top-level step"
        body = close.body[1:] if ast.get_docstring(close) else close.body
        lines = body[-1].end_lineno - body[0].lineno + 1
        assert lines <= 40, f"cmd_close's body is {lines} lines, over 40"
        long = {
            name: node.end_lineno - node.lineno + 1
            for name, node in functions.items()

### Call 15

Command:
    sed -n 167,200p plugins/factory/scripts/autopilot.py; sed -n 560,592p tests/test_autopilot.py; tail -15 tests/test_autopilot.py
Exit: 0
Output:
        {"id": S3, "title": "Trim logs", "group": "ready", "label": "idea", "theme": None},
    ]
    HAPPY = ["build", "gate", "review", "approve", "done"]
    READY_DECISION = "DECISION: READY\n\nGood.\n\n- IMPACT: patch\n"
    OUT_LOCK = threading.Lock()


    def test_the_skill_quotes_the_preview_question() -> None:
        """R13: the question Step 2 quotes is `preview()`'s, its values as `<…>` marks, and Steps 1
        and 3 pass the goal."""
        marks = {"arg": "<goal.arg>", "title": "<goal.title>", "source": "<goal.source>"}
        asked = ap.preview_question(marks, {"usd": "<usd>", "hours": "<hours>"},
                                    {"debt": "<debt>", "risk": "<risk>"})  # fmt: skip
        text = SKILL.read_text(encoding="utf-8")
        quoted = re.findall(r"^> `(Run autopilot .+)`$", text, re.M)
        assert quoted == [asked], (quoted, asked)
        step1 = text.split("## Step 1")[1].split("## Step 2")[0]
        step3 = text.split("## Step 3")[1].split("## Out of scope")[0]
        assert "--goal" in step1 and "alternatives" in step1
        assert "--goal <goal.arg>" in step3

### Call 16

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 248. the code the run runs


    import hashlib  # noqa: E402

    RUNS_IT = "touches the code this run runs:"
    OWN_IN_THIS_REPO = [
        "scripts/", "templates/", "guide/", "hooks/", ".claude-plugin/",
        "plugins/factory/scripts/", "plugins/factory/agents/", "plugins/factory/prompts/",
        "plugins/factory/.claude-plugin/",
    ]  # fmt: skip


    @pytest.mark.portable
    def test_own_paths_are_the_running_plugins_dirs_inside_main() -> None:
        """248 R1: read in place from this repo, the running code is the sdlc root's and the factory
        root's own directories, each one there, and nothing a step never executes."""
        found = ap.own_paths(ROOT)
        assert found == OWN_IN_THIS_REPO, found
        assert all((ROOT / p).is_dir() for p in found), found
        assert not {"skills/", "docs/", "tests/", "plugins/factory/skills/"} & set(found)


    @pytest.mark.portable
    def test_own_paths_are_none_for_a_plugin_read_from_outside(tmp_path) -> None:
        """248 R1: a main checkout the plugin isn't read from, as a host on the marketplace cache."""
        assert ap.own_paths(tmp_path) == []


    def _own_root(root: Path, monkeypatch) -> Path:
        """`plugins/factory/` inside `root`'s checkout, with a `factory.py`, as the running factory."""
        own = root / "plugins" / "factory"
        (own / "scripts").mkdir(parents=True, exist_ok=True)
        (own / "scripts" / "factory.py").write_text("# the factory\n", encoding="utf-8")
        (own / "README.md").write_text("# the factory\n", encoding="utf-8")
        monkeypatch.setattr(factory, "FACTORY_ROOT", own)
        return own


    @pytest.mark.parametrize("edit, held", [("plugins/factory/scripts/factory.py", True),
                                            ("plugins/factory/README.md", False)])  # fmt: skip
    def _a_change_editing(tmp_path, monkeypatch, edit: str) -> list[str]:
        root = _change(tmp_path)
        _git(root, "checkout", "-q", "main")
        _own_root(root, monkeypatch)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the factory")
        _git(root, "checkout", "-q", NAME)
        _git(root, "merge", "-q", "main")
        (root / edit).write_text("# changed\n", encoding="utf-8")
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        folder = root / ".sdlc" / "work" / NAME
        return ap.hold_causes(root, root, folder, {"guards": []})


    def test_a_change_to_the_running_code_is_held_whatever_the_guards(tmp_path, monkeypatch) -> None:
        """248 R2: `guards = []` and still held, the cause naming the path and saying why."""
        causes = _a_change_editing(tmp_path, monkeypatch, "plugins/factory/scripts/factory.py")
        mine = [c for c in causes if c.startswith(RUNS_IT)]
        assert len(mine) == 1 and "plugins/factory/scripts/factory.py" in mine[0], causes
        assert "whatever guards says" in mine[0], mine


    def test_a_change_outside_the_running_code_is_not_held_for_it(tmp_path, monkeypatch) -> None:
        """248 R2: the factory's README is no code a step runs."""
        causes = _a_change_editing(tmp_path, monkeypatch, "plugins/factory/README.md")
        assert not [c for c in causes if c.startswith(RUNS_IT)], causes


    def _own_repo(tmp_path: Path, monkeypatch, toml: str = ENABLED) -> tuple[Path, Path]:
        root = _repo(tmp_path, toml)
        own = _own_root(root, monkeypatch)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the factory")
        return root, own


    def test_a_run_never_lands_the_code_it_runs(tmp_path, capsys, monkeypatch) -> None:
        """248 R3: with `guards = []`, a change editing the running `factory.py` is held, never named
        to `land-check` or `train --begin`, and main's `factory.py` is what it was at `--begin`."""
        root, own = _own_repo(tmp_path, monkeypatch, ENABLED + "guards = []\n")
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]

        def edit(argv, cwd):
            (cwd / "plugins" / "factory" / "scripts" / "factory.py").write_text("# mine\n", "utf-8")

        steps.hooks["carry"] = edit
        before = (own / "scripts" / "factory.py").read_bytes()
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        name, mine, _ = _only(root)
        assert mine["place"] == "held", mine
        assert f"{RUNS_IT} plugins/factory/scripts/factory.py" in mine["why"], mine["why"]
        num = name.split("-")[0]
        landing = steps.ran("land-check") + steps.ran("train", "--begin")
        assert not [a for _, a in landing if num in a], landing
        assert (own / "scripts" / "factory.py").read_bytes() == before
        assert not out["landed"], out


    def test_begin_fixes_the_running_codes_digests(tmp_path, capsys, monkeypatch) -> None:
        """248 R4: `--begin` keeps a sha256 of every file of the running code, both plugins', keyed
        by POSIX paths, and writes nothing in a tree."""
        root = _repo(tmp_path)
        Steps(root, monkeypatch, {}, [[]])
        _begin(root, capsys)
        code = ap.read_state(root)["code"]
        script = factory.FACTORY_SCRIPT.read_bytes()
        assert code["factory/scripts/factory.py"] == hashlib.sha256(script).hexdigest()
        assert "sdlc/scripts/sdlc.py" in code and "factory/agents/builder.md" in code, sorted(code)
        assert "sdlc/templates/intent.md" in code and "factory/.claude-plugin/plugin.json" in code
        assert not [k for k in code if "\\" in k or "__pycache__" in k], sorted(code)
        assert not [k for k in code if k.startswith(("sdlc/skills/", "sdlc/docs/", "sdlc/tests/"))]
        assert _git(root, "status", "--porcelain") == "", "nothing in a tree"


    def test_a_run_ends_when_its_code_changes_under_it(tmp_path, capsys, monkeypatch) -> None:
        """248 R5: a file of the running code edited while a step runs: the step ends, nothing more
        starts, and the run ends naming the file, in `--summary` and `summary.md`."""
        root, own = _own_repo(tmp_path, monkeypatch)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        steps.hooks["gate"] = lambda argv, cwd: (own / "scripts" / "factory.py").write_text(
            "# landed by hand\n", encoding="utf-8"
        )
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        why = "the plugin's own code changed under the run: factory/scripts/factory.py"
        assert code == 0 and out["reason"] == why, out
        gate = next(i for i, (_, a) in enumerate(steps.log) if a[0] == "gate")
        assert len(steps.log) == gate + 1, steps.log[gate:]
        assert not out["landed"], out
        code, said = _run(capsys, ap.cmd_autopilot, root, "summary")
        assert said["reason"] == why, said
        assert why in (root / out["summary"]).read_text(encoding="utf-8")
        code, out = _loop(root, capsys)
        assert out["reason"] == why and len(steps.log) == gate + 1, "a resumed run starts nothing"


    def test_a_run_begun_without_digests_runs_as_before(tmp_path, capsys, monkeypatch) -> None:
        """248 R6: a state with no `code`, as one begun before 248, is never checked against it."""
        root, own = _own_repo(tmp_path, monkeypatch)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        _begin(root, capsys)
        state = ap.read_state(root)
        del state["code"]
        ap.write_state(root, state)
        assert ap.code_changed(state) == []
        (own / "scripts" / "factory.py").write_text("# changed\n", encoding="utf-8")
        code, out = _loop(root, capsys)
        assert code == 0 and out["landed"], out
        assert "code changed" not in out["reason"], out


    def test_preview_names_the_code_the_run_never_lands(
        tmp_path, capsys, fake_sdlc, no_env, monkeypatch
    ) -> None:
        """248 R8: one *Budgets* line: the plugin read from outside, or the paths held whatever
        `guards` says, ending the run if they change under it."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
        budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
        assert "read from outside this repo" in budgets, budgets
        _own_root(root, monkeypatch)
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
        budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
        assert "plugins/factory/scripts/, plugins/factory/agents/" in budgets, budgets
        assert "whatever guards says" in budgets and "the run ends if" in budgets, budgets


    README = ROOT / "plugins" / "factory" / "README.md"


    def test_the_docs_hold_the_running_code_whatever_the_guards() -> None:
        """248 R9: the README and the skill say the running code is held whatever `guards` holds, and
        the guards' parenthesis no longer claims to be what keeps it from landing unseen."""
        for path in (README, SKILL):
            assert "whatever `guards`" in " ".join(path.read_text(encoding="utf-8").split()), path
        flat = " ".join(README.read_text(encoding="utf-8").split())
        assert "the code that runs the rest of the run is never landed unseen" not in flat
    EOF
    grep -n "^SKILL" tests/test_autopilot.py
Exit: 0
Output:
    2179:SKILL = ROOT / "plugins" / "factory" / "skills" / "autopilot" / "SKILL.md"

### Call 17

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py -k "own_paths or running_code or code_it_runs or digests or code_changes or without_digests or never_lands or whatever_the_guards" 2>&1 | tail -15
Exit: 0
Output:
                ^^^^^^^^^^^^^
    E       KeyError: 'code'

    tests/test_autopilot.py:2342: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_own_paths_are_the_running_plugins_dirs_inside_main
    FAILED tests/test_autopilot.py::test_own_paths_are_none_for_a_plugin_read_from_outside
    FAILED tests/test_autopilot.py::test_a_change_to_the_running_code_is_held_whatever_the_guards
    FAILED tests/test_autopilot.py::test_preview_names_the_code_the_run_never_lands
    FAILED tests/test_autopilot.py::test_the_docs_hold_the_running_code_whatever_the_guards
    FAILED tests/test_autopilot.py::test_a_run_never_lands_the_code_it_runs - Ass...
    FAILED tests/test_autopilot.py::test_a_run_ends_when_its_code_changes_under_it
    FAILED tests/test_autopilot.py::test_begin_fixes_the_running_codes_digests - ...
    FAILED tests/test_autopilot.py::test_a_run_begun_without_digests_runs_as_before
    9 failed, 1 passed in 5.86s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()

    def sub(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)

    sub("import json\nimport os\n", "import hashlib\nimport json\nimport os\n")

    sub('''def _default_guards(root: Path) -> list[str]:
        """The base branch's policy and review docs, as `sdlc.py config` resolves them, and its
        `[review] irreversible` and `[review] sensitive` paths: what autopilot never lands a change
        touching. Sensitive paths are where a weakening is exploitable, and may be the code that runs
        the rest of the run (D8)."""''',
    '''def _default_guards(root: Path) -> list[str]:
        """The base branch's policy and review docs, as `sdlc.py config` resolves them, and its
        `[review] irreversible` and `[review] sensitive` paths: what autopilot never lands a change
        touching. Sensitive paths are where a weakening is exploitable (D8). The code that runs the
        rest of the run is held whatever `guards` says (`own_paths()`, 248), never by this list."""''')

    sub('''# ---------------------------------------------------------------- the steps
    ''', '''# ---------------------------------------------------------------- the code the run runs (248)


    # The directories of each plugin's root that a step executes or reads as code: `sdlc`'s scripts,
    # the templates `new` scaffolds from, the guides an unset doc resolves to, its hook and manifests;
    # the factory's scripts, agent definitions, prompts and manifests. Never skills, docs or tests,
    # which no step of a run executes.
    SDLC_OWN = ("scripts/", "templates/", "guide/", "hooks/", ".claude-plugin/")
    FACTORY_OWN = ("scripts/", "agents/", "prompts/", ".claude-plugin/")
    CODE_CHANGED = "the plugin's own code changed under the run"


    def _code_roots(in_place: bool) -> list[tuple[str, Path, tuple[str, ...]]]:
        """Each running plugin's root with its own directories, `sdlc`'s first: with `in_place`, its
        root only where the factory is read from `plugins/factory/` inside it, else wherever
        `sdlc_path()` finds the `sdlc` this factory runs."""
        own = Path(factory.FACTORY_ROOT)
        if in_place:
            home = own.parents[1] if (own.parents[1] / "scripts" / "sdlc.py").is_file() else None
        else:
            path, _ = factory.sdlc_path(own)
            home = path.parents[1] if path else None
        return [*([("sdlc", home, SDLC_OWN)] if home else []), ("factory", own, FACTORY_OWN)]


    def own_paths(main: Path) -> list[str]:
        """The running plugins' own directories as repo paths, each ending in `/` so `risk_paths()`
        reads it as everything under it: only for a root that lies inside the main checkout, so `[]`
        for a plugin read from the marketplace cache, which no landing touches (R1)."""
        home = main.resolve()
        found = []
        for _, root, dirs in _code_roots(True):
            try:
                rel = root.resolve().relative_to(home).as_posix()
            except ValueError:
                continue
            found += [d if rel == "." else f"{rel}/{d}" for d in dirs]
        return found


    def code_digests() -> dict[str, str]:
        """A sha256 of every file under the running plugins' own directories, wherever they are read
        from, keyed `sdlc/<path>` and `factory/<path>` in POSIX (R4). Bytecode Python writes beside a
        script it loads is no source and is skipped; a file that can't be read is left out, so it
        reads as changed."""
        found = {}
        for key, root, dirs in _code_roots(False):
            for d in dirs:
                for path in sorted((root / d).rglob("*")):
                    rel = path.relative_to(root)
                    if "__pycache__" in rel.parts or path.suffix == ".pyc" or not path.is_file():
                        continue
                    try:
                        found[f"{key}/{rel.as_posix()}"] = hashlib.sha256(path.read_bytes()).hexdigest()
                    except OSError:
                        continue
        return found


    def code_changed(state: dict) -> list[str]:
        """The files of the running code whose digest differs from `--begin`'s, appeared or went;
        `[]` for a run begun with none, which is never checked (R6)."""
        was = state.get("code")
        if not isinstance(was, dict):
            return []
        now = code_digests()
        return sorted(k for k in {*was, *now} if was.get(k) != now.get(k))


    # ---------------------------------------------------------------- the steps
    ''')

    sub('''def hold_causes(main: Path, tree: Path, folder: Path, mine: dict) -> list[str]:
        """Why a change with its decision in is held (R19, R21): a path in the base branch's
        `[autopilot] guards`, a''', '''def hold_causes(main: Path, tree: Path, folder: Path, mine: dict) -> list[str]:
        """Why a change with its decision in is held (R19, R21): a path in the base branch's
        `[autopilot] guards`, a path of the code the run runs (`own_paths()`, 248), whatever `guards`
        says, a''')

    sub('''    base = factory._base(tree)
        touched = factory.risk_paths(factory._changed_paths(tree, base), mine["guards"]) if base else []
        if touched:
            causes.append(f"touches guarded paths: {', '.join(touched[:5])}")
    ''', '''    base = factory._base(tree)
        changed = factory._changed_paths(tree, base) if base else []
        touched = factory.risk_paths(changed, mine["guards"])
        if touched:
            causes.append(f"touches guarded paths: {', '.join(touched[:5])}")
        if runs := factory.risk_paths(changed, own_paths(main)):
            causes.append(f"touches the code this run runs: {', '.join(runs[:5])} (held whatever "
                          "guards says: a run never lands the code it runs)")  # fmt: skip
    ''')

    sub('''            write_state(main, state)
                if cancelled(main) and not state["cancel"]:
                    state["cancel"] = True
    ''', '''            write_state(main, state)
                if not state.get("code_changed") and (moved := code_changed(state)):
                    state["code_changed"] = moved
                if (cancelled(main) or state.get("code_changed")) and not state["cancel"]:
                    state["cancel"] = True
    ''')

    sub('''def end_reason(state: dict) -> str:
        if state.get("cancel"):''', '''def end_reason(state: dict) -> str:
        if moved := state.get("code_changed"):
            return f"{CODE_CHANGED}: {', '.join(moved[:5])}"
        if state.get("cancel"):''')

    sub('''    state.pop("ended", None)
        state["cancel"] = False
    ''', '''    state.pop("ended", None)
        state.pop("code_changed", None)  # read again: the code as it is now, against `--begin`'s
        state["cancel"] = False
    ''')

    sub('''        f"for a nearly ready change; land.batch {land['batch']}",
    ''', '''        f"for a nearly ready change; land.batch {land['batch']}",
            own_line(main),
    ''')

    sub('''def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:''',
    '''def own_line(main: Path) -> str:
        """`shown`'s line on the code the run runs (248 R8)."""
        own = own_paths(main)
        if not own:
            return "- the plugin is read from outside this repo: no landing changes the code it runs"
        return (f"- the code this run runs ({', '.join(own)}) is held whatever guards says, and the "
                "run ends if it changes under it")  # fmt: skip


    def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:''')

    sub('''        state = {"id": now.strftime(ID_FORMAT), "started": _stamp(now), "bounds": bounds,
                     "config": cfg, "goal": fixed, "register": {"start": register_ids(main)},
                     "waves": [], "plans": [], "seeds": {}, "changes": {}, "calls": []}  # fmt: skip''',
    '''        # The running code's digests (248 R4): the loop ends the run once they differ (R5).
            state = {"id": now.strftime(ID_FORMAT), "started": _stamp(now), "bounds": bounds,
                     "config": cfg, "goal": fixed, "register": {"start": register_ids(main)},
                     "code": code_digests(), "waves": [], "plans": [], "seeds": {}, "changes": {},
                     "calls": []}  # fmt: skip''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py -k "own_paths or running_code or code_it_runs or digests or code_changes or without_digests or never_lands or whatever_the_guards" 2>&1 | tail -30
Exit: 0
Output:
    [gw0] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code/.venv/bin/python

        def test_the_docs_hold_the_running_code_whatever_the_guards() -> None:
            """248 R9: the README and the skill say the running code is held whatever `guards` holds, and
            the guards' parenthesis no longer claims to be what keeps it from landing unseen."""
            for path in (README, SKILL):
    >           assert "whatever `guards`" in " ".join(path.read_text(encoding="utf-8").split()), path
    E           AssertionError: PosixPath('<path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code/plugins/factory/README.md')
    E           assert 'whatever `guards`' in '# sdlc-factory — agents for the change loop, optional A companion to the `sdlc` plugin. `sdlc` on its own is **manual...s the idea behind zazencodes\' "Software Factory for Claude Code"; no text of
    E            +  where '# sdlc-factory — agents for the change loop, optional A companion to the `sdlc` plugin. `sdlc` on its own is **manual...s the idea behind zazencodes\' "Software Factory for Claude Code"; no text of it is used, since i
    E            +    where <built-in method join of str object at 0x1023bac88> = ' '.join
    E            +    and   ['#', 'sdlc-factory', '—', 'agents', 'for', 'the', ...] = <built-in method split of str object at 0x724914000>()
    E            +      where <built-in method split of str object at 0x724914000> = '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\
    E            +        where '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it is used, sin
    E            +          where read_text = PosixPath('<path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code/plugins/factory/README.md').read_text

    tests/test_autopilot.py:2375: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_the_docs_hold_the_running_code_whatever_the_guards
    1 failed, 9 passed in 5.66s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path

    def edit(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old)
        p.write_text(s.replace(old, new))

    edit("plugins/factory/README.md",
    """**What it holds**, unlanded, with nothing that depends on it built: a change touching a path in
    `guards` (unset, the policy and review docs, `[review] irreversible` and `[review] sensitive`, so
    the code that runs the rest of the run is never landed unseen); one any agent's reply says can only""",
    """**What it holds**, unlanded, with nothing that depends on it built: a change touching the code
    the run runs, whatever `guards` says, where the plugin is read in place from the repo it lands
    into (`sdlc`'s `scripts/`, `templates/`, `guide/`, `hooks/` and `.claude-plugin/`, the factory's
    `scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so the code that runs the rest of the run
    is never landed unseen; a change touching a path in `guards` (unset, the policy and review docs,
    `[review] irreversible` and `[review] sensitive`); one any agent's reply says can only""")

    edit("plugins/factory/README.md",
    """spent, no agent session starts at all. The run ends then,""",
    """spent, no agent session starts at all. `--begin` keeps a digest of every file of the code the
    run runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once
    one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    The run ends then,""")

    edit("plugins/factory/skills/autopilot/SKILL.md",
    """**holds** (leaves unlanded, under Needs you, nothing that depends on it built) a change that
    touches a path in the base branch's `[autopilot] guards` (unset, its policy and review docs and
    its `[review] irreversible` and `sensitive` paths), one""",
    """**holds** (leaves unlanded, under Needs you, nothing that depends on it built) a change that
    touches the plugin's own code the run runs, whatever `guards` says, where the plugin is read in
    place from this repo (and it ends the run if that code changes under it), one that touches a path
    in the base branch's `[autopilot] guards` (unset, its policy and review docs and its `[review]
    irreversible` and `sensitive` paths), one""")

    edit("AGENTS.md",
    """(`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
    and `sensitive`) or a reply's `- CONTRACT:`/`- RELAX:` line,""",
    """(`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
    and `sensitive`), the running plugin's own code whatever `guards` says (`own_paths()`), or a
    reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes under it
    (`code_changed()`, against digests `--begin` keeps in its state),""")

    edit("tests/test_autopilot.py",
    '''    and its `[review] sensitive`, so autopilot never lands a change to the code that runs it; the
        change's own `[review]` adds nothing."""''',
    '''    and its `[review] sensitive`; the change's own `[review]` adds nothing. The code that runs
        the run is held whatever `guards` says (248), never by this list."""''')
    EOF
    grep -n "guards = \[" plugins/factory/README.md
Exit: 0
Output:
    553:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the

### Call 20

Command:
    grep -n -B3 -A6 "own_paths()" AGENTS.md
Exit: 0
Output:
    345-(`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    346-change, moves a requirement, runs cases, or runs a check the read-only list refuses, and it holds
    347-(`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
    348:and `sensitive`), the running plugin's own code whatever `guards` says (`own_paths()`), or a
    349-reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes under it
    350-(`code_changed()`, against digests `--begin` keeps in its state), and takes a seed with an `Issue:`
    351-line only when `--seeds` names it, opened with its `closes:`. Its budgets, its limits
    352-and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
    353-`new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    354-`verdicts` decides from the rounds alone and reads no state file but `runs/mended` and the vouched

### Call 21

Command:
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 22

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_modules.py tests/test_windows.py tests/test_skills.py 2>&1 | tail -8
Exit: 0
Output:
    E           in/`), so the code that runs the rest of the run is never landed unseen; a change touching a path in `guards` (unset, the policy and review docs, `[review] irreversible` and `[review] sensitive`); one any agent's reply says can
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show

    tests/test_autopilot.py:2377: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_the_docs_hold_the_running_code_whatever_the_guards
    1 failed, 766 passed in 36.58s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); s = p.read_text()
    old = """`scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so the code that runs the rest of the run
    is never landed unseen; a change"""
    assert s.count(old) == 1
    s = s.replace(old, """`scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so no run lands, unseen, the code its
    later steps would run; a change""")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_docs_hold_the_running_code_whatever_the_guards tests/test_autopilot.py::test_the_skill_quotes_the_preview_question tests/test_autopilot.py::test_default_guards_hold_the_sensitive_paths 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.22s

### Call 24

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 248 2>&1 | tail -25
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/248-autopilot-runs-its-own-code/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 25

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 248 > /tmp/248-check.log 2>&1; echo "exit $?"; grep -E "passed|failed|error" /tmp/248-check.log | head
Exit: 0
Output:
    exit 0
    All checks passed!
    4374 passed, 30 skipped in 314.18s (0:05:14)
    ✔ Validation passed
    ✔ Validation passed

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_modules.py tests/test_windows.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 56%]
    ........................................................................ [ 65%]
    ........................................................................ [ 75%]
    ........................................................................ [ 84%]
    ........................................................................ [ 93%]
    ...............................................                          [100%]
    767 passed in 32.24s

### Call 27

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/skills/autopilot/SKILL.md
     M tests/test_autopilot.py
    ?? .sdlc/work/248-autopilot-runs-its-own-code/

## Run 2

Session: bf3b0948-1451-4d6b-9c28-6816926cb8d5
Task: mend

### Call 1

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 2

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

