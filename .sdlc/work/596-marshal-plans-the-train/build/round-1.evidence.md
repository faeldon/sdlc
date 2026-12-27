# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b19f06f9-6fc4-4f8f-9d0e-76e61d009912
Task: build

### Call 1

Command:
    ls .sdlc/work/596-marshal-plans-the-train/ && cat .sdlc/work/596-marshal-plans-the-train/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    Fixed rules can't see the failures that span changes:

    - A's patch breaks B, and B's patch breaks A, round after round.
    - A resolution is patched again and conflicts the same way.
    - A large or risky change sits low in the stack, so a red tip blames whatever stacked after it.

    Today the train either goes round such a loop until a per-change limit stops it, or stops for the
    person on the first failure a rule doesn't cover. Neither is the call the person would make:
    usually, land the rest and put back the one that can't land.

    - **Moves O6:** a landing the person approved finishes on their terms, with the cross-change calls
      made by a judge whose every ruling is recorded and checked, not by a loop limit.
    - **Moves O3:** fewer landings stop for the person on a call the records already answer.

    ## Outcome

    - A new read-only agent role, `marshal`, with its own `plugins/factory/agents/marshal.md` and its
      own model in `[models]`. It never edits, commits or runs a step.
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/596-marshal-plans-the-train/intent.md; echo =====; cat .sdlc/work/596-marshal-plans-the-train/plan.md; ls -R .sdlc/work/596-marshal-plans-the-train/runs | head
Exit: 0
Output:
    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    cat .sdlc/work/596-marshal-plans-the-train/spec.md
Exit: 0
Output:
    **The role**

    1. **The role and its model.** `marshal` is a factory role. It has its own
       `plugins/factory/agents/marshal.md`, whose tools are exactly `Read, Grep, Glob`, and it is in
       `ROLES`. `FIXED_MODELS` gives it `opus`, and the base branch's `[models] marshal` overrides that.
       `test_agents_have_their_tools_and_nothing_more` (existing; `AGENT_TOOLS` gains `marshal`) fails
       on any other tool. `test_the_marshal_runs_on_opus_unless_models_says` (`tests/test_train.py`)
       fails if the default is lost or the override is ignored.
    2. **Its goal.** `agents/marshal.md` states the goal and the limits:
       - Land every change the yes covers that can land on its terms. Put back, with why, what can't.
         Stop for the person when the call is theirs. Never land the batch at any cost.
       - It never edits, commits or runs a step: it returns a ruling, and the script checks it and acts
         on it.

       Check: the `checks.md` section `marshal-goal`.
    3. **A fresh, vouched session.** `factory.py agent <NNN> --task marshal` runs the marshal in a
       fresh session every time (`--session-id`, never `--resume`).
       - It is refused, writing nothing, in four cases: no train is under way; the train's state names
    ...
    </persisted-output>

### Call 4

Command:
    wc -l plugins/factory/scripts/*.py scripts/run_records.py scripts/retro.py tests/test_train*.py tests/test_patch_round.py tests/train_driver.py tests/conftest.py tests/test_land.py; ls plugins/factory/agents plugins/factory/prompts; cat .sdlc/work/596-marshal-plans-the-train/runs/held.md; ls .sdlc/work/596-marshal-plans-the-train/; cat .sdlc/work/596-marshal-plans-the-train/decisions.md 2>/dev/null
Exit: 1
Output:
    land-review.md
    mend.md
    orienting.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    HELD: 581, 585, 590, 594, 607
    SINCE: 2026-12-26T09:23:17Z
    APPROVES: build
    RUN: 58cdb9303da8e172efd5759b66c2e90b0bb8c202281c193b2afcd9288fbcaff9
    RELEASED: 2026-12-26T12:13:38Z
    intent.md
    plan.md
    runs
    spec.md

### Call 5

Command:
    grep -n "^def \|^[A-Z_]* = \|^class " plugins/factory/scripts/train.py
Exit: 0
Output:
    2135:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    2168:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    2246:def _clearance_now(main: Path, reading: dict) -> dict:
    2258:def deploy_said(deploy: dict) -> str:
    2279:def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    2307:def _wait_stop(name: str, out: dict) -> dict:
    2323:def _run_end(
    2372:def _met_lock(result: dict) -> bool:
    2382:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    2404:def _run_loop(main: Path) -> int:
    2412:def _run_steps(main: Path) -> int:
    2516:def _settle_counter(root: Path) -> None:
    2530:def _rebase_settling(
    2554:LAND_RESOLUTION = Path("runs") / "land-resolution"
    2559:REPLAYED = "replayed"
    2563:SYMLINK_MODE = "120000"
    2566:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    2580:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    2600:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    2642:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:

### Call 6

Command:
    grep -n "train-resolve\|^ROLES\|^FIXED_MODELS\|^TASKS\b\|^TASK_ROLE\|^TASK_PURPOSE\|^TASK_PROMPTS\|^PROMPT_PARTS\|^RECORD_GLOBS\|^def _land_task\|^def cmd_agent\|^def _vouch\|^def vouched\|^def open_instructions\|^def _agent_slot\|^def _prompt_file\|^def _run_agent\|^AGENT_\|^def _model_for\|^def model_for\|land-checks" plugins/factory/scripts/factory.py | head -80
Exit: 0
Stages: 0 0
Output:
    9124:def _prompt_file(name: str) -> dict[str, str] | str:
    9557:AGENT_HOLD: dict = {"weight": 0}
    10427:    approver's `DECISION:` line (its `CHECKS:` line for `land-checks`), the arbiter's `- KEPT:`
    10437:            map(CHECKS_RE.match if task == "land-checks" else run_records.DECISION_RE.match, lines)
    11119:def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    11122:    fresh session of its own (`train-resolve`), told every change in the train, its spec and its
    11152:    if task == "train-resolve":
    11171:            this = " " + prompt_part("train-resolve", "this") if name == folder.name else ""
    11174:                    "train-resolve",
    11185:            "train-resolve", "main", count=len(listed), base=base, change=folder.name,
    11191:                "train-resolve", "deleted", path=each["path"], side=each["side"],
    11200:    if task == "land-checks":
    11205:            return f"no train under way names {folder.name}: land-checks judges a train's change"
    11216:            "land-checks", "main", approved=listed(cleared["approved"]),
    11363:def cmd_agent(
    11388:    if task == "train-resolve" and role not in (None, "resolver"):
    11389:        why = f"train-resolve runs the resolver, never the {role}: drop --role, or pass resolver"
    11391:    if task == "land-checks" and role not in (None, "approver"):
    11392:        why = f"land-checks runs the approver, never the {role}: drop --role, or pass approver"
    11478:    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None

### Call 7

Command:
    sed -n 300,430p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The approver's answer on a `checks.md` changed since the person's yes (`--task land-checks`).
    CHECKS_RE = re.compile(r"^CHECKS: (HARMLESS|ESCALATE)\s*$")
    # A problem in code the change didn't touch: filed for later, never reworked.
    PREEXISTING_RE = re.compile(r"^\s*- PREEXISTING:\s*(.+?)\s*$")
    # A reviewer's nit, under its `## Notes`: recorded in findings.md, never verified or reworked.
    # (`NIT_RE` is the register's `[nit]` heading.)
    FINDING_NIT_RE = re.compile(r"^\s*- NIT:\s*(.+?)\s*$")
    # A nit's weights, which its reviewer writes at its end by the process doc's rubric: `{<theme>
    # <cost> <value>}`, one word each. Read off the nit's text; a nit without them, or with a word the
    # rubric doesn't have, keeps its text whole and is never weighed. `NIT_COSTS` and `NIT_VALUES` are
    # what a filed `[nit]` may hold, copies of `sdlc.py`'s, pinned by a test: `L` cost is an idea and
    # `high` value is never a nit, so neither is filed.
    NIT_WEIGHT_RE = re.compile(r"^(.*?)\s*\{([a-z][a-z0-9-]*)\s+(S|M|L)\s+(high|med|low)\}$")
    NIT_COSTS = ("S", "M")
    NIT_VALUES = ("med", "low")
    # The pass a finding opens with, `[context] docs/a.md:3: …`: one of the four `sdlc.py` counts
    # (`FINDING_PASSES`). Without one, or with another word, its role's pass (`ROLE_PASS`, else
    # correctness), and an unknown tag stays in the text.
    PASSES = ("correctness", "contract", "cost", "context")
    PASS_TAG_RE = re.compile(r"^\[([a-z]+)\]\s*(.*)$")

### Call 8

Command:
    sed -n 8920,9140p plugins/factory/scripts/factory.py
Exit: 0
Output:
    PART_RE = re.compile(r"^## ([a-z][a-z0-9-]*)$")


    def _prompt_file(name: str) -> dict[str, str] | str:
        """Prompt file `name`'s parts, each its lines under its `## <part>` heading with the blank
        lines around them dropped; or why it can't be sent: missing, a part missing or extra, a stray
        `$`, or a placeholder the script doesn't fill or a fill the part doesn't name
        (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
        text mode reads a CRLF checkout as LF."""
        shown = f"prompts/{name}.md"
        declared = PROMPT_PARTS[name]
        try:
            text = (PROMPTS_DIR / f"{name}.md").read_text(encoding="utf-8")
        except OSError:
            return f"{shown} is missing from the factory plugin: reinstall sdlc-factory"
        found: dict[str, list[str]] = {}
        key = None
        for line in text.splitlines():
            if m := PART_RE.match(line):
                key = m.group(1)

### Call 9

Command:
    sed -n 11100,11620p plugins/factory/scripts/factory.py
Exit: 0
Output:
            try:
                record_closes(root, folder)
                record_filed_issue(root, folder)
            except OSError as e:
                return emit(
                    {"refusals": [f"couldn't record the intent's closes: in the ledger: {e}"]}, 1
                )
            # What a new session starts with, before it runs (454 R5): the last check that can refuse.
            if not resumed:
                row = {"session": session, "role": role, "model": model, "effort": effort,
                       "model_from": model_from}  # fmt: skip
                # A row the ledger can't take is left out: its resume then runs as one with no
                # row, on `model_for()`'s model and no effort (R5), never a stop.
                with suppress(OSError):
                    record_session_start(root, folder, row)
            # A reask's session is never the role's to resume (264 R5): its next step resumes the one
            # that did the work.
            if not resumed and task not in (REASK, "land-reask"):
                sessions.parent.mkdir(parents=True, exist_ok=True)
                with sessions.open("a", encoding="utf-8", newline="\n") as f:

### Call 10

Command:
    sed -n 11620,11800p plugins/factory/scripts/factory.py; grep -n "^def _task\b\|^def _task(" plugins/factory/scripts/factory.py
Exit: 0
Output:
        if ENTRY_ID_RE.match(args.id):
            # A seed has no change yet: only its spec-writer runs before the yes (261 R3).
            if args.task != "spec":
                raise UsageError(f"{args.id} is a seed, not a change: only --task spec takes one")
            return cmd_seed_spec(root, args.id, args.revise, args.recheck)
        return cmd_agent(root, args.id, args.task, args.role, args.decision, args.revise, args.recheck)


    def policy_doc(root: Path) -> str:
        """The policy doc's path as `sdlc.py config` resolves it, for the prompt's autopilot part."""
        _, cfg, _ = _sdlc(["config"], root)
        doc = ((cfg or {}).get("docs") or {}).get("policy")
        return str(doc["path"]) if isinstance(doc, dict) and doc.get("path") else "the policy doc"


    def autopilot_part(task: str, policy: str) -> str:
        """The autopilot part of `task`'s prompt (R20), sent only in autopilot's run: the
        `- CONTRACT:` and `- RELAX:` lines it asks for, naming the policy doc."""
        return prompt_part(task, "autopilot", policy=policy)
    10652:def _task(

### Call 11

Command:
    sed -n 5600,5740p plugins/factory/scripts/factory.py; sed -n 10652,10700p plugins/factory/scripts/factory.py; grep -n "^def holds\|^def agent_name\|^EDITS_ROLES\|^def read_train\|^def started_as\|^def purpose_of" plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _task_prompt(
        root: Path,
        folder: Path,
        state: dict,
        task: str,
        role: str,
        decided: str | None,
        revise: str | None = None,
        recheck: bool = False,
    ) -> tuple[str, Path | None, bool] | str:
        rel = folder.relative_to(root).as_posix()
        head = prompt_part("common", "head", rel=rel, root=root) + " "
        step = TASK_STEP.get(task)
    5773:EDITS_ROLES = ("builder", "resolver")
    6285:def started_as(
    9394:def agent_name(role: str) -> str:
    10425:def holds(role: str, reply: str, task: str | None = None) -> bool:
    10495:def purpose_of(
    12677:def read_train(root: Path) -> dict | None:

### Call 12

Command:
    cat tests/train_driver.py; grep -n "FAKE_CLAUDE" -A60 tests/conftest.py | head -150
Exit: 0
Stages: 0 0
Output:
    794-    print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    795-sys.exit(code)
    796-"""
    797-
    798-
    799-@pytest.fixture
    800-def claude(tmp_path: Path, monkeypatch):
    801-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    802-    bin_dir = tmp_path / "claude-bin"
    803-    bin_dir.mkdir()
    804:    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    805-    (bin_dir / "claude").chmod(0o755)
    806-    log = tmp_path / "claude.jsonl"
    807-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    808:    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    809:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    810:    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    811:    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    812:    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    813-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 13

Command:
    git log --oneline -8 && grep -n "^def \|^from\|^import\|^[A-Z_]* = " tests/test_train.py | head -120
Exit: 0
Stages: 0 0
Output:
    1804:def _red_while(flag: Path) -> str:
    1810:def _no_resolver(tree: Path, files: list[str]) -> None:
    1816:def test_a_review_ejection_drops_its_resolution(tmp_path, capsys) -> None:
    1834:def test_a_stopped_train_keeps_its_resolution(tmp_path, capsys) -> None:
    1847:def test_a_gate_ejected_resolution_is_replayed_on_the_next_stack(tmp_path, capsys) -> None:
    1890:def test_a_resolution_whose_side_changed_is_not_replayed(tmp_path, capsys) -> None:
    1909:def test_conflict_stages_keep_each_sides_mode(tmp_path, capsys) -> None:
    1922:def test_a_replay_never_writes_through_a_symlink(tmp_path, capsys, monkeypatch, how) -> None:
    1959:def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:
    1977:def test_a_train_conflict_goes_to_the_resolver_with_every_change(tmp_path, capsys, monkeypatch):
    2047:def test_a_train_conflict_in_a_non_ascii_path_resolves(tmp_path, capsys) -> None:
    2070:def test_train_resolve_runs_no_role_but_the_resolver(tmp_path, capsys, monkeypatch) -> None:
    2089:def test_a_stack_conflicting_on_last_id_too_resolves(tmp_path, capsys) -> None:
    2115:def test_a_resolution_outside_its_files_is_refused(tmp_path, capsys) -> None:
    2152:def _failed(root: Path, name: str) -> str | None:
    2156:def _outside_folder(tree: Path) -> list[str]:
    2165:def test_a_sed_backup_is_named_and_a_resolution_that_then_finishes_goes_on(tmp_path, capsys):
    2202:def test_a_sed_backup_refusal_quotes_each_path(tmp_path, capsys, monkeypatch) -> None:
    2221:def test_resolve_continue_reads_status_once(tmp_path, capsys, monkeypatch) -> None:
    2254:def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:

### Call 14

Command:
    sed -n 800,1020p tests/test_train.py && sed -n 1370,1440p tests/test_train.py && sed -n 1700,1760p tests/test_train.py && sed -n 1959,2090p tests/test_train.py
Exit: 0
Output:
        """149 R4: `train-resolve --role builder` is refused before any session starts or any
        `.sessions` file is written; `--role resolver` is the one it takes."""
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        calls: list[list[str]] = []
        monkeypatch.setattr(
            factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
        )
        runs = _folder(trees[1]) / "runs"
        before = sorted(p.name for p in runs.glob("*.sessions"))
        for role in ("builder", "code", "arbiter"):
            code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "train-resolve", role, None)
            assert code == 1 and "resolver" in out["refusals"][0], out
        assert not calls and sorted(p.name for p in runs.glob("*.sessions")) == before


    @needs_uv
    def test_a_stack_conflicting_on_last_id_too_resolves(tmp_path, capsys) -> None:
        """171 R11 (nit 2026-11-18-84): a stack that conflicts on both README.md and `.sdlc/last-id`

### Call 15

Command:
    sed -n 1,80p tests/test_modules.py | head -120; grep -n "def ready" -A60 plugins/factory/scripts/parking.py | head -90
Exit: 0
Stages: 0 0
Output:
    398-        # `shipped` with its worktree still open: a landing stopped after its commit, to finish.
    399-        lands = factory.run_records.STAGE_LIFECYCLE["lands"]
    400-        if meta.get("stage") not in lands or decision is None:
    401-            continue
    402-        ready.append({
    403-            "change": branch, "worktree": str(path), "decision": decision,
    404-            "depends_on": re.findall(r"\d{3,}", meta.get("depends_on", "")),
    405-            "cost": factory.run_cost(folder),
    406-            "paths": set(factory._changed_paths(path, base)) if base else set(),
    407-        })  # fmt: skip
    408-    for r in ready:
    409-        r["overlaps"] = sorted(o["change"] for o in ready if o is not r and r["paths"] & o["paths"])
    410-    order, left = [], sorted(ready, key=lambda r: r["change"])
    411-    while left:
    412-        names = [o["change"] for o in left]
    413-        free = [r for r in left if not _waits(r, names)]
    414-        pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
    415-        order.append(pick)
    416-        left.remove(pick)
    417-    return order

### Call 16

Command:
    grep -n "TRAIN_PY\|train\.py\|def test_" tests/test_modules.py | head -60
Exit: 0
Stages: 0 0
Output:
    1111:def test_the_docs_point_to_the_evidence_module() -> None:
    1122:def test_the_park_and_readiness_live_in_parking() -> None:
    1128:def test_parking_defines_no_constant() -> None:
    1140:def test_park_and_ready_stay_factory_commands() -> None:
    1159:def test_the_parking_docstring_holds_the_rules() -> None:
    1168:def test_the_docs_point_to_the_parking_module() -> None:
    1183:def test_the_hold_lives_in_holding() -> None:
    1192:def test_holding_defines_no_constant() -> None:
    1204:def test_the_hold_command_stays_a_factory_command() -> None:
    1228:def test_the_holding_docstring_holds_the_rules() -> None:
    1238:def test_the_docs_point_to_the_holding_module() -> None:
    1249:def test_the_machine_pool_lives_in_machine_pool() -> None:
    1255:def test_the_machine_pools_neighbours_stay_in_factory() -> None:
    1264:def test_machine_pool_defines_no_constant() -> None:
    1275:def test_no_name_is_defined_in_factory_and_machine_pool() -> None:
    1282:def test_the_machine_pool_docstring_holds_the_rules() -> None:
    1302:def test_the_docs_point_to_the_machine_pool_module() -> None:
    1313:def test_the_docs_name_every_factory_module() -> None:
    1329:def test_run_state_defines_no_constant() -> None:
    1341:def test_the_line_between_script_and_module_holds(

### Call 17

Command:
    sed -n 440,460p tests/test_modules.py; grep -n "TRAIN_NAMES = " -A5 tests/test_modules.py; sed -n 600,640p tests/test_modules.py; sed -n 905,1050p tests/test_modules.py
Exit: 0
Output:
            stored = [
                n.id for n in ast.walk(fn) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)
            ]
            for name in ("train", "patch_round"):
                if name in params or name in stored:
                    found.append(f"{getattr(fn, 'name', 'lambda')} (line {fn.lineno}): {name}")
        assert not found, f"these bind a local that hides a module: {sorted(set(found))}"


    def test_the_train_docstring_holds_the_rules() -> None:
        """500 R14: `train.py`'s docstring is the train's contract: its state, its steps, the tip's
        gate and its reuse, the bisection and ejection, the run lock and its steps, the branch moves
        that print their undo, and the commit it leaves to `landing.py`."""
        doc = _module_doc(TRAIN_PY)
        rules = ("TRAIN_STATE", "git common dir", "TRAIN_STEPS", "reusable_gate()", "build_due()",
                 "--eject", "reset --keep", "TRAIN_RUN_LOCK", "RUN_STEPS", "resolve --onto",
                 "land --close", "--stop", "undo", "factory.FACTORY_SCRIPT", "_amend_record()",
                 "landing.py")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"train.py's docstring lacks {missing}"

### Call 18

Command:
    F=plugins/factory/scripts/factory.py; sed -n 9394,9410p $F; sed -n 10425,10470p $F; sed -n 1403,1440p $F; grep -n "LAND_TASKS" $F | head -30; grep -n "def _amend_record" -A40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Stages: 0 0
Output:
    3177-        return f"uncommitted outside the change's folder: {', '.join(stray)}"
    3178-    said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else ""
    3179-    if (dirty or message) and f"\n{factory.run_records.LANDED}: " not in "\n" + (said or ""):
    3180-        return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
    3181-    if message:
    3182-        if dirty:
    3183-            _stage(root, rel, *also)
    3184-        if _amend_message(root, message, staged=bool(dirty)):
    3185-            return "the landing's record couldn't be added to the commit"
    3186-    elif dirty:
    3187-        _stage(root, rel, *also)
    3188-        if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
    3189-            return "the landing's record couldn't be added to the commit"
    3190-    return None
    3191-
    3192-
    3193-def _amend_message(root: Path, message: str, staged: bool = True) -> str | None:
    3194-    """The landing commit at worktree `root`'s HEAD amended, its message made `message`, with what
    3195-    is staged, or, without `staged`, the message alone: the one amend `_amend_record()` and a put
    3196-    back's carried train rounds (`train._carry_rounds()`, 581 R15) make. Why git refused, or

### Call 19

Command:
    F=plugins/factory/scripts/factory.py; sed -n 10495,10530p $F; sed -n 10620,10632p $F; sed -n 10700,10712p $F; sed -n 9027,9032p $F; grep -n "def prompt_refusal" -A15 $F; grep -n "def prompt_part" -A12 $F; grep -n "def open_instructions" -A30 $F
Exit: 0
Output:
    8400-        return [], [f"couldn't read {run_records.SUPERVISOR_LEDGER}: {e}"]
    8401-    rows, problems = run_records.read_instructions(text)
    8402-    base = base or _base(root)
    8403-    closed = list(closes(root, base)[0]) if base else []
    8404-    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name",
    8405-            "clarified_from")  # fmt: skip
    8406-    lines = [
    8407-        {k: s[k] for k in keys}
    8408-        for s in run_records.instruction_state(rows, closed, _open_names(root))
    8409-        if s["open"]
    8410-    ]
    8411-    return lines, [f"{run_records.SUPERVISOR_LEDGER}: {p}" for p in problems]
    8412-
    8413-
    8414-def instructions_naming(lines: list[dict], change: str | None, ids: list[str] = ()) -> list[dict]:
    8415-    """The lines of `lines` naming change folder `change` (by `names_change()`) or any of `ids`."""
    8416-    return [
    8417-        line for line in lines
    8418-        if any((change and names_change(change, n)) or n in ids for n in line["names"])
    8419-    ]  # fmt: skip

### Call 20

Command:
    grep -n "EJECT_CAUSES" scripts/*.py | head; grep -n "AGENT_TOOLS" -A20 tests/*.py | head -30; grep -n "def test_the_readme_names_every_run_record" -A30 tests/*.py | head -40; grep -n "def land_short\|def land_question\|PATCHED_SAID\|TRAIN_SAID\|^[A-Z_]*SAID = " plugins/factory/scripts/landing.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_docs.py-393-def test_the_readme_names_every_way() -> None:
    tests/test_factory_docs.py-394-    """264 R15: the factory README's account of a stopped run, its `stop` row and its
    tests/test_factory_docs.py-395-    `runs/stopped.md` line, names every way `WAYS` holds."""
    tests/test_factory_docs.py-396-    lines = (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
    tests/test_factory_docs.py-397-    # 456 R14: the patch round's table, after the loop's, has a `stop` row of its own.
    tests/test_factory_docs.py-398-    loop = "\n".join(lines).split("<!-- patch steps -->")[0].splitlines()
    tests/test_factory_docs.py-399-    [row] = [line for line in loop if line.startswith("| `stop` |")]
    tests/test_factory_docs.py-400-    at = next(i for i, line in enumerate(lines) if line.strip().startswith("runs/stopped.md"))
    tests/test_factory_docs.py-401-    record = " ".join(lines[at : at + 3])
    tests/test_factory_docs.py-402-    assert [w for w in factory.WAYS if f"`{w}`" not in row] == [], row
    tests/test_factory_docs.py-403-    assert [w for w in factory.WAYS if w not in record] == [], record
    1221:BEHIND_SAID = (
    1227:REUSE_SAID = (
    1326:CLOSE_SAID = "sets what a close runs: "
    1820:def land_question(
    1844:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    1923:        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
    1955:PATCHED_SAID = (
    1961:PATCHED_KEPT_SAID = (
    1969:def land_short(

### Call 21

Command:
    grep -n '^[A-Z_]* = Path(' scripts/run_records.py | head -60; grep -n "def _tree_path" -A8 tests/test_factory_docs.py
Exit: 0
Output:
    344:COSTS = Path("runs") / "costs.jsonl"
    349:EJECTIONS = Path("runs") / "ejections.jsonl"
    354:LAND_TRAIN = Path("runs") / "land-train.md"
    356:LAND_ACCEPT = Path("build") / "land-accept.md"
    2767:SESSION_STARTS = Path("runs") / "session-start.jsonl"
    3128:HAND_GATE = Path("build") / "gate.md"
    3361:TERMS_FILE = Path(".sdlc", "terms.local")
    3560:MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    3561:MACHINE_USE = Path("runs") / "machine-use.jsonl"
    3828:REPORTS = Path(".sdlc") / "reports"
    3980:SPIKE_ROWS = Path("runs") / "spike.jsonl"
    367:def _tree_path(path: str) -> re.Pattern:
    368-    """A path in the README's tree as a pattern, each `<…>` in it standing for any name."""
    369-    parts = re.split(r"(<[^>]+>)", path)
    370-    return re.compile("".join(".+" if p.startswith("<") else re.escape(p) for p in parts if p))
    371-
    372-
    373-def test_the_readme_names_every_run_record() -> None:
    374-    """507 R9: the tree under the README's `## What it leaves in the change's folder` names every
    375-    record path `run_records.py` defines inside a change's folder, each top-level `Path` whose first

### Call 22

Command:
    grep -n "def session_roles" -A25 scripts/run_records.py; grep -n "RECORD_GLOBS" plugins/factory/scripts/*.py scripts/*.py tests/*.py | head; grep -n "Sdlc-Role\|ROLE_ORDER\|KNOWN_ROLES\|resolver" scripts/metrics.py | head -20
Exit: 0
Stages: 0 0
Output:
    2750-    `runs/costs.jsonl`, which `factory.py agent` appends a row to for every run. A line that
    2751-    doesn't parse, or names no session or model, is skipped; no file gives none."""
    2752-    models: dict[str, str] = {}
    2753-    for line in (show(COSTS.as_posix()) or "").splitlines():
    2754-        try:
    2755-            row = json.loads(line)
    2756-        except ValueError:
    plugins/factory/scripts/factory.py:5619:RECORD_GLOBS = (
    plugins/factory/scripts/landing.py:168:    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    plugins/factory/scripts/landing.py:170:    found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    tests/test_evidence_record.py:475:    assert "build/*.evidence.md" in factory.RECORD_GLOBS
    tests/test_evidence_record.py:543:    assert "runs/unrecorded" in factory.RECORD_GLOBS
    tests/test_evidence_record.py:1224:    assert "build/round-*.answered.md" in factory.RECORD_GLOBS
    tests/test_factory_agent.py:2114:    assert "build/round-*.directed.md" in factory.RECORD_GLOBS
    tests/test_factory_edits.py:136:    assert factory.EDITED.as_posix() in factory.RECORD_GLOBS
    tests/test_records_ledger.py:3:read as a verdict. These tests take the gate's record, the first; `RECORD_GLOBS` in `factory.py`
    tests/test_unrun.py:313:    assert factory.run_records.UNRUN.as_posix() in factory.RECORD_GLOBS
    95:has none. Each is written at the end of the role's `Sdlc-Role` line: `model=` (sorted, `,`-joined,
    680:# How an agent worked, each a count on its `Sdlc-Role` line (`_behaviour()`).
    2006:        lines.append(f"Sdlc-Role: {_word(role)} {_pairs(fields)}")

### Call 23

Command:
    sed -n 1820,2030p plugins/factory/scripts/landing.py
Exit: 0
Output:
        moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
                           f"refs/heads/{base}") if fork else None  # fmt: skip
        mine = set(factory._changed_paths(worktree, base))
        return int(count), [p for p in moved or [] if p in mine]


    def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:
        """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
        with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
        whether
        it calls for the base branch's build (`build`, `build_due()`), its host probe's signal
        (`probe`, only when it has one, 365 R2) and why any is left out, the
        question to ask (`land_question()`), the text the dialog shows beside it
        (`land_shown()`), and `clear`: true when no change in it has a signal, so
        the gate passes itself. Then `changed`, what differs from each change's last landing question
        (`shown_changes()`, None on a first showing), and `preview`, the dialog's text for each yes
        option: `changed` then `shown`, cut by `_preview_cut()` (510 R4, R6). Read-only but for
        `asking`, the land skill's Step 2 run, whose question is the one asked: then it writes its two
        files in the git common dir, `LAND_SHOWN` and `LAND_SHOWN_TEXT` (`write_shown()`), for a
        batch it asks about, and its preview names the second; refused in an agent's session and

### Call 24

Command:
    grep -n '"gate"\]\|need\["gate"\]\|need.get("gate")\|\["file"\]' plugins/factory/scripts/patch_round.py | head -20; grep -n "def open_train_round" -A50 plugins/factory/scripts/patch_round.py | head -80
Exit: 0
Stages: 0 0
Output:
    797-    lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
    798-    text = "\n".join(lines) + "\n"
    799-    path = factory.patch_path(folder, k, "ask")
    800-    try:
    801-        factory._vouch(root, folder, path, text)
    802-    except OSError as e:
    803-        return None, f"couldn't vouch for the ask record, so wrote nothing: {e}"
    804-    path.parent.mkdir(parents=True, exist_ok=True)
    805-    path.write_text(text, encoding="utf-8", newline="\n")
    806-    factory._record_land(root, folder, "patch")
    807-    rel = path.relative_to(root).as_posix()
    808-    return {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}, ""
    809-
    810-
    811-def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
    812-    """A train round still running on change `folder`, recorded `stop` with `why` before the train
    813-    puts the change back (581 R15): its edits are left where they are. Why it couldn't, or None."""
    814-    state = factory.patch_state(root, folder)
    815-    if not state or state["state"] != "running":
    816-        return None

### Call 25

Command:
    sed -n 895,945p plugins/factory/scripts/patch_round.py; grep -n "GATE: " plugins/factory/scripts/patch_round.py | head
Exit: 0
Stages: 0 0
Output:
            _, paths = _patch_diff(root, ask["base"])
            listed = ", ".join(paths or []) or "none"
            if ask["opened"] is None:
                told = factory.prompt_part(
                    "patch-review", "main", round=k, base=ask["base"], paths=listed
                )
            else:
                red = ask["gate"] or {}
                kept = "; ".join(f"{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
                kept = kept or f"the red landing gate in {red.get('file')} attempt {red.get('attempt')}"
                told = factory.prompt_part(
                    "patch-review", "train", round=k, base=ask["base"], paths=listed, kept=kept
                )
            return head + told, where / f"{role}.md", False
        if task == "patch-arbitrate":
            _, paths = _patch_diff(root, ask["base"])
            listed = ", ".join(paths or []) or "none"
            reviews = patch_reviews(folder, k, v["review"]["roles"])
            asked = [f"- {i}: {name}: {c}" for i, name, c in factory.asked_changes(reviews)]
    792:        lines.append(f"GATE: {red['file']} attempt {red['attempt']}")

### Call 26

Command:
    grep -n "round_remote" tests/test_patch_round.py | head; grep -n "def test_a_patch_gate" -A40 tests/test_patch_round.py | head -60; wc -c plugins/factory/skills/land/SKILL.md; grep -n "train-resolve\|RUN_EJECTS\|cause\b\|\`patch\`\|eject" plugins/factory/skills/land/SKILL.md | head -30
Exit: 0
Stages: 0 0
Output:
    340-
    341-    base = factory.worktree_tree(root)
    342-    (root / "src").mkdir()
    343-    (root / "src" / "a.py").write_text("a\nb\nc\n", encoding="utf-8")
       32999 plugins/factory/skills/land/SKILL.md
    76:of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    215:`patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
    238:`--impact <NNN>=<part>` to `--begin`, `<part>` the one of `breaking`, `minor`, `patch` or `none` you
    250:its first stack's landing agent, and `left_out` each refused otherwise, ejected: say each in a
    294:  train-resolve`); the script stages them with the agent's reply and continues the rebase
    295:  (`resolve <NNN> --continue`). A change the gate ejected keeps its resolution: when its next
    318:- **`patch`**: as the yes approved, a red bisected to a change, or changes only its
    322:- **`eject`** with `cause` `gate`, in a train of autopilot's alone: the change at fault leaves the
    323:  train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;
    335:  that fails is the landing round's to read, an ejection with `cause` `review`. One only
    353:otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    355:`done: true` (go to Step 4) or `stopped`, with its `next`, `change`, `cause`, `reason` and
    363:archived, and its `Patched (patch-<k>):` lines), ejected
    364:(why, in the script's words; whether the loop made it on a gate fault, its `cause` `gate`, with
    365:its undo, or the person resumed past it; and what the person does next: for a `patch` stop or

### Call 27

Command:
    grep -n "cancel" tests/test_train.py | head -20; grep -n "^RESOLVE_RECORDS" -A6 plugins/factory/scripts/factory.py; grep -n "def patch_review_due" -A25 plugins/factory/scripts/patch_round.py | head -35
Exit: 0
Stages: 0 0
Output:
    112-    never read for it."""
    113-    base = factory._base(root)
    114-    hit = factory.risk_paths(paths, factory._sensitive(root, base)) if base else []
    115-    if hit:
    116-        return True, f"it touches a sensitive path: {', '.join(hit)}"
    117-    limit = cfg["patch"]["review_lines"]
    118-    if limit == 0:
    119-        return True, "the base branch's [patch] review_lines is 0: every patch round is reviewed"
    120-    if lines is None:
    121-        return True, "it changes a binary file, which counts as past [patch] review_lines"
    122-    if lines > limit:
    123-        return (
    124-            True,
    125-            f"it changes {lines} lines, past the base branch's [patch] review_lines {limit}",
    126-        )
    127-    return False, f"it changes {lines} lines and no sensitive path"
    128-
    129-
    130-def patch_mended(folder: Path, k: int) -> set[str]:
    131-    """The roles mended once in patch round `k`, from `runs/mended`'s `<role> patch-<k>` lines,

### Call 28

Command:
    grep -n "\[models\]" tests/*.py | head -5; sed -n 2150,2176p tests/test_skills.py; cat plugins/factory/agents/approver.md | head -30
Exit: 0
Stages: 0 0
Output:
    change shipped by hand), one recommendation about one change. You write no file and decide
    nothing: you return your decision, `factory.py` writes it to `.sdlc/work/NNN-slug/decision.md`,
    and the landing reads it: `/sdlc-factory:land` shows it in its question, which asks a person when
    the batch carries a risk signal and otherwise lands on its own; `/sdlc:ship` shows it with its own
    review before a person approves the commit. Nothing reaches `main` on your word alone, and you
    never commit, push, merge or change a file.

    ## What you're given

    The change folder in the prompt. Read `intent.md`, `spec.md` (Tier 2), `plan.md`, every
    `reviews/round-N/*.md` in order, and `notes.md`: its unticked `- [ ]` lines include what the last
    round still asked for, carried there because the rounds ran out. Read `decisions.md`, the ledger
    of the calls the agents raised for the person: a ticked line was decided by them (`→ decided:`),
    and an unticked `default` one was assumed and built on without them. A ticked line ending
    `→ superseded by D<m>` is a default a later one replaced: no assumption the build rests on, and
    never the person's word. Read it as one line beside D<m>, the default that replaced it. A ticked
    line ending `→ settled by the approver: <reason>` is a default an earlier approver settled: its
    call, never the person's word. If the build no longer follows one, ESCALATE and name the line.
    Indented `- OPTION:` and `- WHY:` lines under a line are its alternatives, the default first, and
    why the agent chose it. An unticked line whose parentheses end `finding` (`(builder round 2,

### Call 29

Command:
    sed -n 80,125p tests/test_factory_agent.py
Exit: 0
Output:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(
            '[models]\nresolver = "opus"\nbuilder = "haiku"\n', encoding="utf-8"
        )
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "models")
        cfg, warnings = factory.load_config(tree)
        assert not any("unknown role" in w for w in warnings), warnings
        assert factory.model_for("resolver", cfg, 1, "light") == "opus"
        _, out = _run(capsys, factory.cmd_start, tree, "008", "build")
        assert {out["models_at"][d]["resolver"] for d in ("light", "full")} == {"opus"}


    def test_the_agents_mode_is_the_base_branchs(tmp_path) -> None:
        root = _change(tmp_path)
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text('mode = "acceptEdits"\n', encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "mode")

### Call 30

Command:
    tail -30 tests/test_train.py; sed -n 36,60p tests/test_train.py
Exit: 0
Output:
    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
    factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    # The reviewers a round of these changes expects: the full depth, and the docs reviewer, which a
    # diff touching README.md, a path outside tests/, calls in (227).
    REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]


    @pytest.fixture(autouse=True)
    def _in_process(request, monkeypatch) -> None:
        """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)

### Call 31

Command:
    cat >> tests/test_train.py <<'EOF'


    # ---------------------------------------------------------------- the marshal (596)


    def test_the_marshal_runs_on_opus_unless_models_says(tmp_path) -> None:
        """596 R1: `marshal` is a role, on opus unless the base branch's `[models] marshal` names
        another, which no warning calls unknown."""
        assert "marshal" in factory.ROLES
        cfg, _ = factory.load_config(Path("/nonexistent"))
        assert factory.model_for("marshal", cfg, None, "land") == "opus"
        root = _repo(tmp_path)
        (root / ".sdlc" / "factory.toml").write_text('[models]\nmarshal = "sonnet"\n', "utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "models")
        cfg, warnings = factory.load_config(root)
        assert not any("unknown" in w for w in warnings), warnings
        assert factory.model_for("marshal", cfg, None, "land") == "sonnet"
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_train.py:7500: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says
    1 failed in 1.08s

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    s = s.replace('''    "arbiter", "approver", "resolver",
    )  # fmt: skip
    # The reviewers that look''', '''    "arbiter", "approver", "resolver", "marshal",
    )  # fmt: skip
    # The reviewers that look''', 1)
    s = s.replace('''# and the landing review read what it merged.
    # The supervisor is the person's own session, never set here.
    FIXED_MODELS = {
        "spec-writer": "opus", "builder": "opus", "security": "opus", "arbiter": "sonnet",
        "approver": "opus", "resolver": "sonnet",
    }  # fmt: skip''', '''# and the landing review read what it merged; the marshal (596) on `opus`, since its rulings on a
    # landing train are acted on with no question, and it is called rarely.
    # The supervisor is the person's own session, never set here.
    FIXED_MODELS = {
        "spec-writer": "opus", "builder": "opus", "security": "opus", "arbiter": "sonnet",
        "approver": "opus", "resolver": "sonnet", "marshal": "opus",
    }  # fmt: skip''', 1)
    p.write_text(s)
    EOF
    grep -n '"marshal"' plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    312:    "arbiter", "approver", "resolver", "marshal",
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says
    1 failed in 0.42s

### Call 33

Command:
    grep -n '"approver": "opus", "resolver"' -B3 -A3 plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says 2>&1 | grep -E "Error|assert" | head
Exit: 0
Stages: 1 0 0
Output:
    376-# The supervisor is the person's own session, never set here.
    377-FIXED_MODELS = {
    378-    "spec-writer": "opus", "builder": "opus", "security": "opus", "arbiter": "sonnet",
    379:    "approver": "opus", "resolver": "sonnet",
    380-}  # fmt: skip
    381-SCALED = ("code", "test", "behaviour", "ui", "ux", "docs")
    382-# Each session's effort (454): what `claude --effort` takes, and `default`, which passes no flag,
            assert "marshal" in factory.ROLES
    >       assert factory.model_for("marshal", cfg, None, "land") == "opus"
    E       KeyError: 'marshal'
    plugins/factory/scripts/factory.py:1409: KeyError

### Call 34

Command:
    sed -n 368,376p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The permission modes `claude -p` takes, for the agent sessions the supervisor starts: none of
    # them can answer a prompt, so the mode is chosen before the run, and named at its gate.
    MODES = ("acceptEdits", "auto", "bypassPermissions", "manual", "dontAsk", "plan")
    # The model each role runs on unless `factory.models` sets one: what builds, decides or looks for
    # exploits on the strongest; the other reviewers (`SCALED`) on `sonnet` at either depth and tier,
    # since a light round on `haiku` passed what its landing then kept (README, *Why these defaults*);
    # the resolver on `sonnet`, since merging two finished changes is narrower work than building one,
    # and the gate and the landing review read what it merged.
    # The supervisor is the person's own session, never set here.

### Call 35

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.25s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    s = p.read_text()
    old = '''    "approver": {"Read", "Grep", "Glob"},
    '''
    new = '''    "approver": {"Read", "Grep", "Glob"},
        # 596: it rules on a landing train from its records; the script checks and acts on the ruling.
        "marshal": {"Read", "Grep", "Glob"},
    '''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_skills.py::test_agents_have_their_tools_and_nothing_more 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_agents_have_their_tools_and_nothing_more - ...
    1 failed in 0.27s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "agent" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .....................                                                    [100%]
    21 passed, 640 deselected in 0.10s

### Call 38

Command:
    sed -i '' 's/"resolver": "sonnet", "marshal": "opus",/"resolver": "sonnet", "marshal": "sonnet",/' plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says 2>&1 | grep -E "^E |passed|failed" | head -3; sed -i '' 's/"resolver": "sonnet", "marshal": "sonnet",/"resolver": "sonnet", "marshal": "opus",/' plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_train.py::test_the_marshal_runs_on_opus_unless_models_says 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    E       AssertionError: assert 'sonnet' == 'opus'
    E
    E         - opus
    1 passed in 0.25s
     plugins/factory/scripts/factory.py |  7 ++++---
     tests/test_skills.py               |  2 ++
     tests/test_train.py                | 18 ++++++++++++++++++
     3 files changed, 24 insertions(+), 3 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 39

Command:
    git status --short && cat >> tests/test_train.py <<'EOF'


    @pytest.mark.portable
    def test_a_ruling_reads_in_the_shapes_agents_write() -> None:
        """596 R11: the reply's last `RULING:` line outside a fence is the ruling, read in the shapes
        agents write (backticks, bold, indented, a lowercase keyword, numbers or folder names, a
        trailing period), with its `WHY:` and `EVIDENCE:` lines; one that names no answer the train
        takes, or sits only in a fence, reads as none."""
        read = factory.run_records.read_ruling
        reads = {
            "RULING: CONTINUE\n": ("CONTINUE", []),
            "`RULING: PUT BACK 102-b`\nWHY: it broke 101 twice\n": ("PUT BACK", ["102-b"]),
            "**RULING: STOP**\nWHY: the person's call\n": ("STOP", []),
            "  ruling: order 102, 101.\n": ("ORDER", ["102", "101"]),
            "RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n": ("FAULT", ["101-a"]),
            "RULING: STOP\n\nthen\n\nRULING: put back 101-a.\nWHY: y\n": ("PUT BACK", ["101-a"]),
        }
        for text, (kind, changes) in reads.items():
            got = read(text)
            assert got is not None and (got["kind"], got["changes"]) == (kind, changes), (text, got)
        assert read(reads["`RULING: PUT BACK 102-b`\nWHY: it broke 101 twice\n"] if False else
                    "`RULING: PUT BACK 102-b`\nWHY: it broke 101 twice\n")["why"] == "it broke 101 twice"
        fault = read("RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n")
        assert fault["evidence"] == ["FAILED tests/a.py"], fault
        for text in (
            "RULING: MAYBE\n",
            "RULING: PUT BACK\n",
            "```\nRULING: CONTINUE\n```\n",
            "The ruling is to continue.\n",
        ):
            assert read(text) is None, text
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_ruling_reads_in_the_shapes_agents_write 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
     M plugins/factory/scripts/factory.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/596-marshal-plans-the-train/
    ?? plugins/factory/agents/marshal.md
    E       AttributeError: module 'factory_run_records' has no attribute 'read_ruling'. Did you mean: 'read_reading'?
    1 failed in 0.57s

### Call 40

Command:
    grep -n "^FENCE_RE\|^ENTRY_RE\|^def read_land_step\|^LAND_STEP = " scripts/run_records.py | head; sed -n 340,360p scripts/run_records.py
Exit: 0
Output:
    TRAIN_BY = "By: train"
    AUTOPILOT_BY = "By: autopilot"
    # Each agent run's figures, one JSON object a line, beside the `.sessions` files measuring reads.
    COSTS = Path("runs") / "costs.jsonl"
    # What each row of `COSTS` was for, the parts that bought nothing, and the record of a train's
    # ejection or stop: `factory.py`'s, read by `spend_rows()`.
    PURPOSES = ("spec", "build", "rework", "gate-fix", "mend", "rerun", "land")
    WASTE = ("rework", "gate-fix", "mend", "rerun", "ejected", "dropped")
    EJECTIONS = Path("runs") / "ejections.jsonl"
    # Core's own record of the files `sdlc.py resolve` merged, read by `resolved_files()`.
    CONFLICTS = "conflicts.md"
    # A train change's record of its train (each gate it took part in, `GATE: <prefix> <verdict>
    # <commit> <file>`) and the acceptance checks a landing ran, in the gate file's shape.
    LAND_TRAIN = Path("runs") / "land-train.md"
    TRAIN_GATE_RE = re.compile(r"^GATE: (\d+) (PASS|FAIL) ([0-9a-f]+) (\S+)\s*$")
    LAND_ACCEPT = Path("build") / "land-accept.md"
    # A fix the person asked for at landing, round <n>, as `factory.py`'s `land_ask_path()` places it,
    # relative to the folder: core's own name, pinned to that function.
    LAND_ASK_RE = re.compile(r"^build/land-(\d+)\.ask\.md$")
    # The parts a row's spend lands in (`spend_rows()`), core's own: each purpose, what became of the

### Call 41

Command:
    grep -n 'FENCE\|def outside_fences\|def _unfenced\|startswith("```")' scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    1166:FENCE_MARK_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
    1203:        m = FENCE_MARK_RE.match(line)

### Call 42

Command:
    sed -n 1160,1230p scripts/run_records.py
Exit: 0
Output:
                    fence = None
            elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence = m.group(1)
            else:
                yield line


    # A builder report's reviewer left out of a light run's panel (569 R1), `- SKIP REVIEW: <reviewer>:
    # <why>`: the tag in any case, the reviewer bare or in backticks and in any case, then `:`, ` — `
    # or ` - ` before the reason. Read by `skipped_reviews()` alone, from the run's first report alone
    # (`factory.py`'s `record_panel()`).
    SKIP_REVIEW_RE = re.compile(r"^\s*[-*]\s+SKIP REVIEW:\s*(.*?)\s*$", re.I)
    SKIP_WHO_RE = re.compile(r"`?([A-Za-z]+)`?")
    SKIP_SEP_RE = re.compile(r"\s*(?::|—|–|-(?=\s|$))\s*")


    def skipped_reviews(text: str) -> tuple[list[tuple[str, str]], str | None]:
        """A builder report's skip lines outside a code fence (569 R1), as `(reviewer, why)` pairs in
        the report's order, and None; or no pairs and the problem with the first bad line: one with
        no reason, naming no reviewer `REVIEWERS` holds, or naming one twice. A `none` or `n/a` line

### Call 43

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_ruling_reads_in_the_shapes_agents_write 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.51s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_ruling_reads_in_the_shapes_agents_write 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.09s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_ruling_reads_in_the_shapes_agents_write 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('`RULING: PUT BACK 102-b`
    E             WHY: it broke 101 twice
    E             ', None)

### Call 46

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_ruling_reads_in_the_shapes_agents_write 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.10s

### Call 47

Command:
    F=plugins/factory/scripts/factory.py; grep -n "numstat" $F plugins/factory/scripts/*.py | head; grep -n "^def _changed_paths" -A22 $F; grep -n "^def names_change" -A8 $F; grep -n '"head":' plugins/factory/prompts/common.md; sed -n '/^## head/,/^## /p' plugins/factory/prompts/common.md
Exit: 0
Output:
    1764-        why = "no merge base with the base branch"
    1765-    elif any("\n" in p for p in paths):
    1766-        why = "a changed path holds a newline"
    1767-    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1768-        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1769-    else:
    941:def names_change(name: str, ident: str) -> bool:
    942-    """Whether `ident`, as a person types it (`8`, `008`, `008-slug`), names `name`. Copied from
    943-    `sdlc.py`: never a string prefix, since ids run past three digits."""
    944-    m = DIR_RE.match(name)
    945-    if not m:
    946-        return False
    947-    if ident.isdigit():
    948-        return int(m.group(1)) == int(ident)
    949-    return name == ident or name.startswith(f"{ident}-")
    ## head

    Change folder: ${rel}. Worktree: ${root}.

    ## check

### Call 48

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _changed_with_fork" -A30 $F; sed -n 85,105p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    1759-    if fast is None:


    def patch_lines(root: Path, base_tree: str, now: str) -> int | None:
        """The lines a patch round added and removed outside the change folders (`--numstat`), or None
        when a binary file is among them, which counts as past any limit (R13), or git can't say."""
        out = factory._git(
            root, "diff-tree", "-r", "--numstat", "--no-renames", base_tree, now, "--", ".",
            f":(exclude){factory.work_rel(root)}",
        )  # fmt: skip
        if out is None:
            return None
        total = 0
        for line in out.splitlines():
            added, _, rest = line.partition("\t")
            removed = rest.partition("\t")[0]
            if not (added.isdigit() and removed.isdigit()):
                return None
            total += int(added) + int(removed)
        return total

### Call 49

Command:
    head -12 plugins/factory/prompts/land-checks.md; echo ----; cat plugins/factory/prompts/train-resolve.md | head -30
Exit: 0
Stages: 0 0
Output:
    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    A landing train stacks ${count} changes on ${base} in this order, and stacking ${change} onto the change before it conflicts in: ${files}. Resolve each so every change in the train keeps what it was built to do: read each change's spec and

    ## deleted

    ${path} is deleted by ${side} (${commit}), and the other side changed it: `git diff ${base} ${kept} -- ${path}`, a read you may run, shows that change, and `git show :${stage}:${path}` the text it kept. Carry that change to where the conten

    ## change

    - ${name}${this}: ${title}. Its spec: `git show ${pre}:${rel}/${spec}`; its diff: `git show ${pre}`.

    ## this

    (this change)

### Call 50

Command:
    grep -n "one line\|def test_" tests/test_prompts.py | head -30
Exit: 0
Stages: 0 0
Output:
    674:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    681:def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
    693:def test_every_recorded_copy_is_a_case() -> None:
    741:def test_no_prompt_prose_in_the_script() -> None:
    751:def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    824:def test_a_prompt_file_that_doesnt_match_is_refused(
    846:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    857:def test_a_missing_prompt_file_is_a_refusal(tmp_path, monkeypatch) -> None:
    866:def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
    881:def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
    895:def test_prompts_are_read_from_the_plugin_alone(tmp_path, monkeypatch) -> None:
    908:def test_prompt_files_hold_no_path() -> None:
    919:def test_the_factory_readme_names_the_prompts_folder() -> None:
    929:def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    953:def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:
    970:def test_a_ledger_with_no_version_sends_todays_prompt(tmp_path, monkeypatch) -> None:
    985:def test_a_version_mismatch_reaches_one_reviewer_as_a_change(tmp_path, monkeypatch) -> None:
    1005:def test_an_answered_round_tells_the_mismatch_to_its_own_reviewers(tmp_path, monkeypatch) -> None:
    1022:def test_the_approver_is_told_of_merge_base_checks_only_when_warned(tmp_path, monkeypatch) -> None:

### Call 51

Command:
    sed -n 640,830p tests/test_prompts.py
Exit: 0
Output:
    @needs_files
    @pytest.mark.parametrize(
        "name, old, new, why",
        [
            ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
            ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
            ("build", "build round ${round} to the spec", "build round ${rounds} to", "${rounds}"),
            ("common", "check ${ident}`", "check`", "${ident}"),
            ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),
        ],
        ids=["missing-part", "extra-part", "unfilled-placeholder", "unnamed-placeholder", "stray-$"],
    )
    def test_a_prompt_file_that_doesnt_match_is_refused(
        tmp_path, monkeypatch, capsys, name, old, new, why
    ) -> None:
        """164 R5: a prompt file whose parts or placeholders don't match what the script fills is
        refused by `agent` with exit 1, naming the file and the part, and no session starts."""
        root = _repo(tmp_path)
        bin_dir = tmp_path / "bin"

### Call 52

Command:
    grep -n "train-resolve\|land-checks\|class Case\|def _land\b\|def _train" tests/test_prompts.py | head -20
Exit: 0
Stages: 0 0
Output:
    86:class Case:
    134:    def _train_names(self, root: Path, folder: Path):
    383:def _train_resolve_deleted(c: Case) -> str:
    389:    return c.land("train-resolve", "resolver")
    418:    return c.land("land-checks", "approver")
    610:    "train-resolve": lambda c: c.land("train-resolve", "resolver"),
    611:    "train-resolve-deleted": _train_resolve_deleted,
    616:    "land-checks": _land_checks,
    888:    for name in ("build-restart-reconsider-words", "arbitrate", "train-resolve"):

### Call 53

Command:
    sed -n 60,180p tests/test_prompts.py; sed -n 380,420p tests/test_prompts.py
Exit: 0
Output:
        if how == "resolved":
            c.write("runs/land-resolved", "")
        if how == "replayed":  # 289 R7: no resolver ran, so no build/land-<n>.md to read
            c.write("runs/land-resolved", f"land-1\nREADME.md\n{factory.train.REPLAYED}\n")
        return c.land("land-review", "code")


    def _land_arbitrate(c: Case) -> str:
        c.write("reviews/land-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
        c.write("reviews/land-1/test.md", "VERDICT: PASS\n")
        return c.land("land-arbitrate", "arbiter")


    def _land_checks(c: Case) -> str:
        approved = [{"name": "Its file", "command": "test -f src/a.py"}]
        edited = {"name": "Says it", "command": "grep -q 'keep' src/a.py"}
        cleared = {"step": "checks", "why": "", "approved": approved, "current": [*approved, edited],
                   "changed": [edited], "removed": []}  # fmt: skip
        c.mp.setattr(factory.landing, "checks_clearance", lambda root, folder, mine: cleared)
        return c.land("land-checks", "approver")

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    start = s.index("# What each call asks, after its why (R8, R24): the answers it takes.\nMARSHAL_ASKED = {")
    end = s.index("# ---------------------------------------------------------------- the loop: train --run")
    s = s[:start] + s[end:]
    s = s.replace('''        asked = MARSHAL_ASKED[call["why"]]
            why = factory.prompt_part(
                "marshal", "ruling", why=call["why"], change=folder.name,
                failure=call["failure"] or "none", call=call["k"], asked=asked,
                red=_reds_said(state, trees, call),
            )  # fmt: skip''', '''        why = factory.prompt_part(
                "marshal", "ruling", why=call["why"], change=folder.name,
                failure=call["failure"] or "none", call=call["k"], red=_reds_said(state, trees, call),
            )  # fmt: skip''')
    p.write_text(s)
    EOF
    grep -n "MARSHAL_ASKED" plugins/factory/scripts/train.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    rep('''    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
        "patch-arbitrate",
    )  # fmt: skip
    # The role each task runs as;''', '''    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
        "patch-arbitrate", "marshal",
    )  # fmt: skip
    # The role each task runs as;''')
    rep('''    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
        "patch-arbitrate": "arbiter",
    }  # fmt: skip''', '''    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
        "patch-arbitrate": "arbiter", "marshal": "marshal",
    }  # fmt: skip''')
    rep('''    "patch-arbitrate": "rework",
    }  # fmt: skip
    # The landing's tasks''', '''    "patch-arbitrate": "rework", "marshal": "land",
    }  # fmt: skip
    # The landing's tasks''')
    rep('''# reask of a landing reply `land-verdicts` names. Never steps of the build's loop, so `verdicts`
    # names none.
    LAND_TASKS = (
        "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "land-reask",
    )  # fmt: skip''', '''# reask of a landing reply `land-verdicts` names, and the marshal ruling on a train's step (596).
    # Never steps of the build's loop, so `verdicts` names none.
    LAND_TASKS = (
        "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "land-reask", "marshal",
    )  # fmt: skip''')
    rep('''        "land-checks": {"main": "approved current changed removed"},
            "patch": {''', '''        "land-checks": {"main": "approved current changed removed"},
            "marshal": {"plan": "count call change", "ruling": "why change failure call red",
                        "records": "order changes calls failures instructions"},
            "patch": {''')
    rep('''                         "decided", "resolve", "train-resolve", "land-review",
                             "land-arbitrate", "land-checks")},''', '''                         "decided", "resolve", "train-resolve", "land-review",
                             "land-arbitrate", "land-checks", "marshal")},''')
    rep('''    "runs/unrecorded",
        "runs/unrun",
    )''', '''    "runs/unrecorded",
        "runs/unrun",
        "runs/marshal-*.md",
    )''')
    rep('''    Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
        run_records.MACHINE_WAITS,''', '''    Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
        Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS,''')
    rep('''    arg("--role", choices=[*run_records.REVIEWERS, "builder", "approver", "arbiter", "resolver"]),''',
        '''    arg("--role", choices=[*run_records.REVIEWERS, "builder", "approver", "arbiter", "resolver",
                               "marshal"]),''')
    rep('''    if role == "autopilot-planner":
            return any(re.match(r"^\\s*(- WAVE:|NONE\\s*$)", line) for line in lines)''', '''    if role == "autopilot-planner":
            return any(re.match(r"^\\s*(- WAVE:|NONE\\s*$)", line) for line in lines)
        if role == "marshal":
            return run_records.read_ruling(reply) is not None''')
    rep('''    if task == "land-checks" and role not in (None, "approver"):
            why = f"land-checks runs the approver, never the {role}: drop --role, or pass approver"
            return emit({"refusals": [why]}, 1)
        role = role or TASK_ROLE.get(task)''', '''    if task == "land-checks" and role not in (None, "approver"):
            why = f"land-checks runs the approver, never the {role}: drop --role, or pass approver"
            return emit({"refusals": [why]}, 1)
        if task == "marshal" and role not in (None, "marshal"):
            why = f"marshal runs the marshal, never the {role}: drop --role, or pass marshal"
            return emit({"refusals": [why]}, 1)
        role = role or TASK_ROLE.get(task)''')
    rep('''    n = land_round(folder)
        if not n:
            return "no landing round is under way: run land first"
        rel = folder.relative_to(root).as_posix()
        head = prompt_part("common", "head", rel=rel, root=root) + " "
        where = folder / "reviews" / f"land-{n}"''', '''    if task == "marshal":
            # A ruling on the train's step (596 R3), its call named before any landing round opens.
            planned = train.marshal_prompt(root, folder)
            return planned if isinstance(planned, str) else (*planned, False)
        n = land_round(folder)
        if not n:
            return "no landing round is under way: run land first"
        rel = folder.relative_to(root).as_posix()
        head = prompt_part("common", "head", rel=rel, root=root) + " "
        where = folder / "reviews" / f"land-{n}"''')
    rep('''    before = target.read_text(encoding="utf-8") if append else None
        if before is not None:
            text = before + ("" if before.endswith("\\n") else "\\n") + "\\n" + text
        target.write_text(text, encoding="utf-8", newline="\\n")''', '''    before = target.read_text(encoding="utf-8") if append else None
        if before is not None:
            text = before + ("" if before.endswith("\\n") else "\\n") + "\\n" + text
        if task == "marshal":
            # Vouched before it is written (596 R3): the train acts only on a reply the script filed.
            try:
                _vouch(root, folder, target, text)
            except OSError as e:
                return emit({**out, "problem": f"couldn't vouch for the marshal's reply: {e}"}, 1)
        target.write_text(text, encoding="utf-8", newline="\\n")''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/run_records.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    12801 |     run_records.COSTS, run_records.LAND_STEP, run_records.LAND_TIMES,
    12802 |     Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
    12803 |     Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE, run_records.SESSION_STARTS,
          |                                                                                                     ^^^^^^^^^^^^^^^^^^
    12804 | )  # fmt: skip
          |

    E501 Line too long (109 > 100)
        --> plugins/factory/scripts/train.py:2232:101
         |
    2231 | # What a change the marshal puts back says, for its builder and the next landing (R15).
    2232 | MARSHAL_PUT_BACK = "put back by the marshal: {why}: /sdlc-factory:build {num}, then /sdlc-factory:land {num}"
         |                                                                                                     ^^^^^^^^^

    Found 2 errors.

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    s = s.replace('''    Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE, run_records.SESSION_STARTS,
    )''', '''    Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE,
        run_records.SESSION_STARTS,
    )''')
    p.write_text(s)
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    s = s.replace('''MARSHAL_PUT_BACK = "put back by the marshal: {why}: /sdlc-factory:build {num}, then /sdlc-factory:land {num}"''', '''MARSHAL_PUT_BACK = (
        "put back by the marshal: {why}: /sdlc-factory:build {num}, then /sdlc-factory:land {num}"
    )''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/run_records.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:80], s.count(old))
        s = s.replace(old, new)
    rep('''                          "relanded": _landing_commit(Path(r["worktree"]), r["change"]) is not None,
                              **approved[r["change"]],''', '''                          "relanded": _landing_commit(Path(r["worktree"]), r["change"]) is not None,
                              "depends_on": r["depends_on"], **approved[r["change"]],''')
    rep('''        "ejections": [],
            # What the question named for each close to run''', '''        "ejections": [],
            # The marshal's calls and the failures it reads (596): its plan due once two or more
            # changes are live, set below once begin knows which are.
            "marshal": {"plan": None, "calls": []}, "failures": [],
            # What the question named for each close to run''')
    rep('''        state["ejections"].append({"change": name, "reason": reason, "cause": "refusal",
                                       "first": False})  # fmt: skip
        write_train(main, state)
        _log_train(main, {"began": state["began"]})''', '''        state["ejections"].append({"change": name, "reason": reason, "cause": "refusal",
                                       "first": False})  # fmt: skip
        state["marshal"]["plan"] = "due" if len(train_live(state)) >= 2 else None
        write_train(main, state)
        _log_train(main, {"began": state["began"]})''')

    # the reading: out gains marshal; settle at the top; plan; halt; put back
    rep('''        "ungated": _ungated(main, base), "problems": [],
        }  # fmt: skip

        def done(step: str, name: str | None = None, **more) -> int:''', '''        "ungated": _ungated(main, base), "problems": [], "marshal": [],
        }  # fmt: skip

        def done(step: str, name: str | None = None, **more) -> int:''')
    rep('''    def patching(name: str, need: dict) -> int:
            """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
            loop halts the train for the person first (R11, R12)."""
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            if why := _patch_halt(tree, folder, state, need):
                return ejecting(name, why, "patch")
            state["changes"][name]["patching"] = need''', '''    def asking(why: str, name: str, failure: str | None, red: dict | None = None) -> int:
            """The marshal called on change `name` (596): the step `marshal`, its reply read at the
            next reading."""
            call = _ask_marshal(state, trees, why, name, failure, red)
            reply = factory.run_records.marshal_path(call["k"]).as_posix()
            return done("marshal", name, why=why, call=call["k"], failure=failure, reply=reply)

        def patching(name: str, need: dict, failure: str | None = None) -> int:
            """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
            loop halts the train for the person first (R11, R12); then, past those halts, the marshal
            asked first on a loop or a change that already had a round in this train (596 R8 (a),
            (b)), once for `failure`."""
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            if why := _patch_halt(tree, folder, state, need, trees):
                return ejecting(name, why, "patch")
            if _marshal_due(state, failure):
                row = next((r for r in state.get("failures") or [] if r["key"] == failure), None)
                if _loops(state, row):
                    return asking("loop", name, failure)
                if factory.patch_round.train_rounds(tree, folder, state.get("began")):
                    return asking("round", name, failure)
            state["changes"][name]["patching"] = need''')
    rep('''    live = train_live(state)
        if not live:
            return done("done")
        # 0b. A round the train opened''', '''    live = train_live(state)
        if not live:
            return done("done")
        # 0a. The marshal (596): a reply to the call the last reading named is read, checked and
        # acted on or fallen back from (R10–R14); a halt it left stops the train, a change it put back
        # is ejected by the loop (R15); and its plan is asked first, before anything stacks (R6).
        if marshal_on(state):
            for call in [c for c in _marshal_calls(state) if c["outcome"] is None]:
                out["marshal"].append(_settle_call(main, cfg, state, trees, call))
            live = train_live(state)
            if halt := state["marshal"].get("halt"):
                return stopping(halt)
            for name in live:
                mine = state["changes"][name]
                if mine.get("fault_cause") == "marshal" and mine.get("fault"):
                    return ejecting(name, mine["fault"], "marshal")
            if state["marshal"].get("plan") == "due":
                if len(live) < 2 or live[0] not in trees:
                    state["marshal"]["plan"] = None
                else:
                    state["marshal"]["plan"] = "asked"
                    return asking("plan", live[0], None)
        # 0b. A round the train opened''')
    # 0b: patch need from a done round's kept lines -> key per round
    rep('''            nxt = step.pop("next")
                if nxt == "eject":
                    return ejecting(name, step["reason"], "patch")
                if nxt == "patch":
                    return patching(name, step["need"])''', '''            nxt = step.pop("next")
                if nxt == "eject":
                    return ejecting(name, step["reason"], "patch")
                if nxt == "patch":
                    kept = f"kept {name} {step['need']['kept'][0].split(': ', 1)[0]}"
                    if _settled(_call_for(state, kept), "ORDER") and not _stacked(state, name):
                        continue  # re-stacked by the new order, and reviewed again (596 R10)
                    return patching(name, step["need"], kept)''')
    # step 2 conflict
    rep('''        if factory._rebasing(tree):
                n = factory.land_round(tree / factory.work_rel(tree) / name)
                # `retried`: a refused `--continue` whose cause was removed in this same rebase, whose
                # resolution is already written (400 R10).
                return done("resolve", name''', '''        if factory._rebasing(tree):
                n = factory.land_round(tree / factory.work_rel(tree) / name)
                # A conflict the resolver must resolve is a failure (596 R9), never a replayed or a
                # retried one; on a loop, or a second resolution of this change, the marshal first.
                if marshal_on(state) and not (mine.get("replayed") or mine.get("retried")):
                    key = f"conflict {name} land-{n}"
                    row = _record_failure(state, key, "conflict", name)
                    if _marshal_due(state, key):
                        if _loops(state, row):
                            return asking("loop", name, key)
                        if any(r["cause"] == "conflict" and r["hit"] == name and r["key"] != key
                               for r in state["failures"]):  # fmt: skip
                            return asking("resolution", name, key)
                # `retried`: a refused `--continue` whose cause was removed in this same rebase, whose
                # resolution is already written (400 R10).
                return done("resolve", name''')
    # step 3 gate
    rep('''    if gate is not None:
            if gate["next"] == "stop":
                return stopping(gate["reason"])
            if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
                # Patched in place, behind the landing's yes (581 R1): nothing is put back.
                red = gate["red"]
                return patching(gate["change"], {
                    "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
                })  # fmt: skip
            if gate["next"] == "eject":
                return ejecting(gate["change"], gate["reason"], "gate")''', '''    if gate is not None:
            if gate["next"] == "stop":
                return stopping(gate["reason"])
            if gate["next"] == "marshal":
                # A red tip, before any bisect (596 R24).
                return asking("fault", gate["change"], gate["failure"], gate["red"])
            failure = None
            if gate["next"] == "eject":
                # Keyed by the tip's red, so the fault call made on it stands for the failure (R8).
                failure = f"gate {_red_said(_tip_red(state) or gate['red'])}"
                _record_failure(state, failure, "gate", gate["change"])
            if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
                # Patched in place, behind the landing's yes (581 R1): nothing is put back.
                red = gate["red"]
                return patching(gate["change"], {
                    "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
                }, failure)  # fmt: skip
            if gate["next"] == "eject":
                return ejecting(gate["change"], gate["reason"], "gate")''')
    # step 4 review
    rep('''        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
                # Kept lines alone, patched in place (581 R2); every other stop still ejects.
                kept = [f"land-{n}: {line}" for line in verdict["kept"]]
                return patching(name, {"cause": "review", "kept": kept})''', '''        failure = f"review {name} land-{n}"
            if verdict["next"] == "stop" and verdict["kept"]:
                _record_failure(state, failure, "review", name)  # 596 R9
            if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
                # Kept lines alone, patched in place (581 R2); every other stop still ejects.
                kept = [f"land-{n}: {line}" for line in verdict["kept"]]
                return patching(name, {"cause": "review", "kept": kept}, failure)''')
    # _round_step last_patch
    rep('''        mine["patched"] = k
            head = factory._git(tree, "rev-parse", f"refs/heads/{folder.name}")''', '''        mine["patched"] = k
            state["last_patch"] = folder.name  # who patched before the next failure (596 R9)
            head = factory._git(tree, "rev-parse", f"refs/heads/{folder.name}")''')
    # _patch_halt reads red from its owner
    rep('''def _patch_halt(tree: Path, folder: Path, state: dict, need: dict) -> str | None:''',
        '''def _patch_halt(
        tree: Path, folder: Path, state: dict, need: dict, trees: dict[str, Path] | None = None
    ) -> str | None:''')
    rep('''        red = need["gate"]
            record = factory.read_gate_file(folder.parent / red["file"]) or {"attempts": []}''', '''        red = need["gate"]
            # The red's record in the checkout of the change whose folder holds it: a fault the
            # marshal laid on a change below the tip is the tip's red (596 R24).
            at = _red_record(state, trees or {}, red) or folder.parent / red["file"]
            record = factory.read_gate_file(at) or {"attempts": []}''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/train.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:80], s.count(old))
        s = s.replace(old, new)
    rep('''        return {"next": "eject", "change": fault, "reason": reason, "prefix": red, "red": g}
        p = (green + red) // 2''', '''        return {"next": "eject", "change": fault, "reason": reason, "prefix": red, "red": g}
        if marshal_on(state) and m >= 2 and tip_red is not None:
            # 596 R24: before any bisect, the marshal may lay the red on a change, on quoted
            # evidence; once, and never again on a red still holding a line an accepted fault quoted.
            key = f"gate {_red_said(tip_red)}"
            call = _call_for(state, key)
            if _settled(call, "FAULT") and call["fault"] in live:
                fault = call["fault"]
                reason = (f"the gate failed at the tip (exit {tip_red['exit']}), in {tip_red['file']}, "
                          f"and the marshal laid it on {fault}: {call.get('reason')}")  # fmt: skip
                return {"next": "eject", "change": fault, "reason": reason,
                        "prefix": live.index(fault) + 1, "red": tip_red}  # fmt: skip
            if call is None and not _fault_said(state, trees, tip_red):
                red_at = {"file": tip_red["file"], "attempt": tip_red["attempt"]}
                return {"next": "marshal", "change": live[-1], "failure": key, "red": red_at}
        p = (green + red) // 2''')
    rep('''        call["fault"] = next(
                n for n in train_live(state) if factory.names_change(n, ruling["changes"][0])
            )
            call["evidence"] = ruling["evidence"]''', '''        call["fault"] = next(
                n for n in train_live(state) if factory.names_change(n, ruling["changes"][0])
            )
            call["evidence"], call["reason"] = ruling["evidence"], ruling["why"]''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/train.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:80], s.count(old))
        s = s.replace(old, new)
    rep('''    "patch-arbitrate", "patch-mend", "patch-end", "close", "wait", "stop", "done",
    )  # fmt: skip''', '''    "patch-arbitrate", "patch-mend", "patch-end", "close", "wait", "marshal", "stop", "done",
    )  # fmt: skip''')
    rep('''    "patch-end": (("patch-verdicts", "{change}", "--record"), ("land", "{change}", "--patched")),
    }  # fmt: skip''', '''    "patch-end": (("patch-verdicts", "{change}", "--record"), ("land", "{change}", "--patched")),
        # The marshal's ruling (596 R18), read and acted on at the next reading.
        "marshal": (("agent", "{change}", "--task", "marshal"),),
    }  # fmt: skip''')
    rep('''# The one ejection the loop makes itself: a gate's fault, in a train of autopilot's alone, whose
    # run approved leaving it out; a person's or an auto batch's patches it in place (581 R1). Every
    # other cause pauses, `patch` (a fourth round, a loop, changed terms) included (R11).
    RUN_EJECTS = ("gate",)''', '''# The ejections the loop makes itself: a gate's fault, in a train of autopilot's alone, whose
    # run approved leaving it out; a person's or an auto batch's patches it in place (581 R1); and a
    # change the marshal put back (596 R10), which the landing's yes covers. Every other cause pauses,
    # `patch` (a fourth round, a loop, changed terms) included (R11).
    RUN_EJECTS = ("gate", "marshal")''')
    # _run_end gains marshal
    rep('''    released: list[dict] | None = None, deploys: list[dict] | None = None,
        gates_reused: list[dict] | None = None,
    ) -> int:  # fmt: skip''', '''    released: list[dict] | None = None, deploys: list[dict] | None = None,
        gates_reused: list[dict] | None = None, marshal: list[dict] | None = None,
    ) -> int:  # fmt: skip''')
    rep('''    request with its `number` and `url` (555), and `done` or `stopped`. A stop''', '''    request with its `number` and `url` (555), `marshal`, each call to the marshal a reading of
        this loop read, with its why, change, ruling and outcome (596), and `done` or `stopped`. A stop''')
    rep('''    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
               "gates_reused": gates_reused or []}  # fmt: skip''', '''    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
               "gates_reused": gates_reused or [], "marshal": marshal or []}  # fmt: skip''')
    rep('''    reused_gates: list[dict] = []
        reading: dict = {}
        last = None''', '''    reused_gates: list[dict] = []
        ruled: list[dict] = []
        reading: dict = {}
        last = None''')
    rep('''        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates)  # fmt: skip''', '''        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
                            reused_gates, ruled)  # fmt: skip''')
    rep('''        reading = found
            nxt, name = reading.get("next"), reading.get("change")
            if nxt == "done":
                return end()''', '''        reading = found
            nxt, name = reading.get("next"), reading.get("change")
            for said in reading.get("marshal") or []:
                ruled.append(said)
                print(f"train: marshal call {said['call']} ({said['why']}) on {said['change']}: "
                      f"{said['ruling'] or 'no ruling'}, {said['outcome']}", file=sys.stderr,
                      flush=True)  # fmt: skip
            if nxt == "done":
                return end()''')
    rep('''                    if _met_lock(result):
                            return end({
                                "next": nxt, "change": name, "cause": None,
                                "reason": f"another git process held git's lock (index.lock) through "
                                          f"{LOCK_TRIES} tries: {why}",
                                "way_on": f"{RERUN} once the other git process is done",
                            })  # fmt: skip''', '''                    if _met_lock(result):
                            return end({
                                "next": nxt, "change": name, "cause": None,
                                "reason": f"another git process held git's lock (index.lock) through "
                                          f"{LOCK_TRIES} tries: {why}",
                                "way_on": f"{RERUN} once the other git process is done",
                            })  # fmt: skip
                        if nxt == "marshal":
                            # No reply is no ruling (596 R12): the next reading falls back.
                            print(f"train: the marshal on {name} gave no reply: {why}",
                                  file=sys.stderr, flush=True)  # fmt: skip
                            continue''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/train.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!

### Call 60

Command:
    uv run --group dev pytest -q -x -n 8 tests/test_train.py 2>&1 | tail -15
Exit: 0
Stages: 2 0
Output:
    >               raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")
    E               AssertionError: the driver can't take the step 'marshal': {'under_way': True, 'next': 'marshal', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1133/popen

    tests/train_driver.py:210: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
    FAILED tests/test_train.py::test_a_train_conflict_in_a_non_ascii_path_resolves
    FAILED tests/test_train.py::test_a_modify_delete_conflict_reaches_the_resolver_and_lands[DU]
    FAILED tests/test_train.py::test_resolve_continue_reads_rebase_head_once - As...
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[run it again]
    FAILED tests/test_train.py::test_a_train_stacks_each_change_on_the_one_before
    FAILED tests/test_train.py::test_a_green_train_of_three_gates_once - Assertio...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 7 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    7 failed, 26 passed in 11.08s

### Call 61

Command:
    grep -n "def _recorded" -A15 tests/factory_helpers.py
Exit: 0
Output:
    180:def _recorded(reply: Path, text: str | None = None) -> None:
    181-    """A vouched evidence record for the reply at `reply`, in a change's folder, written by
    182-    `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
    183-    writes one from a real session: a reply filed by hand is judged on its record, since 280
    184-    judges no reply without one. A reply that owes no record is left as it is."""
    185-    folder = next(p for p in reply.parents if p.parent.name == "work")
    186-    record = factory.evidence.evidence_record(folder, reply)
    187-    if record is None:
    188-        return
    189-    root = folder.parents[2]
    190-    if record.is_file():
    191-        record.unlink()
    192-    text = reply.read_text(encoding="utf-8") if text is None else text
    193-    factory.evidence.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))
    194-
    195-

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:80], s.count(old))
        s = s.replace(old, new)
    rep('''    patch_review=None,
        patch_arbitrate=None,
    ) -> list[dict]:''', '''    patch_review=None,
        patch_arbitrate=None,
        marshal=None,
    ) -> list[dict]:''')
    rep('''    verdict)` for its arbiter (every change dropped by default). A `commit` runs''', '''    verdict)` for its arbiter (every change dropped by default). `marshal(reading)` is the
        marshal's reply to the call a reading names (596), filed where `agent --task marshal` files it
        and vouched as it vouches it (`RULING: CONTINUE` by default; None files no reply, as a session
        that failed). A `commit` runs''')
    rep('''        elif nxt in ("patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                         "patch-mend", "patch-end"):  # fmt: skip''', '''        elif nxt == "marshal":
                text = marshal(out) if marshal is not None else "RULING: CONTINUE\\nWHY: as planned\\n"
                if text is not None:
                    file_ruling(factory, root, folder, out["reply"], text)
            elif nxt in ("patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                         "patch-mend", "patch-end"):  # fmt: skip''')
    rep('''def _patch_step(factory, root, capsys, out, builder, review, arbitrate) -> None:''', '''def file_ruling(factory, root: Path, folder: Path, reply: str, text: str) -> Path:
        """The marshal's reply `text` filed at `reply` in change `folder`, vouched first, as `agent
        --task marshal` files it (596 R3)."""
        path = folder / reply
        tree = folder.parents[2]
        factory._vouch(tree, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return path


    def _patch_step(factory, root, capsys, out, builder, review, arbitrate) -> None:''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 8 tests/test_train.py 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
                _begin(root, capsys)
                readings = drive_train(factory, root, capsys)
                assert readings[-1]["next"] == "done", readings[-1]
                assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
                runs[name] = seen
    >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    E       AssertionError: 544 git processes
    E       assert 544 <= 532
    E        +  where 544 = len([('-C', '<tmp>/pytest-of-<user>/pytest-1135/popen-gw2/test_the_s...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others',

    tests/test_train.py:6622: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_loop_runs_only_its_named_commands - Asse...
    FAILED tests/test_train.py::test_train_run_stops_when_nothing_moves - Asserti...
    FAILED tests/test_train.py::test_a_train_of_two_never_reuses_the_tips_round_gate
    FAILED tests/test_train.py::test_a_killed_train_run_resumes - AssertionError:...
    FAILED tests/test_train.py::test_a_second_train_run_refuses_while_one_runs - ...
    FAILED tests/test_train.py::test_train_run_cancels_between_steps - AssertionE...
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...
    7 failed, 396 passed, 1 skipped in 144.71s (0:02:24)

### Call 63

Command:
    uv run --group dev pytest -q -n 7 tests/test_train.py::test_the_loop_runs_only_its_named_commands tests/test_train.py::test_train_run_stops_when_nothing_moves tests/test_train.py::test_a_train_of_two_never_reuses_the_tips_round_gate tests/test_train.py::test_a_killed_train_run_resumes tests/test_train.py::test_a_second_train_run_refuses_while_one_runs tests/test_train.py::test_train_run_cancels_between_steps 2>&1 | grep -E "^E  |^tests.*Error|____ test" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E         Use -v to get more diff
    tests/test_train.py:5338: AssertionError
    ___________________ test_train_run_stops_when_nothing_moves ____________________
    E       AssertionError: one try, then the stop
    E       assert [['agent', '0...-by', 'auto']] == [['land', '00...-by', 'auto']]
    E
    E         At index 0 diff: ['agent', '001-aa', '--task', 'marshal'] != ['land', '001-aa', '--by', 'auto']
    E         Left contains one more item: ['land', '001-aa', '--by', 'auto']
    E         Use -v to get more diff
    tests/test_train.py:3660: AssertionError
    _____________________ test_train_run_cancels_between_steps _____________________
    E       AssertionError: the step in flight finished
    E       assert ['001-aa', '002-bb'] == ['002-bb']
    E
    E         At index 0 diff: '001-aa' != '002-bb'
    E         Left contains one more item: '002-bb'
    E         Use -v to get more diff
    tests/test_train.py:3804: AssertionError
    _______________________ test_a_killed_train_run_resumes ________________________
    E       AssertionError: the stacked ones reviewed

### Call 64

Command:
    sed -n 3080,3110p tests/test_train.py; sed -n 3635,3665p tests/test_train.py; sed -n 3755,3830p tests/test_train.py
Exit: 0
Output:
    @needs_uv
    @pytest.mark.real_processes
    def test_train_run_starts_a_rounds_reviewers_together(tmp_path, capsys, monkeypatch) -> None:
        """147 R10: a resolved conflict's landing round needs every reviewer at the run's depth; the
        loop starts their sessions together, so each starts before any ends. Its pool fits them all
        (355: a pool of 24 keeps 7 slots for agents), whatever this machine's cores."""
        root = _repo(tmp_path, "true")
        (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 24\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "machine.slots = 24")
        trees = [_ready(root, "first", {"README.md": "first's one\ntwo\nthree\n"}),
                 _ready(root, "second", {"README.md": "second's one\ntwo\nthree\n"})]  # fmt: skip
        second = trees[1].name
        resolved = {"README.md": "first's one, and second's\ntwo\nthree\n"}
        plan = {f"{second}:resolver": {"write": resolved}}
        for role in REVIEWED:
            plan[f"{second}:reviewer-{role}"] = {"sleep": 1}
        calls = fake_claude(tmp_path, monkeypatch, plan)

### Call 65

Command:
    grep -n "TRAIN_GIT_BOUND" -B3 -A3 tests/test_train.py | head -30; grep -n "def test_a_train_of_two_never_reuses_the_tips_round_gate" -A30 tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    5340-
    5341-
    5342-def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    5343-    """A host whose base branch names `check`, `round_check` and, with `rest`, `land_rest`."""
    5344-    root = _repo(tmp_path)
    5345-    extra = "" if rest is None else f"land_rest = {json.dumps(rest)}\n"
    5346-    config = f'[commands]\ncheck = "echo full-ran"\nround_check = "echo round-ran"\n{extra}'
    5347-    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5348-    return root
    5349-
    5350-
    5351-def _gate_field(root: Path, name: str) -> str | None:
    5352-    """The `gate=` field on landed change `name`'s `Sdlc-Landed:` line (484 R11)."""
    5353-    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    5354-    return sdlc.metrics.parse_trailers(body)["landed"].get("gate")
    5355-
    5356-
    5357-def _landed_gate_text(root: Path, name: str) -> str:
    5358-    own = _closes(root)[name]
    5359-    return _git(root, "show", f"{own}:.sdlc/work/{name}/build/land-1.gate.md")

### Call 66

Command:
    grep -n "def _gate_named" -A20 tests/test_train.py; grep -n "def test_a_killed_train_run_resumes" -A50 tests/test_train.py | grep -n "calls\|assert" | head -20
Exit: 0
Stages: 0 0 0
Output:
    5204-     "no-worktree", "untracked"],
    5205-)  # fmt: skip
    5206-def test_reusable_gate_refuses(tmp_path, capsys, case) -> None:
    5207-    """484 R2: no reuse, so the train names its `gate`, when the base moved by code, a build is
    5208-    due, the round record isn't vouched, the newest attempt on the tree that lands is a FAIL, its
    5209-    command isn't the base's `check` now, its tree object is gone, it has no `Worktree:`, or a
    5210-    path was untracked as it ran (`Untracked:`), which a check reading git's index never saw
    5211-    (217 R2)."""
    8:3856-    calls = fake_claude(
    27:3875-    assert started.exists(), "the reviewer never started"
    31:3879-    assert (code, out.get("done")) == (0, True), out
    33:3881-    assert out["landed"] == names and out["ejected"] == [] and out["gates"] == 1, out
    35:3883-    assert closes == [f"Close {n}" for n in reversed(names)], closes
    36:3884-    assert {c["agent"] for c in calls()} == {"reviewer-behaviour"}, "the stacked ones reviewed"
    37:3885-    assert not _state_file(root).exists()
    40:3888-        assert all(
    87:4005-    assert len(lines) == 2 and all(read), lines
    88:4006-    assert [m.groups() for m in read] == [
    92:4010-    assert not sdlc.run_records.TRAIN_GATE_RE.match(text.splitlines()[4]), "TIP GATE: isn't"
    93:4011-    assert not hasattr(factory.landing, "LAND_TRAIN"), "one name, factory.py's"

### Call 67

Command:
    sed -n 6575,6586p tests/test_train.py; sed -n 3110,3135p tests/test_train.py
Exit: 0
Output:
            "agent {change} --task land-arbitrate",
            "agent {change} --task land-mend --role {role}",
            "land {change} --close",
            "accept {change}",
            "agent {change} --task land-checks",
            "gate {change} --land --build",
            # A train round behind the landing's yes (581 R17).
            "train --patch {change}",
            "agent {change} --task patch",
            "gate {change} --patch",
            "agent {change} --task patch-review --role {role}",
            "agent {change} --task patch-fix",
            "agent {change} --task patch-arbitrate",
            "agent {change} --task patch-mend --role {role}",
            "patch-verdicts {change} --record",
            "land {change} --patched",
        }, commands
        assert factory.train.RUN_EJECTS == ("gate",)
        # 264 R9: a landing `reask` is a paid session, the person's: a stop, never a run step.
        assert set(factory.train.RUN_STOPS) == {"accept", "stop", "reask"}

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old[:80], s.count(old))
        s = s.replace(old, new)
    rep('''        "patch-verdicts {change} --record",
            "land {change} --patched",
        }, commands
        assert factory.train.RUN_EJECTS == ("gate",)''', '''        "patch-verdicts {change} --record",
            "land {change} --patched",
            # The marshal's ruling (596 R18), and nothing else for its step.
            "agent {change} --task marshal",
        }, commands
        assert factory.train.RUN_STEPS["marshal"] == (("agent", "{change}", "--task", "marshal"),)
        assert "marshal" in factory.train.TRAIN_STEPS
        # A gate's fault in autopilot's train, and a change the marshal put back (596 R10).
        assert factory.train.RUN_EJECTS == ("gate", "marshal")''')
    rep('''# that exactly (558's notes.md).
    TRAIN_GIT_BOUND = 532''', '''# that exactly (558's notes.md). 544 with the marshal's plan and its call on the red tip (596), each
    # reply read and its checked record vouched, the bound that exactly.
    TRAIN_GIT_BOUND = 544''')
    rep('''    readings = drive_train(
            factory, root, capsys, until=lambda r: r.get("next") not in ("commit", "stack")
        )
        return readings, factory.read_train(root)''', '''    readings = drive_train(
            factory, root, capsys, until=lambda r: r.get("next") not in ("commit", "stack", "marshal")
        )
        return readings, factory.read_train(root)''')
    rep('''    assert {c["agent"] for c in calls()} == {"reviewer-behaviour"}, "the stacked ones reviewed"''',
        '''    agents = {c["agent"] for c in calls()} - {"marshal"}  # its plan (596)
        assert agents == {"reviewer-behaviour"}, "the stacked ones reviewed"''')
    rep('''    assert [c["change"] for c in calls()] == [trees[1].name], "the step in flight finished"''',
        '''    ran = [c["change"] for c in calls() if c["agent"] != "marshal"]  # its plan (596)
        assert ran == [trees[1].name], "the step in flight finished"''')
    rep('''        code, out = _run(capsys, factory.train.cmd_train, root)
            assert code == 0 and out["next"] == "commit" and "running" not in out, out''', '''        code, out = _run(capsys, factory.train.cmd_train, root)
            assert code == 0 and out["next"] == "marshal" and "running" not in out, out  # 596's plan''')
    rep('''    assert ran == [["land", trees[0].name, "--by", "auto"]], "one try, then the stop"''',
        '''    # The marshal's plan first (596), which with no reply falls back: the state moved.
        plan = ["agent", trees[0].name, "--task", "marshal"]
        assert ran == [plan, ["land", trees[0].name, "--by", "auto"]], "one try, then the stop"''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 7 tests/test_train.py::test_the_loop_runs_only_its_named_commands tests/test_train.py::test_train_run_stops_when_nothing_moves tests/test_train.py::test_a_train_of_two_never_reuses_the_tips_round_gate tests/test_train.py::test_a_killed_train_run_resumes tests/test_train.py::test_a_second_train_run_refuses_while_one_runs tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    7 passed in 23.30s

### Call 69

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_patch_round.py tests/test_train_lifecycle.py tests/test_prompts.py tests/test_skills.py tests/test_factory_docs.py tests/test_modules.py tests/test_factory_agent.py tests/test_retro.py tests/test_metrics.py tests/test_autopilot.py > /tmp/596-other.txt 2>&1; tail -30 /tmp/596-other.txt
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bbginpfqr. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-596-marshal-plans-the-train/b19f06f9-6fc4-4f8f-9d0e-76e61d009912/tasks/bbginpfqr

### Call 70

Command:
    grep -n "def _commit\b\|def _commit(" -A12 tests/test_train.py | head -20; grep -n "def _loop" -A15 tests/test_train.py | head -20
Exit: 0
Stages: 0 0
Output:
    2780-def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None:
    2781-    """270 R1: a move is the register's alone when the base's new tip descends from the tip the
    2782-    train expected, their trees differ in the register or nowhere, and no live change's own
    2783-    commits touch the register; anything else, git failing included, is not."""
    3007:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    3008-    """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
    3009-    capsys.readouterr()
    3010-    code = factory.train.cmd_train(root, run=True)
    3011-    said = capsys.readouterr()
    3012-    return code, json.loads(said.out), said.err
    3013-
    3014-
    3015-def _committed_step(root: Path, name: str) -> dict:
    3016-    """The `runs/land-step.md` a landed change's own commit holds."""
    3017-    own = _closes(root)[name]
    3018-    return factory.run_records.read_land_step(
    3019-        _git(root, "show", f"{own}:.sdlc/work/{name}/{factory.run_records.LAND_STEP.as_posix()}")
    3020-    )
    3021-
    3022-

### Call 71

Command:
    grep -n "^def test_\|^def _" tests/test_patch_round.py | sed -n 1,200p | grep -in "train\|_two\|_red\|kept" | head -40
Exit: 0
Stages: 0 0 0 0
Output:
    18:436:def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
    19:460:def _stop_on_a_red_gate(root: Path, capsys, k: int) -> None:
    21:485:def test_a_kept_line_is_offered_until_a_done_round_names_it(
    28:657:def test_a_train_round_reads_as_the_train_s(tmp_path) -> None:
    29:709:def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:
    30:735:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    33:780:def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
    35:837:def test_agent_records_a_train_round_s_mend_and_verdict(

### Call 72

Command:
    grep -n "TRAIN_PATCHERS\|_patch_halt\|fourth\|kept again" tests/test_train.py | head -30
Exit: 0
Stages: 0 0
Output:
    941:        "it changes; the train stopping for you on a fourth round, a loop, or a patch that "
    994:    monkeypatch.setattr(factory.train, "TRAIN_PATCHERS", ())
    7221:def test_a_fourth_round_stops_the_train(tmp_path, capsys) -> None:
    7224:    reason naming the change and its three rounds, before a fourth round's ask appears; the
    7235:    assert "fourth patch round" in last["reason"], last
    7345:            "patch round 1 stopped: loop: a finding kept again: behaviour: bb.txt:1: say more",
    7346:            "loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in",

### Call 73

Command:
    tail -30 /tmp/596-other.txt | grep -E "FAILED|passed|failed"
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    FAILED tests/test_land.py::test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed
    FAILED tests/test_factory_docs.py::test_the_readme_names_every_run_record - A...
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out
    FAILED tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[train]
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - ...
    7 failed, 2538 passed in 144.03s (0:02:24)

### Call 74

Command:
    sed -n 7150,7360p tests/test_train.py
Exit: 0
Output:
        _begin(root, capsys, "person")
        rows.append(drive_train(factory, root, capsys, builder=_undoing, **ending))

        said = ("loop: the same failure again in 002-bb/build/land-1.gate.md attempt",
                "patch round 1 stopped: loop: a finding kept again: behaviour: bb.txt:1: say more",
                "loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in",
                "loop: patch round 2 undoes patch round 1 in bb.txt: alpha line")  # fmt: skip
        rounds = (1, 1, 1, 2)
        for readings, words, n in zip(rows, said, rounds, strict=True):
            last = readings[-1]
            assert (last["next"], last["change"], last.get("cause")) == ("eject", "002-bb", "patch")
            assert words in last["reason"], last["reason"]
            asks = list(_folder(Path(last["worktree"])).glob("build/patch-*.ask.md"))
            assert len(asks) == n, (words, asks)


    @needs_uv
    @pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    @pytest.mark.real_processes
    def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:

### Call 75

Command:
    grep -E "^E  " /tmp/596-other.txt | head -40
Exit: 0
Stages: 0 0
Output:
    E           assert ('marshal', '001-first') == ('commit', '001-first')
    E
    E             At index 0 diff: 'marshal' != 'commit'
    E             Use -v to get more diff
    E       AssertionError: the README's tree leaves out ['MARSHAL_CHECKED (runs/marshal-<k>.checked.md)', 'MARSHAL_REPLY (runs/marshal-<k>.md)']
    E       assert not ['MARSHAL_CHECKED (runs/marshal-<k>.checked.md)', 'MARSHAL_REPLY (runs/marshal-<k>.md)']
    E       AssertionError: ['train._act reads the state: list it', 'train._change_said reads the state: list it', 'train._fault_refusal reads the...ds the state: list it', 'train._order_live reads the state: list it', 'train._reds_said reads t
    E       assert not ['train._act reads the state: list it', 'train._change_said reads the state: list it', 'train._fault_refusal reads the...ds the state: list it', 'train._order_live reads the state: list it', 'train._reds_said reads the st
    E       AssertionError: {'under_way': True, 'next': 'marshal', 'change': '001-checked', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278...n/T/pytest-of-<term>/pytest-1153/popen-gw2/test_a_batch_with_checks_a_not0/host/.claude/work
    E       assert ('marshal' == 'commit'
    E
    E         - commit
    E         + marshal)
    E       AssertionError: factory.py calls these in train.py; they should stay: ['marshal_prompt']
    E       assert not ['marshal_prompt']
    E       AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}
    E
    E         Extra items in the left set:
    E         'marshal'
    E         Use -v to get more diff

### Call 76

Command:
    grep -n "def test_no_reader_of_either_state_is_left_out" -A40 tests/test_train_lifecycle.py | head -60; grep -n "def test_the_line_between_script_and_module_holds" -B10 -A30 tests/test_modules.py | head -60
Exit: 0
Stages: 0 0
Output:
    1352-    called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
    1353-    should_move = []
    1354-    for name, node in _functions(script_tree).items():
    1355-        if name not in called_by_module or name in called_beside:
    1356-            continue
    1357-        rest = [n for n in script_tree.body if n is not node]
    1358-        if not any(name in _named(n) for n in rest):
    1359-            should_move.append(name)
    1360-    assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    1361-
    1362-
    1363-@pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    1364-def test_the_modules_are_loaded_by_path(
    1365-    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    1366-) -> None:
    1367-    """R4: the script loads the module by its path, never by an import or a `sys.path` edit,
    1368-    which `uv run --script` and the tests would each resolve differently."""
    1369-    source = script.read_text(encoding="utf-8")
    1370-    tree = ast.parse(source)
    1371-    imported = {

### Call 77

Command:
    grep -B5 "Extra items in the left set:" /tmp/596-other.txt | grep -E "^tests|def test|____" ; grep -n "_ test_\|^____" /tmp/596-other.txt | head; grep -n "^TRAIN_READERS\|^MEMBER_READERS\|^PASSES_ON\|^SCHEDULES" -A3 tests/test_train_lifecycle.py
Exit: 0
Output:
    232:_______________ test_a_person_step_is_never_an_acceptance_check ________________
    536:MEMBER_READERS = {
    537-    "run_records.member_state": (
    538-        lambda root, run: records.member_state(factory.read_train(root), NAME),
    539-        {None: None, "live": "live", "landed": "landed", "ejected": "ejected",
    --
    683:TRAIN_READERS = {
    684-    "run_records.train_state": (lambda root, run: _train_state(root), {
    685-        None: None, "under way": "under way", "running": "running",
    686-    }),
    --
    767:PASSES_ON = {
    768-    "run_records.in_train": "whether a landing's own record gives it a place in a train",
    769-    "train.run_lock": "takes the run lock, or tries it for `train_running()`",
    770-    "board._entry": "puts `in_train()` on the card, for `_mark_loops()`",
    --
    783:SCHEDULES = {
    784-    "train._train_reading": "names the next step, over the live changes in order",
    785-    "train._train_gate": "whether the tip's gate is reused, or named",
    786-    "train._named_gate": "the prefix of live changes to gate, and the one at fault",

### Call 78

Command:
    sed -n 760,862p tests/test_train_lifecycle.py; sed -n 232,260p /tmp/596-other.txt
Exit: 0
Output:
            `command`, and the train's steps are the ones they were, with 555's `wait` and 581's patch
            round beside them."""
            root = _repo(tmp_path)
            tree = _stepped(root, "stepped")
            folder = _folder(tree)
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            entry = batch["batch"][0]
            assert entry["checks"] == [] and entry["person"] == [STEP]
            assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
            assert factory.landing._checks_now(folder, tree)[0] == []
            assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
    >       assert set(factory.train.RUN_STEPS) == {
                "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
                "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
                "patch-arbitrate", "patch-mend", "patch-end",
            }  # fmt: skip
    E       AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}
    E
    E         Extra items in the left set:
    E         'marshal'

### Call 79

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out 2>&1 | grep -oE "train\.[a-z_]+ reads the state" | sort -u; sed -n 226,236p tests/test_modules.py; grep -n "('marshal', '001-first') == ('commit'\|== (\"commit\"\|\"commit\"" tests/test_land.py | head
Exit: 0
Stages: 0 0
Output:
        "cmd_train",
        "_train_fail",
        "_train_took_part",
        "_train_begin",
        "_train_reading",
        "_train_command",
        "_train_waits",
        "train_gating",
        "_train_gate",
        "_train_eject",
    447:    _git(root, "commit", "-q", "-m", "init")
    504:        assert (out["next"], out["change"]) == ("commit", tree.name), out
    578:    _git(root, "commit", "-q", "-m", "a gate")
    583:    _git(root, "commit", "-q", "-m", "main moves on")
    611:    _git(root, "commit", "-q", "-m", "main moves on")
    639:    _git(root, "commit", "-q", "-m", "park")
    643:    _git(root, "commit", "-q", "-m", "main moves on")
    763:    _git(root, "commit", "-q", "-m", "config")
    1600:        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    1996:    _git(tree, "commit", "-q", "-m", "by hand")

### Call 80

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out 2>&1 | grep -oE "'train\.[A-Za-z_]+ reads the state[^']*'" | sort -u; sed -n 480,510p tests/test_land.py
Exit: 0
Output:
        which conflicts; the rebase is left for the landing agent, its resolution is reviewed again at
        the run's depth, and both close in order. Each commit says who passed the gate, and nothing is
        left behind."""
        root = _repo(tmp_path)
        first, second = _ready(root, "first", "first's one"), _ready(root, "second", "second's one")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and [c["change"] for c in batch["batch"]] == [first.name, second.name]
        assert batch["clear"] is True, batch
        assert [c["impact"] for c in batch["batch"]] == ["minor", "minor"]

        _train(root, capsys, [first, second])
        for tree in (first, second):
            code, out = _run(capsys, factory.train.cmd_train, root)
            assert (out["next"], out["change"]) == ("commit", tree.name), out
            code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "auto")
            assert (code, out["state"]) == (0, "committed"), out
            assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert (out["next"], out["change"]) == ("stack", second.name), "the first never moved"
        assert out["onto"] == _git(first, "rev-parse", "HEAD")

### Call 81

Command:
    grep -n "def test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone" -A60 tests/test_land.py | grep -n "commit\|train\.cmd_train" | head
Exit: 0
Stages: 0 0 0
Output:
    7:4637-    register, `How to recover:` in the commit."""
    36:4666-    # change committed, stacked (each numbered locally conflicts on `.sdlc/last-id` alone, which
    39:4669-    assert readings[0]["next"] == "commit" and readings[0]["before"] == ["accept"], readings[0]

### Call 82

Command:
    sed -n 4660,4675p tests/test_land.py
Exit: 0
Output:
        question = batch["details"]
        for clause in ("its acceptance checks run as shown", "undone notes carried or dropped",
                       "with how to recover shown"):  # fmt: skip
            assert clause in question, question

        # The person's yes; then the train, as the skill's Step 3 runs it: the checks first, each
        # change committed, stacked (each numbered locally conflicts on `.sdlc/last-id` alone, which
        # settles itself), reviewed as stacked, and closed in order.
        readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
        assert readings[0]["next"] == "commit" and readings[0]["before"] == ["accept"], readings[0]

        log = _git(root, "log", "--format=%s", "--first-parent", "main").splitlines()
        for tree in (checked, deployed):
            assert f"Close {tree.name}" in log
        entries = sdlc.inbox_entries(root)
        assert [(e["status"], e["title"]) for e in entries] == [("idea", "Page the list")]

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old[:70], s.count(old))
            s = s.replace(old, new)
        p.write_text(s)
    edit("tests/test_land.py", [
    ('''    readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
        assert readings[0]["next"] == "commit" and readings[0]["before"] == ["accept"], readings[0]''',
    '''    readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
        assert (readings[0]["next"], readings[0]["why"]) == ("marshal", "plan"), readings[0]  # 596
        assert readings[1]["next"] == "commit" and readings[1]["before"] == ["accept"], readings[1]'''),
    ('''    _train(root, capsys, [first, second])
        for tree in (first, second):
            code, out = _run(capsys, factory.train.cmd_train, root)
            assert (out["next"], out["change"]) == ("commit", tree.name), out''',
    '''    _train(root, capsys, [first, second])
        # The marshal's plan first (596 R6): with no reply, the next reading keeps this order.
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert (out["next"], out["change"], out["why"]) == ("marshal", first.name, "plan"), out
        for tree in (first, second):
            code, out = _run(capsys, factory.train.cmd_train, root)
            assert (out["next"], out["change"]) == ("commit", tree.name), out'''),
    ('''        "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
            "patch-arbitrate", "patch-mend", "patch-end",
        }  # fmt: skip''', '''        "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
            "patch-arbitrate", "patch-mend", "patch-end", "marshal",
        }  # fmt: skip'''),
    ])
    edit("tests/test_modules.py", [
    ('''TRAIN_NAMES = {
        "cmd_train",''', '''TRAIN_NAMES = {
        "cmd_train",
        # 596: the marshal's prompt, which `agent --task marshal` sends.
        "marshal_prompt",'''),
    ])
    edit("tests/test_train_lifecycle.py", [
    ('''    "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",''',
    '''    "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",
        "train._act": "acts on the marshal's checked ruling over the live changes (596)",
        "train._order_live": "puts the marshal's order in the live changes' places",
        "train._change_said": "a live change's line in the marshal's prompt",
        "train._reds_said": "the live changes' earlier reds, for the marshal's fault call",'''),
    ])
    EOF
    grep -n "and 581's patch round beside them" tests/test_land.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 84

Command:
    grep -n "with 555's \`wait\` and 581's patch round" -A2 tests/test_land.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 85

Command:
    grep -n "581's patch round beside" tests/test_land.py; grep -n "round beside them" tests/test_land.py
Exit: 0
Output:
    1592:    round beside them."""

### Call 86

Command:
    sed -n 1589,1593p tests/test_land.py
Exit: 0
Output:
    def test_a_person_step_is_never_an_acceptance_check(tmp_path, capsys) -> None:
        """250 R10: a step is never a check: not among `checks`, not run by `accept` or the loop, no
        `command`, and the train's steps are the ones they were, with 555's `wait` and 581's patch
        round beside them."""
        root = _repo(tmp_path)

### Call 87

Command:
    grep -n "^NAME = \|^INTENT = " -A3 tests/test_prompts.py | head; sed -n 600,625p tests/test_prompts.py; grep -n "def read_gate_file" -A5 plugins/factory/scripts/factory.py | head; grep -rn "GATE: FAIL" tests/test_train.py | head -3
Exit: 0
Stages: 0 0
Output:
        "land-arbitrate": _land_arbitrate,
        "land-checks": _land_checks,
        "land-mend-arbiter": lambda c: _land_mend(c, "arbiter"),
        "land-mend-verdict": lambda c: _land_mend(c, "code"),
        "land-mend-evidence": lambda c: _land_mend(c, "behaviour"),
        "patch": lambda c: _patch(c, "patch", "builder"),
        "patch-fix": lambda c: _patch(c, "patch-fix", "builder"),
        "patch-review": lambda c: _patch(c, "patch-review", "code"),
        "patch-train": lambda c: _patch(c, "patch", "builder", ask=TRAIN_GATE_ASK, train=True),
        "patch-review-train": lambda c: _patch(
            c, "patch-review", "code", ask=TRAIN_KEPT_ASK, train=True, next="check"
    5563:def read_gate_file(path: Path) -> dict | None:
    5564-    """A gate file's attempts, oldest first, or None when there is none: each its verdict, build,
    5565-    exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
    5566-    check's attempt, `land_rest` for a landing's remainder, `bisect` for a bisected train prefix's
    5567-    `bisect_check`, else `full`), the tree it ran on (`worktree`), its changed paths' digest
    5568-    (`changed`), the attempt it stands on (`reused`), each None when absent (484 R1), the red
    tests/test_train.py:1422:    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
    tests/test_train.py:5541:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    tests/test_train.py:5593:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    old = '''def _land_checks(c: Case) -> str:'''
    new = '''def _marshal(c: Case, why: str) -> str:
        """596 R4: the marshal's call on this change in a train of three, one of them landed: the
        plan, or a red tip's fault call with the red's output and an earlier red of 007's own."""
        names = ["007-keep-tabs", NAME, "009-trim-logs"]
        for name in names:
            folder = c.root / ".sdlc" / "work" / name
            folder.mkdir(parents=True, exist_ok=True)
            if name != NAME:
                (folder / "intent.md").write_text(f"# {name[:3]} — {name[4:]}\\n", encoding="utf-8")
        (c.root / ".sdlc" / "work" / "007-keep-tabs" / "build").mkdir()
        (c.root / ".sdlc" / "work" / "007-keep-tabs" / "build" / "round-1.gate.md").write_text("")
        red = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 2}
        calls = [{"k": 1, "why": "plan", "change": "007-keep-tabs", "failure": None,
                  "ruling": "CONTINUE", "outcome": "acted"}]  # fmt: skip
        calls.append({"k": 2 if why == "fault" else 1, "why": why, "change": NAME, "outcome": None,
                      "failure": f"gate {red['file']} attempt 2" if why == "fault" else None,
                      "ruling": None, **({"red": red} if why == "fault" else {})})  # fmt: skip
        if why == "plan":
            calls = calls[1:]
        state = {
            "base": "main", "order": ["006-landed", *names],
            "changes": {
                "006-landed": {"worktree": str(c.root), "landed": "abc"},
                **{n: {"worktree": str(c.root), "depends_on": ["007"] if n == NAME else []}
                   for n in names},
            },
            "marshal": {"plan": "settled", "calls": calls},
            "failures": [{"key": f"gate {red['file']} attempt 1", "cause": "gate", "hit": NAME,
                          "after": None}] if why == "fault" else [],
        }  # fmt: skip
        tails = {"round-1.gate.md": ["FAILED tests/test_tabs.py::test_keep"]}
        c.mp.setattr(factory, "read_train", lambda root: state)
        c.mp.setattr(factory, "_changed_paths", lambda tree, base: ["src/a.py", "README.md"])
        c.mp.setattr(factory.train, "_size_said", lambda tree, base: "+12 -3")
        c.mp.setattr(factory, "vouched", lambda root, folder, path: True)
        c.mp.setattr(factory, "read_gate_file", lambda path: {"attempts": [
            {"verdict": "FAIL", "tail": tails.get(path.name, ["FAILED tests/test_a.py::test_one"])},
            {"verdict": "FAIL", "tail": ["FAILED tests/test_a.py::test_one", "1 failed"]},
        ]})  # fmt: skip
        lines = [{"id": "I1", "words": "land 007 before the others"}]
        c.mp.setattr(factory, "open_instructions", lambda root, base=None: (lines, []))
        planned = factory._land_task(c.root, c.folder, "marshal", "marshal")
        assert not isinstance(planned, str), planned
        return planned[0]


    def _land_checks(c: Case) -> str:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    "land-checks": _land_checks,
    '''
    new = '''    "land-checks": _land_checks,
        "marshal-plan": lambda c: _marshal(c, "plan"),
        "marshal-fault": lambda c: _marshal(c, "fault"),
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "marshal" 2>&1 | grep -E "^E |passed|failed|recorded" | head
Exit: 0
Stages: 1 0 0
Output:
    __________ test_every_prompt_matches_its_recorded_copy[marshal-fault] __________
        def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
            """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    >       _check_recorded(told, RECORDED / f"{name}.txt", record)
        def _check_recorded(told: str, path: Path, record: bool) -> None:
            """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    >           pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
    E           Failed: recorded marshal-fault.txt: review it in the diff, then run again unrecorded
    __________ test_every_prompt_matches_its_recorded_copy[marshal-plan] ___________

### Call 89

Command:
    ls tests/prompts/ | grep marshal; cat tests/prompts/marshal-fault.txt; echo ======; cat tests/prompts/marshal-plan.txt
Exit: 0
Output:
    The person's open instructions: I1: land 007 before the others.

    Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line.======
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. A landing train of 3 live changes is about to stack them, and you plan its order, before anything is stacked or gated (call 1, filed on 008-reopen-drafts). Put first the changes

    The train's order, each change's place in it: 006-landed (landed), 007-keep-tabs (live), 008-reopen-drafts (live), 009-trim-logs (live).

    Each live change, its size outside the change folders since its merge base, its paths, its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
    - 007-keep-tabs: 007 — keep-tabs. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 008-reopen-drafts, 009-trim-logs. Depends on: none. Sensitive: none.
    - 008-reopen-drafts: 008 — Reopen saved drafts. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 007-keep-tabs, 009-trim-logs. Depends on: 007-keep-tabs. Sensitive: none.
    - 009-trim-logs: 009 — trim-logs. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 007-keep-tabs, 008-reopen-drafts. Depends on: none. Sensitive: none.

    Every earlier call in this train, with its ruling and its outcome: none.

    Every failure the train recorded, with who broke whom (`after` is the change whose patch round was amended most recently before it): none.

    The person's open instructions: I1: land 007 before the others.

    Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line.

### Call 90

Command:
    uv run --group dev pytest -q -n 8 tests/test_prompts.py tests/test_modules.py tests/test_train_lifecycle.py tests/test_land.py::test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone tests/test_land.py::test_a_person_step_is_never_an_acceptance_check 2>&1 | grep -E "^E  |FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['train._fault_refusal reads the state: list it', 'train._marshal_due reads the state: list it', 'train.marshal_check ...s the state: list it', 'train.marshal_prompt reads the state: list it', 'train.order_refusal re
    E       assert not ['train._fault_refusal reads the state: list it', 'train._marshal_due reads the state: list it', 'train.marshal_check ...s the state: list it', 'train.marshal_prompt reads the state: list it', 'train.order_refusal reads t
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out
    1 failed, 361 passed in 18.85s

### Call 91

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out 2>&1 | grep -oE "train\.[A-Za-z_]+ reads the state" | sort -u
Exit: 0
Stages: 1 0 0
Output:
    train._fault_refusal reads the state
    train._marshal_due reads the state
    train.marshal_prompt reads the state
    train.order_refusal reads the state

### Call 92

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 1.21s

### Call 93

Command:
    grep -n "depends_on" tests/intents.py | head -5; grep -n "^def write" -A10 tests/intents.py | head -15
Exit: 0
Stages: 0 0
Output:
    41:def write(path: Path, origin: str = "self") -> Path:
    42-    """Rewrite the intent at `path` as `written()` gives it; `path` back."""
    43-    path.write_text(written(path.read_text(encoding="utf-8"), origin), "utf-8", newline="\n")
    44-    return path

### Call 94

Command:
    cat > /tmp/596-tests-a.py <<'EOF'


    def _ruling(**by_why):
        """A stand-in marshal: its reply to each call by the call's `why` (`RULING: CONTINUE` for any
        other), each reading it answered kept in `.seen`. A value that is a list answers each call of
        that why in turn, its last again after."""
        seen: list[dict] = []

        def marshal(reading: dict) -> str | None:
            seen.append(reading)
            said = by_why.get(reading["why"], "RULING: CONTINUE\nWHY: as the rule says\n")
            if isinstance(said, list):
                k = sum(r["why"] == reading["why"] for r in seen)
                said = said[min(k, len(said)) - 1]
            return said

        marshal.seen = seen
        return marshal


    def _checked(tree: Path, k: int) -> str:
        """Call `k`'s checked record in change `tree`'s folder (596 R14)."""
        path = _folder(tree) / factory.run_records.marshal_path(k, checked=True)
        assert factory.vouched(tree, _folder(tree), path), path
        return path.read_text(encoding="utf-8")


    def _depends(tree: Path, on: str) -> None:
        """Change `tree`'s intent says it depends on change `on`."""
        intent = _folder(tree) / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("\nstage:", f"\ndepends_on: [{on}]\nstage:", 1)
        intent.write_text(text, encoding="utf-8", newline="\n")


    @needs_uv
    def test_a_train_of_one_never_calls_the_marshal(tmp_path, capsys, monkeypatch) -> None:
        """596 R5: a train of one lands as today, its plan never due and no marshal session started;
        nor does one where begin left all but one change out."""
        root, trees = _three(tmp_path, check="true", n=1)
        calls = fake_claude(tmp_path, monkeypatch)
        _begin(root, capsys)
        assert factory.read_train(root)["marshal"]["plan"] is None
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done"), out["landed"]) == (0, True, [trees[0].name]), out
        assert not [c for c in calls() if c["agent"] == "marshal"], calls()
        assert out["marshal"] == [], out


    @needs_uv
    def test_the_marshals_plan_sets_the_stack_order(tmp_path, capsys) -> None:
        """596 R6: the first reading of a train of three names `marshal` (`why: plan`) on its first
        live change, before any commit or stack; an `ORDER` that passes the checks becomes the
        train's order, and the changes stack, gate and close in it."""
        root, trees = _three(tmp_path, check="true")
        names = [t.name for t in trees]
        _begin(root, capsys)
        marshal = _ruling(plan="RULING: ORDER 003, 001-aa, 2\nWHY: cc is smallest\n")
        readings = drive_train(factory, root, capsys, marshal=marshal)
        first = readings[0]
        assert (first["next"], first["change"], first["why"]) == ("marshal", names[0], "plan")
        assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
        assert readings[1]["marshal"][0]["outcome"] == "acted", readings[1]
        assert readings[1]["order"] == [names[2], names[0], names[1]], readings[1]
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [
            names[2], names[0], names[1]
        ], readings[-1]
        closes = [s for s in _first_parent(root) if s.startswith("Close ")]
        assert closes == [f"Close {n}" for n in (names[1], names[0], names[2])], closes
        assert "OUTCOME: acted" in _checked(trees[0], 1)
        assert "RULING: ORDER 003, 001-aa, 2" in _checked(trees[0], 1)


    def _plan_refused(tmp_path: Path, capsys, ruling: str, n: int = 3) -> tuple[list[dict], list[Path]]:
        root, trees = _three(tmp_path, check="true", n=n)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=ruling),
                               until=lambda r: r["next"] == "commit")  # fmt: skip
        return readings, trees


    @needs_uv
    def test_a_plan_that_breaks_a_dependency_is_refused(tmp_path, capsys, monkeypatch) -> None:
        """596 R7: an `ORDER` putting a change before the live change it depends on keeps
        `land-check`'s order, its reason in the reading's `marshal` field, in the loop's exit JSON and
        in the call's checked record, and the train goes on and lands."""
        root, trees = _three(tmp_path, check="true", n=2)
        _depends(trees[1], "001")
        calls = fake_claude(tmp_path, monkeypatch, {
            "marshal": {"reply": "RULING: ORDER 002, 001\nWHY: bb first\n"},
        })  # fmt: skip
        _begin(root, capsys)
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name, trees[1].name], "land-check's order"
        [said] = out["marshal"]
        why = f"ORDER puts {trees[1].name} before {trees[0].name}, which it depends on"
        assert (said["why"], said["outcome"]) == ("plan", f"fell back: {why}"), said
        assert [c["agent"] for c in calls()].count("marshal") == 1
        shown = _git(root, "show", f"{_closes(root)[trees[0].name]}:.sdlc/work/{trees[0].name}/"
                     "runs/marshal-1.checked.md")  # fmt: skip
        assert f"OUTCOME: fell back: {why}" in shown, shown


    @needs_uv
    def test_a_plan_that_adds_or_drops_a_change_is_refused(tmp_path, capsys) -> None:
        """596 R7: an `ORDER` naming a change outside the batch the yes covered, leaving a live change
        out, or naming one twice, keeps `land-check`'s order and says why."""
        readings, trees = _plan_refused(tmp_path, capsys, "RULING: ORDER 003, 001, 004\nWHY: x\n")
        said = readings[1]["marshal"][0]
        assert said["outcome"] == "fell back: ORDER names 004, which isn't a change the yes covered"
        assert readings[1]["order"] == [t.name for t in trees], readings[1]
        state = factory.read_train(trees[0].parents[2])
        refusal = factory.train.order_refusal
        cfg = factory.load_config(trees[0].parents[2])[0]
        assert refusal(cfg, state, ["001", "002"]) == f"ORDER leaves out {trees[2].name}, which is live"
        assert refusal(cfg, state, ["1", "2", "3", "001"]) == f"ORDER names {trees[0].name} twice"
        assert refusal(cfg, state, ["3", "1", "2"]) is None


    @needs_uv
    def test_a_plan_past_the_batch_limit_is_refused(tmp_path, capsys) -> None:
        """596 R7: an `ORDER` holding more changes than the base branch's `[land] batch` is refused,
        and the train lands in `land-check`'s order."""
        root, trees = _three(tmp_path, check="true", n=2)
        (root / ".sdlc" / "factory.toml").write_text("[land]\nbatch = 1\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a batch of one")
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan="RULING: ORDER 2, 1\n"))
        said = readings[1]["marshal"][0]
        assert said["outcome"] == "fell back: ORDER holds 2 changes, past [land] batch = 1", said
        assert readings[-1]["landed"] == [t.name for t in trees], readings[-1]


    @needs_uv
    def test_a_train_from_before_the_marshal_lands_as_before(tmp_path, capsys) -> None:
        """596 R19: a train state written before the marshal, with no `marshal`, `failures` or
        `depends_on` keys, reads as nothing pending: no call is made, even on a red tip, and it lands
        as before."""
        root, trees = _three(tmp_path, check="test ! -f bb.txt")
        _begin(root, capsys, "autopilot") if False else _begin(root, capsys)
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        for key in ("marshal", "failures"):
            state.pop(key)
        for mine in state["changes"].values():
            mine.pop("depends_on")
        path.write_text(json.dumps(state), encoding="utf-8")
        marshal = _ruling()
        readings = drive_train(factory, root, capsys, marshal=marshal, builder=_removing("bb.txt"))
        assert not marshal.seen and not any(r["next"] == "marshal" for r in readings)
        assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
        assert "marshal" not in json.dumps(readings[-1]["changes"])
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 95

Command:
    python3 - <<'EOF'
    from pathlib import Path
    t = Path("/tmp/596-tests-a.py").read_text()
    t = t.replace('''    _begin(root, capsys, "autopilot") if False else _begin(root, capsys)
    ''', '''    _begin(root, capsys)
    ''')
    t = t.replace('''def _depends(tree: Path, on: str) -> None:''', '''def _removing(path: str):
        """A patch builder that deletes `path` from the change's worktree: the red's fix."""

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            (tree / path).unlink(missing_ok=True)
            return f"Removed {path}.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"

        return builder


    def _depends(tree: Path, on: str) -> None:''')
    p = Path("tests/test_train.py")
    p.write_text(p.read_text() + t)
    EOF
    uv run --group dev pytest -q -n 6 tests/test_train.py -k "train_of_one_never or plan_sets_the_stack or breaks_a_dependency or adds_or_drops or past_the_batch or from_before_the_marshal" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'call': 1, 'why': 'plan', 'change': '001-aa', 'failure': None, ...}
    E       assert 'fell back: i...ne that reads' == 'fell back: O...nd] batch = 1'
    E
    E         - fell back: ORDER holds 2 changes, past [land] batch = 1
    E         + fell back: its reply holds no RULING: line that reads
    E       AssertionError: land-check's order
    E       assert ['002-bb', '001-aa'] == ['001-aa', '002-bb']
    E
    E         At index 0 diff: '002-bb' != '001-aa'
    E         Use -v to get more diff
            assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1162/popen-gw1/test_the_marshals_plan_sets_th0/host/.claude/w
    E       assert 'fell back: i...ne that reads' == 'acted'
    E
    E         - acted
    E         + fell back: its reply holds no RULING: line that reads
    FAILED tests/test_train.py::test_a_plan_past_the_batch_limit_is_refused - Ass...
    FAILED tests/test_train.py::test_a_plan_that_breaks_a_dependency_is_refused
    FAILED tests/test_train.py::test_the_marshals_plan_sets_the_stack_order - Ass...
    3 failed, 3 passed in 12.70s

### Call 96

Command:
    grep -n "depends_on\|^stage" tests/intents.py templates/intent.md | head
Exit: 0
Stages: 0 0
Output:
    templates/intent.md:6:stage: plan
    templates/intent.md:10:depends_on:

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    text = intent.read_text(encoding="utf-8").replace("\\nstage:", f"\\ndepends_on: [{on}]\\nstage:", 1)
        intent.write_text(text, encoding="utf-8", newline="\\n")'''
    new = '''    text = re.sub(r"(?m)^depends_on:.*$", f"depends_on: [{on}]", intent.read_text("utf-8"), 1)
        intent.write_text(text, encoding="utf-8", newline="\\n")'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old = '''RULING_CHANGE_RE = re.compile(r"^\\d{3,}(?:-[a-z0-9][a-z0-9-]*)?$")'''
    assert s.count(old) == 1
    s = s.replace(old, '''RULING_CHANGE_RE = re.compile(r"^\\d+(?:-[a-z0-9][a-z0-9-]*)?$")''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 6 tests/test_train.py -k "train_of_one_never or plan_sets_the_stack or breaks_a_dependency or adds_or_drops or past_the_batch or from_before_the_marshal or shapes_agents" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
            assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '003-cc', 'worktree': '<tmp>/pytest-of-<user>/pytest-1164/popen-gw2/test_the_marshals_plan_sets_th0/host/.claude/w
    E       assert ['001-aa', '002-bb', '003-cc'] == ['003-cc', '001-aa', '002-bb']
    E
    E         At index 0 diff: '001-aa' != '003-cc'
    E         Use -v to get more diff
    FAILED tests/test_train.py::test_the_marshals_plan_sets_the_stack_order - Ass...
    1 failed, 6 passed in 12.80s

### Call 98

Command:
    uv run --group dev pytest -q -n 6 tests/test_train.py -k "train_of_one_never or plan_sets_the_stack or breaks_a_dependency or adds_or_drops or past_the_batch or from_before_the_marshal or shapes_agents" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
            assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
    E       AssertionError: PosixPath('<tmp>/pytest-of-<user>/pytest-1167/popen-gw2/test_the_marshals_plan_sets_th0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/runs/marshal-1.checked.md'
    E       assert False
    E        +  where False = <function vouched at 0x10808cfe0>(PosixPath('<tmp>/pytest-of-<user>/pytest-1167/popen-gw2/test_the_marshals_plan_sets_th0/host/.claude/worktrees/001-aa'), Posix
    E        +    where <function vouched at 0x10808cfe0> = factory.vouched
    E        +    and   PosixPath('<tmp>/pytest-of-<user>/pytest-1167/popen-gw2/test_the_marshals_plan_sets_th0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa') = _folder(PosixPath('/privat
    FAILED tests/test_train.py::test_the_marshals_plan_sets_the_stack_order - Ass...
    1 failed, 6 passed in 11.22s

### Call 99

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''def _checked(tree: Path, k: int) -> str:
        """Call `k`'s checked record in change `tree`'s folder (596 R14)."""
        path = _folder(tree) / factory.run_records.marshal_path(k, checked=True)
        assert factory.vouched(tree, _folder(tree), path), path
        return path.read_text(encoding="utf-8")'''
    new = '''def _checked(root: Path, name: str, k: int) -> str:
        """Call `k`'s checked record in change `name`'s folder (596 R14), vouched, from its worktree
        while it has one, else from its landed commit."""
        rel = factory.run_records.marshal_path(k, checked=True).as_posix()
        tree = root / ".claude" / "worktrees" / name
        if tree.is_dir():
            text = (_folder(tree) / rel).read_text(encoding="utf-8")
        else:
            text = _git(root, "show", f"{_closes(root)[name]}:.sdlc/work/{name}/{rel}") + "\\n"
        assert factory.vouched_text(root, root / ".sdlc" / "work" / name, rel, text), text
        return text'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    s = s.replace('''    assert "OUTCOME: acted" in _checked(trees[0], 1)
        assert "RULING: ORDER 003, 001-aa, 2" in _checked(trees[0], 1)''', '''    checked = _checked(root, names[0], 1)
        assert "OUTCOME: acted" in checked and f"RULING: ORDER {names[2]}, {names[0]}" in checked''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_the_marshals_plan_sets_the_stack_order 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
            assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
    E       AssertionError: assert ('OUTCOME: acted' in 'CALL: 1 plan 001-aa\nFAILURE: none\nRULING: ORDER 003, 001-aa, 2\nWHY: cc is smallest\nOUTCOME: acted\n' and 'RULING: ORDER 003-cc, 001-aa' in 'CALL: 1 plan 001-aa\nFAILURE: none\nRULING:
    1 failed in 8.33s

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    assert "OUTCOME: acted" in checked and f"RULING: ORDER {names[2]}, {names[0]}" in checked'''
    assert s.count(old) == 1
    s = s.replace(old, '''    assert "RULING: ORDER 003, 001-aa, 2\\n" in checked and "OUTCOME: acted\\n" in checked''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_the_marshals_plan_sets_the_stack_order 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 7.87s

### Call 101

Command:
    grep -n "cmd_instruct(" tests/*.py | head -3; grep -n "^def cmd_instruct" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    8640-    (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
    8641-    plugin and the file's text whole, so the session needs no `Read` of it; one it can't read
    8642-    gives the line telling the session to read it again, with the problem (508 R14). Then, inside
    8643-    git, the open lines in rank order, each led by its name with its words indented beneath, or
    --
    8676:def cmd_instruct_close(root: Path, ident: str) -> int:
    8677-    """`instruct --close S<n>` (434 R5): append a `close` row, `why: said`, for an open line;
    8678-    refused, writing nothing, in an agent's session, or for an id with no line or one closed."""
    8679-    if why := _agent_refusal("instruct --close"):
    8680-        return emit({"refusals": [why]}, 1)
    8681-
    8682-    def refuse(rows: list[dict]) -> str | None:
    --
    8699:def cmd_instruct_list(root: Path) -> int:
    8700-    """`instruct --list` (434 R7): every open line, as JSON, and any problem reading the ledger.
    8701-    Writes nothing and takes no lock."""
    8702-    lines, problems = open_instructions(root)
    8703-    return emit({"instructions": lines, "problems": problems})
    8704-
    8705-

### Call 102

Command:
    git status --short && git diff --stat | tail -1 && wc -l .sdlc/work/596-marshal-plans-the-train/spec.md
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/train.py
     M scripts/run_records.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
     M tests/train_driver.py
    ?? .sdlc/work/596-marshal-plans-the-train/
    ?? plugins/factory/agents/marshal.md
    ?? plugins/factory/prompts/marshal.md
    ?? tests/prompts/marshal-fault.txt
    ?? tests/prompts/marshal-plan.txt
     10 files changed, 1017 insertions(+), 45 deletions(-)
         493 .sdlc/work/596-marshal-plans-the-train/spec.md

### Call 103

Command:
    grep -n "_worktree_print" plugins/factory/scripts/*.py | head; grep -n "the marshal (596)" -n plugins/factory/scripts/train.py
Exit: 0
Output:
    plugins/factory/scripts/train.py:278:def _worktree_print(tree: Path, folder: Path) -> str | None:
    plugins/factory/scripts/train.py:319:    print (`failed_print`, `_worktree_print()`) and whether a rebase was under way
    plugins/factory/scripts/train.py:326:    mine.update(failed=why, failed_print=_worktree_print(root, folder),
    plugins/factory/scripts/train.py:976:            now = _worktree_print(tree, folder) if mine.get("failed_print") else None
    2068:# ---------------------------------------------------------------- the marshal (596)

### Call 104

Command:
    grep -n "^def test_the_marshal_runs_on_opus" tests/test_train.py && wc -l tests/test_train.py
Exit: 0
Output:
    7507:def test_the_marshal_runs_on_opus_unless_models_says(tmp_path) -> None:
        7718 tests/test_train.py

### Call 105

Command:
    grep -n "^def fake_claude\|^from\|^import\|^def _three\|^def _begin\|^def _loop\|^def _folder\|^def _closes" tests/test_train.py tests/train_driver.py tests/conftest.py | head -40; grep -n "session-id\|\.sessions" tests/test_train.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/train_driver.py:13:from __future__ import annotations
    tests/train_driver.py:15:import json
    tests/train_driver.py:16:import os
    tests/train_driver.py:17:from pathlib import Path
    tests/train_driver.py:19:from factory_helpers import _recorded
    tests/train_driver.py:316:import json, os, re, subprocess, sys, time
    tests/train_driver.py:317:from pathlib import Path
    tests/train_driver.py:385:def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):
    tests/conftest.py:3:from __future__ import annotations
    tests/conftest.py:5:import json
    tests/conftest.py:6:import os
    2013:    builder = runs / "builder.sessions"
    2021:    assert "--session-id" in argv and "--resume" not in argv, "never a resumed session"
    2026:    assert (runs / "resolver.sessions").read_text(encoding="utf-8").split() == [session]
    2039:    assert not any("resolver.sessions" in d for d in dirty), "the session id went into the commit"
    2040:    committed = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/runs/resolver.sessions")
    2072:    `.sessions` file is written; `--role resolver` is the one it takes."""
    2081:    before = sorted(p.name for p in runs.glob("*.sessions"))
    2085:    assert not calls and sorted(p.name for p in runs.glob("*.sessions")) == before
    7371:    (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

### Call 106

Command:
    git diff tests/train_driver.py
Exit: 0
Output:
                          "patch-mend", "patch-end"):  # fmt: skip
                 _patch_step(factory, root, capsys, out, builder, patch_review, patch_arbitrate)
    @@ -211,6 +219,17 @@ def drive_train(
         raise AssertionError(f"the train didn't finish in {limit} steps: {readings[-1]}")


    +def file_ruling(factory, root: Path, folder: Path, reply: str, text: str) -> Path:
    +    """The marshal's reply `text` filed at `reply` in change `folder`, vouched first, as `agent
    +    --task marshal` files it (596 R3)."""
    +    path = folder / reply
    +    tree = folder.parents[2]
    +    factory._vouch(tree, folder, path, text)
    +    path.parent.mkdir(parents=True, exist_ok=True)
    +    path.write_text(text, encoding="utf-8", newline="\n")
    +    return path
    +
    +
     def _patch_step(factory, root, capsys, out, builder, review, arbitrate) -> None:
         """One step of a patch round the train opened (581), as `RUN_STEPS` names its commands."""
         nxt, tree, num = out["next"], Path(out["worktree"]), out["change"].split("-")[0]

### Call 107

Command:
    git diff plugins/factory/scripts/factory.py | head -250
Exit: 0
Stages: 0 0
Output:
         # The run's first report sets its light panel (569 R2): recorded once, by this task alone.
         if task == "build":
    @@ -11767,7 +11786,8 @@ def cmd_agent(
         arg("id", nargs="?", help="the change; none for autopilot's wave and intent"),
         arg("--task", choices=[*TASKS, *AUTOPILOT_TASKS], required=True),
         arg("--seed", help="the seed an intent is drafted for, for --task intent"),
    -    arg("--role", choices=[*run_records.REVIEWERS, "builder", "approver", "arbiter", "resolver"]),
    +    arg("--role", choices=[*run_records.REVIEWERS, "builder", "approver", "arbiter", "resolver",
    +                           "marshal"]),
         arg("--decision", help="the decided ledger id, for --task decided"),
         arg("--revise", help="the person's revision in decisions.md (R1), for spec"),
         arg("--recheck", action="store_true", help="send a spec draft back once"),
    @@ -12780,7 +12800,8 @@ def deleted_sides(root: Path) -> list[dict]:
     RESOLVE_RECORDS = (
         run_records.COSTS, run_records.LAND_STEP, run_records.LAND_TIMES,
         Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
    -    run_records.MACHINE_WAITS, run_records.MACHINE_USE, run_records.SESSION_STARTS,
    +    Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE,
    +    run_records.SESSION_STARTS,
     )  # fmt: skip

### Call 108

Command:
    grep -n '"purpose"' plugins/factory/scripts/factory.py | head -5; grep -n "^def _run\b\|^def _run(" tests/test_train.py tests/factory_helpers.py
Exit: 0
Output:
    2845:    arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
    11650:        tagged = {"purpose": purpose, "task": task, **where}
    11903:                    {"purpose": "autopilot", "task": task}, effort=effort)  # fmt: skip
    13670:        tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),
    tests/test_train.py:90:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    tests/factory_helpers.py:132:def _run(capsys, fn, *args) -> tuple[int, dict]:

### Call 109

Command:
    cat >> tests/test_train.py <<'EOF'


    def _marshal_called(tmp_path: Path, capsys, n: int = 2) -> tuple[Path, list[Path], dict]:
        """A train of `n` begun and read to its plan's call, the marshal not yet run."""
        root, trees = _three(tmp_path, check="true", n=n)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
        return root, trees, readings[-1]


    @needs_uv
    def test_the_marshal_runs_fresh_and_files_a_vouched_reply(tmp_path, capsys, monkeypatch) -> None:
        """596 R3: `agent <NNN> --task marshal` runs the marshal in a fresh session (`--session-id`,
        never `--resume`) on its own model, files the reply at `runs/marshal-<k>.md` in that change's
        folder, vouched, its session in `runs/marshal.sessions` and its figures in `runs/costs.jsonl`
        with purpose `land`."""
        root, trees, reading = _marshal_called(tmp_path, capsys)
        assert reading["reply"] == "runs/marshal-1.md", reading
        folder = _folder(trees[0])
        calls: list[list[str]] = []
        reply = "RULING: CONTINUE\nWHY: as planned\n"

        def fake(argv: list[str], cwd: Path):
            calls.append(argv)
            return 0, reply, None, {"usd": 0.5, "duration_ms": 700, "turns": 1}, []

        monkeypatch.setattr(factory, "_claude", fake)
        code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
        assert code == 0 and out["role"] == "marshal" and out["model"] == "opus", out
        [argv] = calls
        assert "--session-id" in argv and "--resume" not in argv, "never a resumed session"
        assert argv[argv.index("--agent") + 1] == "sdlc-factory:marshal", argv
        target = folder / "runs" / "marshal-1.md"
        assert target.read_text(encoding="utf-8").startswith(reply)
        assert factory.vouched(trees[0], folder, target), "vouched before it is written"
        runs = folder / "runs"
        assert (runs / "marshal.sessions").read_text(encoding="utf-8").split() == [out["session"]]
        rows = [json.loads(r) for r in (runs / "costs.jsonl").read_text("utf-8").splitlines()]
        mine = [r for r in rows if r["role"] == "marshal"]
        assert [(r["purpose"], r["task"], r["session"]) for r in mine] == [
            ("land", "marshal", out["session"])
        ], mine
        readings = drive_train(factory, root, capsys)
        assert readings[0]["marshal"][0]["outcome"] == "acted", readings[0]
        assert readings[-1]["next"] == "done", readings[-1]


    @needs_uv
    def test_the_marshal_task_is_refused_unless_the_train_named_it(tmp_path, capsys, monkeypatch):
        """596 R3: `agent --task marshal` is refused, starting no session and writing nothing, with no
        train under way, with no call on that change waiting for a reply, once that call has its
        reply, and with `--role` naming anyone but the marshal."""
        calls: list[list[str]] = []
        monkeypatch.setattr(
            factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
        )
        root, trees = _three(tmp_path, check="true", n=2)
        code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
        assert code == 1 and "no train is under way" in out["refusals"][0], out
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
        runs = _folder(trees[1]) / "runs"
        before = sorted(p.name for p in runs.glob("*")) if runs.is_dir() else []
        code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "marshal", None, None)
        assert code == 1 and "names no call on" in out["refusals"][0], out
        assert (sorted(p.name for p in runs.glob("*")) if runs.is_dir() else []) == before
        for role in ("builder", "approver", "resolver"):
            code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", role, None)
            assert code == 1 and "never the" in out["refusals"][0], out
        folder = _folder(trees[0])
        file_ruling(factory, root, folder, "runs/marshal-1.md", "RULING: CONTINUE\n")
        sessions = folder / "runs" / "marshal.sessions"
        code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
        assert code == 1 and "already has its reply" in out["refusals"][0], out
        assert not calls and not sessions.exists(), "no session started"


    @needs_uv
    def test_the_marshal_prompt_carries_the_trains_records(tmp_path, capsys, monkeypatch) -> None:
        """596 R4: the prompt the marshal receives says why it is called and on what; the train's
        order with each change's place; each live change's title, size, paths, overlaps, dependencies
        and sensitive paths; every earlier call with its ruling and outcome; every failure with who
        broke whom; and the open instruction lines."""
        root, trees = _three(tmp_path, check="true", n=3)
        (root / ".sdlc" / "config.toml").write_text(
            (root / ".sdlc" / "config.toml").read_text("utf-8")
            + '\n[review]\nsensitive = ["bb.txt"]\n', encoding="utf-8",
        )  # fmt: skip
        (trees[2] / "aa.txt").write_text("cc's take on aa\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "bb is sensitive")
        _depends(trees[2], "001")
        _begin(root, capsys)
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["failures"] = [{"key": "gate 002-bb/build/land-1.gate.md#1", "cause": "gate",
                              "hit": trees[1].name, "after": trees[0].name}]  # fmt: skip
        state["marshal"]["calls"] = [{"k": 7, "why": "round", "change": trees[1].name,
                                      "failure": "kept 002-bb patch-1", "ruling": "CONTINUE",
                                      "outcome": "acted", "kind": "CONTINUE"}]  # fmt: skip
        path.write_text(json.dumps(state), encoding="utf-8")
        (root / factory.INSTRUCTION_FILE).write_text("land the smallest first\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_instruct, root, None, None)
        assert code == 0, out
        calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": "RULING: CONTINUE\n"}})
        readings = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
        reading = readings[-1]
        code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
        assert code == 0, out
        [call] = [c for c in calls() if c["agent"] == "marshal"]
        prompt = call["prompt"]
        names = [t.name for t in trees]
        assert reading["why"] == "plan" and "plan" in prompt and names[0] in prompt
        assert f"{names[0]} (live), {names[1]} (live), {names[2]} (live)" in prompt, prompt
        for tree in trees:
            intent = (_folder(tree) / "intent.md").read_text(encoding="utf-8")
            title = next(ln[2:] for ln in intent.splitlines() if ln.startswith("# "))
            assert f"- {tree.name}: {title}. Size: +" in prompt, (title, prompt)
        assert "Paths: aa.txt" in prompt
        assert f"Overlaps: {names[2]}" in prompt and f"Overlaps: {names[0]}" in prompt, prompt
        assert f"Depends on: {names[0]}. " in prompt, prompt
        assert "Sensitive: bb.txt." in prompt, prompt
        assert "call 7 (round on" in prompt and "ruling CONTINUE, acted" in prompt, prompt
        assert f"gate hit {names[1]}, after {names[0]}" in prompt, prompt
        assert "land the smallest first" in prompt, prompt
    EOF
    grep -n "INSTRUCTION_FILE =" plugins/factory/scripts/factory.py; grep -n "^def _state_file\|^from train_driver" tests/test_train.py
Exit: 0
Output:
    8375:INSTRUCTION_FILE = Path(".sdlc") / "reports" / "instruction.md"
    34:from train_driver import asked, drive_train, fake_claude, verdict, verified
    1009:def _state_file(root: Path) -> Path:

### Call 110

Command:
    sed -i '' 's/^from train_driver import asked, drive_train, fake_claude, verdict, verified$/from train_driver import asked, drive_train, fake_claude, file_ruling, verdict, verified/' tests/test_train.py && sed -n 997,1015p tests/test_train.py && grep -n "^def _ready" -A25 tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    831-) -> Path:
    832-    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    833-    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    834-    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    835-    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    836-    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""
    837-    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    838-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    839-    folder = tree / ".sdlc" / "work" / tree.name
    840-    intent = intents.write(folder / "intent.md")
    841-    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    842-    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")
    843-    if tier == 2:
    844-        (folder / "spec.md").write_text(
    845-            f"# {tree.name} — spec\n\n## Requirements\n\n1. R1. It does what {slug} says.\n",
    846-            encoding="utf-8",
    847-            newline="\n",
    848-        )
    849-        (folder / "plan.md").write_text(
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 111

Command:
    grep -n "^def _repo" -A30 tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    817-        )
    818-    _git(root, "init", "-q", "-b", "main")
    819-    _git(root, "add", "-A")
    820-    _git(root, "commit", "-q", "-m", "init")
    821-    return root
    822-
    823-
    824-def _ready(
    825-    root: Path,
    826-    slug: str,
    827-    edit: dict[str, str],
    828-    tier: int = 1,
    829-    gone: tuple[str, ...] = (),
    830-    reported: bool = True,
    831-) -> Path:
    832-    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    833-    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    834-    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    835-    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    836-    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""

### Call 112

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    root, trees = _three(tmp_path, check="true", n=3)
        (root / ".sdlc" / "config.toml").write_text(
            (root / ".sdlc" / "config.toml").read_text("utf-8")
            + '\\n[review]\\nsensitive = ["bb.txt"]\\n', encoding="utf-8",
        )  # fmt: skip
        (trees[2] / "aa.txt").write_text("cc's take on aa\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "bb is sensitive")
        _depends(trees[2], "001")'''
    new='''    root = _repo(tmp_path, "true")
        (root / ".sdlc" / "config.toml").write_text(
            '[commands]\\ncheck = "true"\\n\\n[review]\\nsensitive = ["bb.txt"]\\n', encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "bb is sensitive")
        trees = [
            _ready(root, "aa", {"aa.txt": "aa\\n"}),
            _ready(root, "bb", {"bb.txt": "bb\\n"}),
            _ready(root, "cc", {"cc.txt": "cc\\n", "aa.txt": "cc's aa\\n"}),
        ]
        _depends(trees[2], "001")'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "marshal_runs_fresh or marshal_task_is_refused or marshal_prompt_carries" 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    self = PosixPath('<tmp>/pytest-of-<user>/pytest-1176/popen-gw2/test_the_marshal_prompt_carrie0/host/.sdlc/reports/instruction.md')
    mode = 'w', buffering = -1, encoding = 'utf-8', errors = None, newline = None

        def open(self, mode='r', buffering=-1, encoding=None,
                 errors=None, newline=None):
            """
            Open the file pointed to by this path and return a file object, as
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1176/popen-gw2/test_the_marshal_prompt_carrie0/host/.sdlc/reports/instruction.md'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_marshal_runs_fresh_and_files_a_vouched_reply
    FAILED tests/test_train.py::test_the_marshal_prompt_carries_the_trains_records
    2 failed, 1 passed in 1.69s

### Call 113

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    (root / factory.INSTRUCTION_FILE).write_text("land the smallest first\\n", encoding="utf-8")'''
    new='''    (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)
        (root / factory.INSTRUCTION_FILE).write_text("land the smallest first\\n", encoding="utf-8")'''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "marshal_runs_fresh or marshal_prompt_carries" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert False
    E        +  where False = <built-in method startswith of str object at 0x10732a868>('RULING: CONTINUE\nWHY: as planned\n')
    E        +    where <built-in method startswith of str object at 0x10732a868> = '\n'.startswith
    E        +      where '\n' = read_text(encoding='utf-8')
    E        +        where read_text = PosixPath('<tmp>/pytest-of-<user>/pytest-1179/popen-gw0/test_the_marshal_runs_fresh_an0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/runs/marshal-1
    tests/test_train.py:7752: AssertionError
    E       AssertionError: {'refusals': ["instruct is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert 1 == 0
    tests/test_train.py:7826: AssertionError
    2 failed in 1.60s

### Call 114

Command:
    grep -n "= _claude(" -A25 plugins/factory/scripts/factory.py | sed -n 1,60p
Exit: 0
Stages: 0 0
Output:
    11910-    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    11911-    reply = _host_redacted(_placeholders(reply, main), main)
    11912-    target.parent.mkdir(parents=True, exist_ok=True)
    11913-    target.write_text(reply if reply.endswith("\n") else reply + "\n", encoding="utf-8",
    11914-                      newline="\n")  # fmt: skip
    11915-    return emit(out)
    11916-
    11917-
    11918-@command(
    11919-    "ready",
    11920-    "the changes ready to land, in the order to land them",
    11921-)
    11922-def cli_ready(root: Path, args) -> int:
    --
    13673:        code, replies, problem, figures, *_ = _claude(argv, main)
    13674-        note = AGENT_HOLD.get("note")
    13675-    if figures:
    13676-        record_cost(folder, session, role, model, figures, started, _utc_now(), tagged,
    13677-                    effort=effort, model_from=model_from)  # fmt: skip
    13678-    out = {"seed": seed, "task": "spec", "role": role, "model": model, "session": session,

### Call 115

Command:
    grep -n "AGENT_SESSION_ENV =" plugins/factory/scripts/factory.py && python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''        return 0, reply, None, {"usd": 0.5, "duration_ms": 700, "turns": 1}, []''','''        return 0, [reply], None, {"usd": 0.5, "duration_ms": 700, "turns": 1}, []''')
    s=s.replace('''    (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)''','''    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
        (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "marshal_runs_fresh or marshal_prompt_carries" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    5796:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    E       AssertionError: assert 'Paths: aa.txt' in 'Change folder: .sdlc/work/001-aa. Worktree: <tmp>/pytest-of-jafael... change folders and records; edit nothing and run nothing. End your r
    tests/test_train.py:7842: AssertionError
    1 failed, 1 passed in 3.99s

### Call 116

Command:
    sed -i '' 's/    assert "Paths: aa.txt" in prompt$/    print(prompt)\n    assert "Paths: aa.txt" in prompt/' tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "marshal_prompt_carries" -s 2>&1 | grep -B2 -A30 "^Change folder" | head -50
Exit: 0
Stages: 1 0 0
Output:
    The person's open instructions: S1: land the smallest first.

    Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line.
    F
    =================================== FAILURES ===================================
    ______________ test_the_marshal_prompt_carries_the_trains_records ______________

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-1183/test_the_marshal_prompt_carrie0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10b296060>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10b296b10>

        @needs_uv
        def test_the_marshal_prompt_carries_the_trains_records(tmp_path, capsys, monkeypatch) -> None:
            """596 R4: the prompt the marshal receives says why it is called and on what; the train's
            order with each change's place; each live change's title, size, paths, overlaps, dependencies
            and sensitive paths; every earlier call with its ruling and outcome; every failure with who
            broke whom; and the open instruction lines."""
            root = _repo(tmp_path, "true")
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 117

Command:
    grep -n "last-id\|LAST_ID" plugins/factory/scripts/factory.py plugins/factory/scripts/train.py | head -20; grep -n "^def _changed_paths" -A20 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1748-    """The paths `_changed_with_fork()` gives."""
    1749-    return _changed_with_fork(root, base)[1]
    1750-
    1751-
    1752-def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
    1753-    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    1754-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    1755-    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    1756-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1757-    there is no merge base."""
    1758-    fast = _base_command(root, base, "round_check")
    1759-    if fast is None:
    1760-        return check, "full", None, None
    1761-    fork, paths = _changed_with_fork(root, base)
    1762-    joined = "\n".join(paths)
    1763-    if fork is None:
    1764-        why = "no merge base with the base branch"
    1765-    elif any("\n" in p for p in paths):
    1766-        why = "a changed path holds a newline"
    1767-    elif len(joined.encode("utf-8")) > CHANGED_MAX:

### Call 118

Command:
    grep -n "^def _changed_with_fork" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1740-
    1741-def changed_digest(changed: str) -> str:
    1742-    """The sha256 of a round check's exact `SDLC_CHANGED` text (484 R1): what its attempt's
    1743-    `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
    1744-    return hashlib.sha256(changed.encode("utf-8")).hexdigest()
    1745-
    1746-
    1747-def _changed_paths(root: Path, base: str) -> list[str]:
    1748-    """The paths `_changed_with_fork()` gives."""
    1749-    return _changed_with_fork(root, base)[1]
    1750-
    1751-
    1752-def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
    1753-    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    1754-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    1755-    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    1756-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1757-    there is no merge base."""
    1758-    fast = _base_command(root, base, "round_check")
    1759-    if fast is None:

### Call 119

Command:
    grep -n "def _below\|def _onto\|\"onto\"\|\[\"pre\"\]\|def _own\|def _landing_commit\|\"stacked\"\]" plugins/factory/scripts/train.py | head -30
Exit: 0
Stages: 0 0
Output:
    260:    return state["changes"][before[-1]]["stacked"] if before else state["base_tip"]
    334:    mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
    386:def _landing_commit(tree: Path, name: str) -> str | None:
    995:            mine["pre"] = head
    1024:                mine["stacked"] = head  # already there: it never moved
    1027:        elif head != mine["stacked"] and _tree_changed(tree, mine["stacked"], head, name):
    1028:            mine["stacked"] = head  # a fix amended in: what is above re-stacks on it
    1138:        mine["stacked"] = head or mine.get("stacked")
    1328:        if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
    2260:def _own_reds(trees: dict[str, Path], name: str, red: dict) -> list[str]:
    2799:    fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
    3287:                         "onto": base})  # fmt: skip
    3288:        return factory.emit({"change": folder.name, "state": "stacked", "onto": base,
    3306:            mine["stacked"], mine["stacking"] = head, None
    3332:                         "onto": onto, "round": factory.land_round(folder)})  # fmt: skip
    3335:        return factory.emit({"change": folder.name, "state": "stacked", "onto": onto,

### Call 120

Command:
    cat plugins/factory/prompts/marshal.md
Exit: 0
Output:
    A landing train of ${count} live changes is about to stack them, and you plan its order, before anything is stacked or gated (call ${call}, filed on ${change}). Put first the changes others overlap, put large or risky ones last, and keep ea

    ## ruling

    The train calls you (`${why}`) on ${change}, for the failure ${failure} (call ${call}): `round`, before it opens another patch round on the change; `loop`, as the same change's patch has broken the same other change before; `resolution`, be

    ## records

    The train's order, each change's place in it: ${order}.

    Each live change, its size outside the change folders since its merge base, its paths, its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
    ${changes}

    Every earlier call in this train, with its ruling and its outcome: ${calls}.

    Every failure the train recorded, with who broke whom (`after` is the change whose patch round was amended most recently before it): ${failures}.

    The person's open instructions: ${instructions}.

    Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line.

### Call 121

Command:
    python3 - <<'EOF'
    p='plugins/factory/prompts/marshal.md'
    s=open(p).read()
    s=s.replace("Each live change, its size outside the change folders since its merge base, its paths,","Each live change, its own size and paths (since what it stacked on, or its merge base before it stacks, outside the change folders), its overlaps,")
    s=s.replace("its overlaps, its overlaps,","its overlaps,")
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('    print(prompt)\n    assert "Paths: aa.txt" in prompt','    assert "Paths: aa.txt." in prompt and "Paths: aa.txt, cc.txt." in prompt, prompt')
    s=s.replace('''    assert f"Overlaps: {names[2]}" in prompt and f"Overlaps: {names[0]}" in prompt, prompt''','''    assert f"Overlaps: {names[2]}." in prompt and f"Overlaps: {names[0]}." in prompt, prompt
        assert "Paths: bb.txt. Overlaps: none." in prompt, "the counter every change edits is no overlap"''')
    open(p,'w').write(s)
    EOF
    grep -n "its own size" plugins/factory/prompts/marshal.md; uv run --group dev pytest -q -n 3 tests/test_train.py tests/test_prompts.py -k "marshal" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    20:Each live change, its own size and paths (since what it stacked on, or its merge base before it stacks, outside the change folders), its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
            except OSError:
    E       TypeError: _marshal.<locals>.<lambda>() takes 2 positional arguments but 3 were given
    plugins/factory/scripts/train.py:2487: TypeError
            except OSError:
    E       TypeError: _marshal.<locals>.<lambda>() takes 2 positional arguments but 3 were given
    plugins/factory/scripts/train.py:2487: TypeError
    2 failed, 7 passed in 13.02s

### Call 122

Command:
    grep -n "def _marshal" -A40 tests/test_prompts.py
Exit: 0
Output:
    433-        "changes": {
    434-            "006-landed": {"worktree": str(c.root), "landed": "abc"},
    435-            **{n: {"worktree": str(c.root), "depends_on": ["007"] if n == NAME else []}
    436-               for n in names},
    437-        },
    438-        "marshal": {"plan": "settled", "calls": calls},
    439-        "failures": [{"key": f"gate {red['file']} attempt 1", "cause": "gate", "hit": NAME,
    440-                      "after": None}] if why == "fault" else [],
    441-    }  # fmt: skip
    442-    tails = {"round-1.gate.md": ["FAILED tests/test_tabs.py::test_keep"]}
    443-    c.mp.setattr(factory, "read_train", lambda root: state)
    444-    c.mp.setattr(factory, "_changed_paths", lambda tree, base: ["src/a.py", "README.md"])
    445-    c.mp.setattr(factory.train, "_size_said", lambda tree, base: "+12 -3")
    446-    c.mp.setattr(factory, "vouched", lambda root, folder, path: True)
    447-    c.mp.setattr(factory, "read_gate_file", lambda path: {"attempts": [
    448-        {"verdict": "FAIL", "tail": tails.get(path.name, ["FAILED tests/test_a.py::test_one"])},
    449-        {"verdict": "FAIL", "tail": ["FAILED tests/test_a.py::test_one", "1 failed"]},
    450-    ]})  # fmt: skip
    451-    lines = [{"id": "I1", "words": "land 007 before the others"}]
    452-    c.mp.setattr(factory, "open_instructions", lambda root, base=None: (lines, []))

### Call 123

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    s=s.replace('''    c.mp.setattr(factory, "_changed_paths", lambda tree, base: ["src/a.py", "README.md"])
        c.mp.setattr(factory.train, "_size_said", lambda tree, base: "+12 -3")''','''    c.mp.setattr(factory.train, "_own_paths", lambda state, trees, n: {"src/a.py", "README.md"})
        c.mp.setattr(factory.train, "_size_said", lambda state, trees, n: "+12 -3")''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_prompts.py -k "marshal" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    >       assert told == path.read_text(encoding="utf-8")
    E       AssertionError: assert 'Change folde... `WHY:` line.' == 'Change folde... `WHY:` line.'
    E
    E         Skipping 1159 identical leading characters in diff, use -v to show
    E         - ange, its size outside the change folders since its merge base, its paths, its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
    E         + ange, its own size and paths (since what it stacked on, or its merge base before it stacks, outside the change folders), its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
    E           - 007-keep-tabs: 007 — keep-tabs. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 008-reopen-dra...
    E
    E         ...Full output truncated (11 lines hidden), use '-vv' to show

    tests/test_prompts.py:718: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[marshal-plan]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[marshal-fault]
    2 failed in 0.44s

### Call 124

Command:
    grep -n "environ\|RECORD" tests/test_prompts.py | head
Exit: 0
Stages: 0 0
Output:
    6:The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    29:UNDER_TEST = os.environ.get("SDLC_FACTORY_UNDER_TEST")
    31:RECORDED = Path(__file__).resolve().parent / "prompts"
    725:    record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
    726:    _check_recorded(told, RECORDED / f"{name}.txt", record)
    743:    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    838:with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    883:    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    939:        assert told == (RECORDED / f"{name}.txt").read_text(encoding="utf-8")
    951:    assert told == (RECORDED / "build.txt").read_text(encoding="utf-8")

### Call 125

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "marshal" 2>&1 | tail -2; git diff --stat tests/prompts/; uv run --group dev pytest -q -n 3 tests/test_prompts.py tests/test_train.py -k "marshal" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[marshal-plan]
    2 failed, 110 deselected in 0.12s
    9 passed in 13.86s

### Call 126

Command:
    grep -c "its own size and paths" tests/prompts/marshal-*.txt; grep "^- " tests/prompts/marshal-fault.txt
Exit: 0
Output:
    tests/prompts/marshal-fault.txt:1
    tests/prompts/marshal-plan.txt:1
    - 007-keep-tabs: 007 — keep-tabs. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 008-reopen-drafts, 009-trim-logs. Depends on: none. Sensitive: none.
    - 008-reopen-drafts: 008 — Reopen saved drafts. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 007-keep-tabs, 009-trim-logs. Depends on: 007-keep-tabs. Sensitive: none.
    - 009-trim-logs: 009 — trim-logs. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 007-keep-tabs, 008-reopen-drafts. Depends on: none. Sensitive: none.

### Call 127

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_runs_fresh_and_files_a_vouched_reply 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: vouched before it is written
    E       assert False
    E        +  where False = <function vouched at 0x1078998a0>(PosixPath('<tmp>/pytest-of-<user>/pytest-1197/test_the_marshal_runs_fresh_an0/host/.claude/worktrees/001-aa'), PosixPath('/pri
    E        +    where <function vouched at 0x1078998a0> = factory.vouched

### Call 128

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_prompt_carries_the_trains_records 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Change folder: .sdlc/work/001-aa. Worktree: <tmp>/pytest-of-<user>/pytest-1199/test_the_marshal_prompt_carrie0/host/.claude/worktrees/001-aa. A landing train of 3
    E
    E         The train's order, each change's place in it: 001-aa (live), 002-bb (live), 003-cc (live).

### Call 129

Command:
    uv run --group dev pytest -q -n 2 tests/test_train.py::test_the_marshal_prompt_carries_the_trains_records tests/test_train.py::test_the_marshal_runs_fresh_and_files_a_vouched_reply 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 passed in 3.73s

### Call 130

Command:
    grep -n "^def _train_reading" plugins/factory/scripts/train.py
Exit: 0
Output:
    829:def _train_reading(main: Path, cfg: dict, state: dict) -> int:

### Call 131

Command:
    grep -n "^def test.*round\|^def test.*patch" tests/test_patch_round.py | head -60; grep -n "^def _train_patch\|^def _patched_train\|^def _narrow\|^def _adding" tests/test_patch_round.py tests/test_train.py
Exit: 0
Output:
    164:def test_patch_records_what_the_round_is_sent_and_nothing_else(
    233:def test_patch_tasks_run_only_in_turn(tmp_path, capsys) -> None:
    261:def test_the_patch_gate_runs_round_check_on_its_own_paths(tmp_path, capsys) -> None:
    288:def test_a_patch_gate_never_runs_land_remote(tmp_path, capsys) -> None:
    303:def test_a_patch_gate_runs_after_a_green_check(tmp_path, capfd, no_evidence_check) -> None:
    354:def test_patch_verdicts_walks_a_round_to_done_and_to_each_stop(
    436:def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
    485:def test_a_kept_line_is_offered_until_a_done_round_names_it(
    512:def test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them(
    544:def test_every_patch_step_has_a_readme_row() -> None:
    556:def test_a_done_patch_builds_only_what_it_says_it_built(
    589:def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
    622:def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:
    657:def test_a_train_round_reads_as_the_train_s(tmp_path) -> None:
    709:def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:
    780:def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
    837:def test_agent_records_a_train_round_s_mend_and_verdict(
    869:def test_a_patch_that_changes_the_terms_stops(
    tests/test_train.py:7157:def _narrow(tmp_path: Path, check: str) -> Path:
    tests/test_train.py:7214:def _adding(tree: Path, folder: Path, k: int, reading: dict) -> str:

### Call 132

Command:
    sed -n 7100,7500p tests/test_train.py | grep -n "^def \|^@" | head -60
Exit: 0
Stages: 0 0 0
Output:
    121:@needs_uv
    122:def test_a_fourth_round_stops_the_train(tmp_path, capsys) -> None:
    150:def _claiming(tree: Path, folder: Path, k: int, reading: dict) -> str:
    156:def _undoing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    164:def _asking_again(folder: Path, k: int, role: str) -> None:
    172:def _keeping_all(folder: Path, k: int, reviews: dict) -> None:
    180:@needs_uv
    181:def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
    258:@needs_uv
    259:@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    260:@pytest.mark.real_processes
    261:def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
    313:def _fixing_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    319:@needs_uv
    320:def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    355:def _clashing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    361:@needs_uv
    362:def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    386:@pytest.mark.portable
    387:def test_every_train_step_has_its_commands() -> None:

### Call 133

Command:
    sed -n 7110,7290p tests/test_train.py
Exit: 0
Output:
    def _keeping_all(folder: Path, k: int, reviews: dict) -> None:
        """A patch round's arbiter that keeps every change asked."""
        lines = [f"- KEPT: {role}: {c}" for role, r in reviews.items() for c in r["changes"]
                 if r["verdict"] == "CHANGES"]  # fmt: skip
        where = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
        where.write_text("\n".join(lines) + "\n", encoding="utf-8")


    @needs_uv
    def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
        """581 R12: each loop the records show halts the train, `eject` `cause` `patch`, before
        another round opens, its reason naming the loop: (a) a red whose output holds what an earlier
        round's `- FIXED:` line said it fixed; (b) a train round's arbiter keeping a finding the
        landing round kept; (c) a round taking out a line an earlier round added."""
        ending = {"until": lambda r: r["next"] == "eject"}
        rows = []
        a = tmp_path / "a"
        a.mkdir()
        root = _narrow(a, SAYS_FAIL)
        for s, e in (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})):

### Call 134

Command:
    sed -n 7290,7380p tests/test_train.py; sed -n 60,100p tests/train_driver.py
Exit: 0
Output:
        `retried`;
        `review(folder, n, role)` a verdict (PASS by default); `arbitrate(folder, verdict)` the
        arbiter's answer (every change dropped by default);
        `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
        `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
        fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
        `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
        judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
        HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
        `builder(tree, folder, k, reading)` stands in for the builder at `patch-build` and `patch-fix`
        (it edits the worktree, and returns the report's text, `Patched.` with its evidence when it
        returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
        default), each reply recorded with the build it read, and `patch_arbitrate(folder, k,
        verdict)` for its arbiter (every change dropped by default). `marshal(reading)` is the
        marshal's reply to the call a reading names (596), filed where `agent --task marshal` files it
        and vouched as it vouches it (`RULING: CONTINUE` by default; None files no reply, as a session
        that failed). A `commit` runs what the reading
        says comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
        `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
        failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns

### Call 135

Command:
    grep -n "^def _keeping\|^def _saying_more\|^def _red_middle\|^def _fixing\b\|^def _fixing(\|^def _named\|^FIXED_REPORT" -A14 tests/test_train.py | head -120
Exit: 0
Stages: 0 0
Output:
    6954-    checks that fail as stacked, still ejects with `cause` `review`."""
    6955-    root, trees = _three(tmp_path, check="true")
    6956-    names = [t.name for t in trees]
    6957-    _begin(root, capsys, "auto")
    --
    7271:def _keeping_all(folder: Path, k: int, reviews: dict) -> None:
    7272-    """A patch round's arbiter that keeps every change asked."""
    7273-    lines = [f"- KEPT: {role}: {c}" for role, r in reviews.items() for c in r["changes"]
    7274-             if r["verdict"] == "CHANGES"]  # fmt: skip
    7275-    where = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
    7276-    where.write_text("\n".join(lines) + "\n", encoding="utf-8")
    7277-
    7278-
    7279-@needs_uv
    7280-def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
    7281-    """581 R12: each loop the records show halts the train, `eject` `cause` `patch`, before
    7282-    another round opens, its reason naming the loop: (a) a red whose output holds what an earlier
    7283-    round's `- FIXED:` line said it fixed; (b) a train round's arbiter keeping a finding the
    7284-    landing round kept; (c) a round taking out a line an earlier round added."""
    7285-    ending = {"until": lambda r: r["next"] == "eject"}

### Call 136

Command:
    grep -n "^def _forged_reason" -A8 plugins/factory/scripts/train.py; grep -n "def _record_ejection" -A12 plugins/factory/scripts/*.py | head -30; grep -n "Needs you" tests/test_train.py | head -5
Exit: 0
Stages: 1 0
Output:
    1841-    return (f"{', '.join(forged)} isn't a record the script wrote: remove it, run its gate "
    1842-            "again, then rerun /sdlc-factory:land")  # fmt: skip
    1843-
    1844-
    1845-def _read_builds(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    1846-    """Every attempt in the live changes' current build files that ran on a stacked commit of the
    1847-    train, recorded once each in the state (`builds`), oldest first, as `_read_gates()` does; and
    plugins/factory/scripts/train.py:1954:def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:
    plugins/factory/scripts/train.py-1955-    """One row appended to the change's `runs/ejections.jsonl` (`run_records.EJECTIONS`) as a train
    plugins/factory/scripts/train.py-1956-    puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop` or `patch`),
    plugins/factory/scripts/train.py-1957-    and which train, by its `began` (180 R4), the new key last. The retrospective reads it to count
    plugins/factory/scripts/train.py-1958-    the landing's runs before it as `ejected` (174 R4), and its ejections and stops as overrides
    plugins/factory/scripts/train.py-1959-    (180 R6); the caller amends it into the change's commit with the rest of the landing's record.
    plugins/factory/scripts/train.py-1960-    Recording never blocks the ejection: a row that can't be written comes back as a problem for
    plugins/factory/scripts/train.py-1961-    the caller's output (180 R5), and None once it is written."""
    plugins/factory/scripts/train.py-1962-    path = folder / factory.run_records.EJECTIONS
    plugins/factory/scripts/train.py-1963-    row = {"at": factory._utc_now(), "land": factory.land_round(folder), "cause": cause,
    plugins/factory/scripts/train.py-1964-           "train": train}  # fmt: skip
    plugins/factory/scripts/train.py-1965-    try:
    plugins/factory/scripts/train.py-1966-        path.parent.mkdir(parents=True, exist_ok=True)

### Call 137

Command:
    grep -rn "Needs you\|needs_you\|\"needs\"" tests/test_train.py tests/test_land.py | head -8; grep -n "ejections.jsonl\|EJECTIONS" tests/test_train.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:6666:    assert card["decision"] == "ESCALATE" and "decide D1" in card["needs"], card
    1096:            ["git", "-C", str(tree), "show", f"HEAD:.sdlc/work/{tree.name}/runs/ejections.jsonl"],
    1382:    174 R4: `--eject` appends one row to `runs/ejections.jsonl` in the change it puts back, its
    1427:    shown = _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl")
    4034:    (_folder(tree) / "runs" / "ejections.jsonl").mkdir(parents=True)
    4040:    assert [p for p in did["problems"] if "runs/ejections.jsonl" in p], did

### Call 138

Command:
    sed -n 1375,1440p tests/test_train.py; grep -rn "def column\b\|def column(" scripts/sdlc.py; grep -rn "ejected" scripts/sdlc.py | grep -in "need" | head
Exit: 0
Stages: 0 1 0
Output:
        assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
        own = _closes(root)
        tips = _gate_attempts(root, own[trees[2].name], trees[2].name)
        assert [a["verdict"] for a in tips] == ["FAIL", "PASS"], tips
        # 174 R4: the ejection's row, amended in; `costs.jsonl` never rewritten.
        shown = _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl")
        rows = [json.loads(x) for x in shown.splitlines()]
        assert [(r["land"], r["cause"]) for r in rows] == [(1, "gate")], rows
        assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", rows[0]["at"]), rows
        assert _git(tree, "show", f"HEAD:{rel}/runs/costs.jsonl") + "\n" == costs, "never rewritten"


    @needs_uv
    @pytest.mark.usefixtures("ejecting")
    def test_a_kept_landing_change_ejects_only_its_change(tmp_path, capsys) -> None:
        """R8: a landing review that keeps a change in change 2 ejects change 2 alone; 1 and 3 land."""
        root, trees = _three(tmp_path, check="true")
        base = _git(root, "rev-parse", "main")
        _begin(root, capsys)
    scripts/sdlc.py:9172:def column(entry: dict) -> str:

### Call 139

Command:
    grep -n "def ejecting" -B3 -A15 tests/test_train.py; sed -n 9172,9215p scripts/sdlc.py; grep -n "def needs_of" -A40 scripts/sdlc.py | grep -n "eject" 
Exit: 0
Output:
            # A patch round under way builds the person's answers (456 R5): the factory's, not theirs.
            if (entry.get("patch") or {}).get("state") == "running":
                return "building"
            ready = entry.get("decision") == "READY" or answered(entry)
            return "ready" if ready else "building"
        if stage == "plan" and entry["mode"] == "factory" and entry.get("specifying"):
            return "designing"
        return BY_STAGE.get(entry.get("seen") or stage or "", "needs-you")


    def seen_stage(entry: dict, folder: Path, home: Path, trunk: str | None) -> str | None:
        """How far a change built by hand has got, past what its `stage:` says: nothing moves that line
        between `plan` (or a Tier 2's `design`) and `shipped`, so the board and `status` read it.
        `ready` once ship's review has written `findings.md`, or once a gate run by hand passed on the
        build as it stands (`sdlc.py gate`'s record, current), and never while that record is current
        and red; `build` once the change touches a path outside the change folders and the plugin's
        own state, in its branch's commits or, in a worktree of its own, its uncommitted edits. None
        when neither says more, and always for a factory run, whose stage line the factory moves
        itself."""
        stage = entry["stage"]

### Call 140

Command:
    grep -rn "needs-you\|Needs you" tests/*.py | grep -i "eject\|land" | head -8
Exit: 0
Stages: 0 0 0
Output:
    tests/test_board_browser.py:356:ANCHORS = ["needs-you", "needs-you", "planned", "designing", "building", "ready", "landing"]
    tests/test_board_browser.py:361:ORDER = ["Needs you", "Stalled", "Planned", "Designing", "Building", "Ready", "Landing"]
    tests/test_board_browser.py:362:KEYS = ["needs-you", "stalled", "planned", "designing", "building", "ready", "landing"]
    tests/test_board.py:838:    for column in ("planned", "designing", "building", "ready", "landing", "needs-you"):
    tests/test_board.py:849:    assert {"ready", "landing", "needs-you"} <= keys
    tests/test_board.py:1683:        "022-esc-by-hand": ("needs-you", "/sdlc:ship, or /sdlc-factory:land with the others ready"),
    tests/test_board.py:3281:    assert card["column"] == ("needs-you" if step in STOPS else "landing"), step
    tests/test_board.py:3554:    run lock is under Needs you, its next step naming the landing to rerun, on the board and in

### Call 141

Command:
    sed -n 3260,3290p tests/test_board.py
Exit: 0
Output:
        assert [s["state"] for s in progress["steps"]] == LANDS[step]
        assert (progress["round"], progress["moves"], progress["limit"]) == (1, 1, 3)
        if step in STOPS:
            assert progress["stopped"] is True and progress["elapsed"] is None
        else:
            assert progress["elapsed"] > 0 and progress["problems"] == []
        labels = {s["name"]: s["label"] for s in progress["steps"]}
        if step in LABELS:
            assert labels[LABELS[step][0]] == LABELS[step][1]
        # 141: a stopped landing (a train's ejection too) needs the person; else it waits on close.
        assert card["column"] == ("needs-you" if step in STOPS else "landing"), step
        assert progress["plan"] is None


    @pytest.mark.portable
    def test_a_landing_before_its_commit_is_tracked_in_landing(repo) -> None:
        """133, 145 R15: a landing at its first step, before its commit, shows in Landing."""
        _landing_at(repo, "ship", stage="test", rnd=None, moves=0)
        card = _cards(repo)["030-draft-land"]
        assert card["column"] == "landing" and card["progress"]["kind"] == "land"

### Call 142

Command:
    grep -rn "cmd_status(" tests/*.py | head -3; grep -n "^def cmd_status" -A5 scripts/sdlc.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 143

Command:
    grep -n "\"status\"" scripts/sdlc.py | head -5; grep -rn "\"status\", \"--json\"\|sdlc.status(\|def _cards" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    140:    "status", "new", "checkout", "vet", "ship", "next", "undone", "bugs", "entries", "inbox-commit",
    1007:            if i["status"] == "open"
    1112:_GIT_PASSED = frozenset({"status", "ls-files", "check-ignore"})
    2525:    return {"id": f"{m.group(1)}-{m.group(2)}", "date": m.group(1), "status": m.group(3),
    2672:    return "building" in idea["status"].lower()
    tests/test_autopilot.py:582:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:1361:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:3024:    code, data, said = factory._sdlc(["status", "--json"], root)
    tests/test_autopilot.py:3031:    code, data, said = factory._sdlc(["status", "--json"], root)
    tests/test_autopilot.py:3065:    code, data, said = factory._sdlc(["status", "--json"], root)

### Call 144

Command:
    sed -n 3015,3045p tests/test_autopilot.py
Exit: 0
Output:
        assert code == 0, said
        # 341 R2: the open proposed intents apart, under `intents`, never among the goals.
        assert data["direction"] == {"goals": [], "milestones": [], "intents": [], "problems": []}
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "direction")
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        direction = data["direction"]
        assert [g["id"] for g in direction["goals"]] == ["G1", "G3"], "never a struck goal"
        assert direction["goals"][0]["serves"] == ["O1"]
        assert {"id", "name", "title", "serves"} <= set(direction["goals"][0])
        assert [m["id"] for m in direction["milestones"]] == ["M1", "M3"], "never a struck milestone"
        m1, m3 = direction["milestones"]
        assert m1["seeds"] == [S1, S2], "a title resolved to its id; a gone seed left out"
        assert m1["serves"] == ["G1", "O1"] and m3["seeds"] == [S3]
        assert m1["title"] == "Drafts reopen where they were left"
        assert direction["problems"] == []
        items, why = ap.status_items(root)
        assert why is None and items, "next_up is still read"

### Call 145

Command:
    cat >> tests/test_train.py <<'EOF'


    def _keeping_once(name: str):
        """`_keeping()`'s landing round, its behaviour check asking only in the change's first landing
        round: a re-stacked change's next round passes."""
        review, arbitrate = _keeping(name)

        def once(folder: Path, n: int, role: str) -> None:
            if n == 1:
                return review(folder, n, role)
            text = verdict(factory, role)
            (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
            _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

        return once, arbitrate


    def _asking_more(folder: Path, k: int, role: str) -> None:
        """A patch round's reviewers: behaviour asks for something new each round, never what an
        earlier round asked, so no loop of 581's halts the train."""
        asks = role == "behaviour"
        text = verdict(factory, role, "CHANGES", (f"bb.txt:1: say more, part {k + 1}",)) if asks else None
        reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
        reply.write_text(text or verdict(factory, role), encoding="utf-8")


    def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
        """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
        for it keeps a new one: the reading asks the marshal (`round`) before a second round."""
        root, trees = _three(tmp_path, check="true", n=n)
        _begin(root, capsys, "person")
        review, arbitrate = _keeping_once(trees[1].name)
        readings = drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
            patch_review=_asking_more, patch_arbitrate=_keeping_all, marshal=marshal, **more,
        )  # fmt: skip
        return root, trees, readings


    def _after_round_call(readings: list[dict]) -> tuple[int, dict]:
        """The index of the reading that named the `round` call, and the reading after it."""
        at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "round")
        return at, readings[at + 1]


    @needs_uv
    def test_a_continue_ruling_takes_the_rules_step(tmp_path, capsys) -> None:
        """596 R10, R8 (a): a change whose train round kept a line asks the marshal (`round`) before
        the train opens its second round, never before its first; `CONTINUE` takes the rule's step,
        that second round, recorded `acted`."""
        marshal = _ruling(round="RULING: CONTINUE\nWHY: one more round should do it\n")
        root, trees, readings = _round_called(
            tmp_path, capsys, marshal, until=lambda r: [x["next"] for x in readings_seen(r)].count(
                "patch") == 2,
        ) if False else (None, None, None)  # replaced below
    EOF
    echo
Exit: 0
Output:
    (Bash completed with no output)

### Call 146

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    i=s.index('\n\n@needs_uv\ndef test_a_continue_ruling_takes_the_rules_step')
    s=s[:i]+'\n'
    s+='''

    def _second_patch(r: dict, seen: list[str] = None) -> bool:
        return False


    @needs_uv
    def test_a_continue_ruling_takes_the_rules_step(tmp_path, capsys) -> None:
        """596 R10, R8 (a): a change whose train round kept a line asks the marshal (`round`) before
        the train opens its second round, never before its first; `CONTINUE` takes the rule's step,
        that second round, recorded `acted`."""
        marshal = _ruling(round="RULING: CONTINUE\\nWHY: one more round should do it\\n")
        patches: list[dict] = []

        def second(r: dict) -> bool:
            patches.extend([r] if r["next"] == "patch" else [])
            return len(patches) == 2

        root, trees, readings = _round_called(tmp_path, capsys, marshal, until=second)
        name = trees[1].name
        steps = [(r["next"], r.get("why")) for r in readings]
        first = steps.index(("patch", None))
        assert ("marshal", "round") not in steps[:first], "never before its first round"
        at, after = _after_round_call(readings)
        assert readings[at]["change"] == name and readings[at]["failure"] == f"kept {name} patch-1"
        assert (after["next"], after["change"]) == ("patch", name), after
        [said] = after["marshal"]
        assert (said["why"], said["ruling"], said["outcome"]) == ("round", "CONTINUE", "acted"), said
        assert "OUTCOME: acted" in _checked(root, name, said["call"])
    '''
    s=s.replace('''

    def _second_patch(r: dict, seen: list[str] = None) -> bool:
        return False
    ''','')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_continue_ruling_takes_the_rules_step 2>&1 | grep -E "^E |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 5.39s

### Call 147

Command:
    cat >> tests/test_train.py <<'EOF'


    @needs_uv
    def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys) -> None:
        """596 R10, R14, R15: `PUT BACK 002` at a `round` call ejects change 2, `cause` `marshal`, its
        reason the marshal's `WHY` naming `/sdlc-factory:build 002` then `/sdlc-factory:land 002`; the
        loop takes that ejection itself; the rest re-stack and are gated again before any close and
        land; the call's checked record says it acted; the change's `eject` record and its
        `ejections.jsonl` row (`cause` `marshal`) are amended in, and `status` puts it under Needs
        you."""
        why = "its review keeps asking for more, and it holds the others up"
        marshal = _ruling(round=f"RULING: PUT BACK 002\nWHY: {why}\n")
        root, trees, readings = _round_called(tmp_path, capsys, marshal)
        names = [t.name for t in trees]
        at, after = _after_round_call(readings)
        reason = factory.train.MARSHAL_PUT_BACK.format(why=why, num="002")
        assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "marshal")
        assert after["reason"] == reason and "/sdlc-factory:build 002, then /sdlc-factory:land 002" in reason
        groups, stopped = factory.train._run_plan(root, after)
        assert stopped is None and groups == [[(["train", "--eject", names[1]], root)]], groups
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == [names[0], names[2]], last
        assert last["ejected"] == [{"change": names[1], "reason": reason, "cause": "marshal"}], last
        steps = [(r["next"], r.get("change")) for r in readings]
        rest = steps[at + 2 :]
        assert rest.index(("gate", names[2])) < rest.index(("close", names[0])), "gated again first"
        checked = _checked(root, names[1], after["marshal"][0]["call"])
        assert f"RULING: PUT BACK 002\nWHY: {why}\n" in checked and "OUTCOME: acted" in checked
        rel = f".sdlc/work/{names[1]}"
        step = factory.run_records.read_land_step(
            _git(trees[1], "show", f"HEAD:{rel}/{factory.run_records.LAND_STEP.as_posix()}")
        )
        assert step["step"] == "eject" and step["problems"] == [f"ejected from the train: {reason}"]
        rows = [json.loads(x) for x in _git(trees[1], "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()]
        assert [r["cause"] for r in rows] == ["marshal"], rows
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        [card] = [c for c in data["changes"] if c["folder"] == names[1]]
        assert card["column"] == "needs-you", card


    @needs_uv
    def test_a_stop_ruling_stops_for_the_person(tmp_path, capsys) -> None:
        """596 R10: `STOP` at a `round` call stops the train for the person, its reason the marshal's
        `WHY`, and the loop's plan halts there; nothing more lands."""
        marshal = _ruling(round="RULING: STOP\nWHY: the person should say whether bb is worth it\n")
        root, trees, readings = _round_called(tmp_path, capsys, marshal)
        at, after = _after_round_call(readings)
        why = "the marshal stopped the train: the person should say whether bb is worth it"
        assert (after["next"], after["reason"]) == ("stop", why), after
        assert after is readings[-1] and after["landed"] == [], after
        groups, stopped = factory.train._run_plan(root, after)
        assert groups is None and stopped["reason"] == why, stopped


    @needs_uv
    def test_an_order_ruling_restacks_and_gates_again(tmp_path, capsys) -> None:
        """596 R10: `ORDER 002, 001, 003` at a `round` call replaces the live order; the round the
        rule named is never opened, the changes re-stack in the new order and are gated again before
        any close, and land in it."""
        marshal = _ruling(round="RULING: ORDER 002, 001, 003\nWHY: land bb first, alone\n")
        root, trees, readings = _round_called(tmp_path, capsys, marshal)
        names = [t.name for t in trees]
        at, after = _after_round_call(readings)
        assert after["order"] == [names[1], names[0], names[2]], after
        assert after["marshal"][0]["outcome"] == "acted", after
        steps = [(r["next"], r.get("change")) for r in readings]
        rest = steps[at + 1 :]
        assert ("patch", names[1]) not in rest, "the rule's step dropped"
        first_close = next(i for i, s in enumerate(rest) if s[0] == "close")
        assert ("stack", names[0]) in rest[:first_close], rest
        assert any(s[0] == "gate" for s in rest[:first_close]), rest
        assert readings[-1]["landed"] == [names[1], names[0], names[2]], readings[-1]
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "put_back_lands or stop_ruling_stops or order_ruling_restacks" 2>&1 | grep -E "^E |passed|failed|Error" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'stop', 'change': None, 'worktree': None, ...}
    E       assert ({'under_way': True, 'next': 'stop', 'change': None, 'worktree': None, ...} is {'state': 'stopped', 'reason': 'the marshal stopped the train: the person should say whether bb is worth it', 'put_bac...undo': 'git reset --keep
    tests/test_train.py:7969: AssertionError
    E       ValueError: not enough values to unpack (expected 1, got 0)
    tests/test_train.py:7956: ValueError
    E       AssertionError: the rule's step dropped
    E       assert ('patch', '002-bb') not in [('stack', '002-bb'), ('patch', '002-bb'), ('patch-build', '002-bb'), ('patch-check', '002-bb'), ('patch-arbitrate', '002-bb'), ('patch-end', '002-bb'), ...]
    tests/test_train.py:7987: AssertionError
    3 failed in 11.05s

### Call 148

Command:
    uv run --quiet --script scripts/sdlc.py status --json 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(list(d)); c=d.get('changes'); print(type(c)); print(c[0].keys() if isinstance(c,list) and c else c)"
Exit: 0
Stages: 0 0
Output:
    ['next_up', 'direction', 'outcomes', 'instructions', 'changes', 'train', 'deploys']
    <class 'list'>
    dict_keys(['change', 'stage', 'stalled'])

### Call 149

Command:
    uv run --quiet --script scripts/sdlc.py status --json 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(json.dumps(d['changes'][:2])[:600])"; grep -n "\"needs-you\"\|needs_you" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    [{"change": "589-register-moves-to-issues", "stage": "build", "stalled": null}, {"change": "591-groom-the-register", "stage": "build", "stalled": null}]
    9190:        return "needs-you"
    9203:    return BY_STAGE.get(entry.get("seen") or stage or "", "needs-you")
    16128:        key: ([], []) for key in (*(k for k, _ in STATUS_STATES), "stalled", "needs-you")
    16498:    recs, closing = states["needs-you"]
    16521:    if tildes and tildes[-1] == "needs-you":

### Call 150

Command:
    sed -n 3550,3600p tests/test_board.py
Exit: 0
Output:
    @needs_node
    def test_the_page_says_unattended_only_from_the_lock() -> None:
        """167 R11: the page says a train runs unattended only on a landing's `p.unattended`, which
        `board.py` sets from the run lock alone, as text: never without it, nor on a build."""
        land = {"kind": "land", "round": 1, "steps": [], "fraction": None, "elapsed": None}
        got = _run_cards("input.map(progressNotes)", [
            {**land, "unattended": True}, {**land, "unattended": False},
            {**land, "kind": "build", "unattended": True},
        ])  # fmt: skip
        assert [[_text(n) for n in notes] for notes in got] == [
            ["running unattended: train --run takes each step"], [], []
        ], got  # fmt: skip


    @pytest.mark.portable
    def test_landing_typical_times_come_from_closed_factory_runs(repo) -> None:
        """133: the rows after the approver are the landing's: its reviews and arbitrations, and its
        gate from `build/land-<n>.gate.md`; a landing step is timed against them."""

### Call 151

Command:
    grep -n "^def _placed\|^def _status\|^LABEL" -A12 tests/test_board.py | head -50
Exit: 0
Stages: 0 0
Output:
    4203-STATES = ["Planned", "Designing", "Building", "Ready", "Landing"]
    4204-
    4205-
    4206-def _sections(out: str) -> dict[str, list[str]]:
    4207-    """Each `■ ` section's lines by its heading, less the count after a `:`."""
    4208-    found: dict[str, list[str]] = {}
    4209-    name = None
    4210-    for line in out.splitlines():
    4211-        if line.startswith("■ "):
    4212-            name = line[2:].split(":", 1)[0]
    4213-            found[name] = []
    --
    4219:def _placed(out: str) -> dict[str, str]:
    4220-    """Each change id `status` lists under a board state, and that state's heading."""
    4221-    return {
    4222-        m.group(1): head
    4223-        for head, lines in _sections(out).items()
    4224-        if head in (*STATES, "Needs you")
    4225-        for m in map(re.compile(r"^    (\d{3,})  ").match, lines)
    4226-        if m

### Call 152

Command:
    sed -n 2442,2452p tests/test_board.py; grep -n "^sdlc = \|^sdlc=\|^SDLC\b\|^sdlc\b" tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
        capsys.readouterr()
        assert sdlc.main() == 0
        return capsys.readouterr().out, seen["a"]


    def _needs_folders(root: Path) -> None:
        done = _escalated(root, "040-esc-done", "test", commit=["src/done.py"])
        _write(done / "decisions.md", TICKED)
        open_ = _escalated(root, "041-esc-open", "test", commit=["src/open.py"])
        _write(
            open_ / "decisions.md",
    47:sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")

### Call 153

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        [card] = [c for c in data["changes"] if c["folder"] == names[1]]
        assert card["column"] == "needs-you", card
    '''
    new='''    monkeypatch.chdir(root)
        monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
        capsys.readouterr()
        assert sdlc.main() == 0
        said = capsys.readouterr().out
        needs = said.split("■ Needs you", 1)[1].split("■ ", 1)[0]
        assert re.search(r"(?m)^    002  ", needs), said
    '''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys) -> None:''','''def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys, monkeypatch) -> None:''')
    old='''    assert (after["next"], after["reason"]) == ("stop", why), after
        assert after is readings[-1] and after["landed"] == [], after
    '''
    new='''    assert (after["next"], after["reason"]) == ("stop", why), after
        assert not any(r["next"] == "close" for r in readings) and after["landed"] == [], after
    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "put_back_lands or stop_ruling_stops or order_ruling_restacks or continue_ruling" 2>&1 | grep -E "^E |passed|failed|Error" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E   KeyError: 'next'
    tests/test_train.py:7972: KeyError
    1 failed, 3 passed in 13.68s

### Call 154

Command:
    sed -i '' 's/    assert not any(r\["next"\] == "close" for r in readings) and after\["landed"\] == \[\], after/    assert not any(r.get("next") == "close" for r in readings) and after["landed"] == [], after/' tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "stop_ruling_stops" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 416 deselected in 5.26s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 155

Command:
    cat >> tests/test_train.py <<'EOF'


    def _strip_marshal(root: Path) -> None:
        """The train under way as a state from before the marshal holds it: no `marshal`, `failures`
        or `depends_on` keys (596 R19)."""
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state.pop("marshal")
        state.pop("failures")
        for mine in state["changes"].values():
            mine.pop("depends_on")
        path.write_text(json.dumps(state), encoding="utf-8")


    @needs_uv
    def test_with_no_marshal_reply_the_train_lands_as_today(tmp_path, capsys, monkeypatch) -> None:
        """596 R12: a marshal whose session fails (the fake `claude` exiting 1) never stops the loop:
        the next reading records the call answered by nobody and takes the rule's step, and the batch
        lands in the order a train with no marshal lands it; with no reply to a red tip's fault call
        either, a red middle change is bisected and patched, and lands as with no marshal."""
        root, trees = _three(tmp_path, check="true")
        calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"exit": 1}})
        _begin(root, capsys)
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [t.name for t in trees], "land-check's order"
        assert [(m["why"], m["outcome"]) for m in out["marshal"]] == [("plan", "fell back: no reply")]
        assert [c["agent"] for c in calls()].count("marshal") == 1, "never asked again"

        landed = {}
        for side in ("none", "before"):
            where = tmp_path / side
            where.mkdir()
            root, trees = _red_middle(where)
            _begin(root, capsys, "person")
            if side == "before":
                _strip_marshal(root)
            readings = drive_train(factory, root, capsys, builder=_fixing, marshal=lambda r: None)
            assert readings[-1]["next"] == "done", readings[-1]
            landed[side] = (readings[-1]["landed"], readings[-1]["ejected"])
            said = [m for r in readings for m in r["marshal"]]
            assert all(m["outcome"] == "fell back: no reply" for m in said), said
            if side == "none":
                assert {m["why"] for m in said} == {"plan", "fault"}, said
        assert landed["none"] == landed["before"] and landed["none"][0] == [t.name for t in trees]


    @needs_uv
    def test_an_unvouched_ruling_stops_the_train(tmp_path, capsys) -> None:
        """596 R13: a reply at the call's path that the records ledger doesn't vouch for is never
        read: the train stops, naming the file, and the call is recorded stopped."""
        root, trees, reading = _marshal_called(tmp_path, capsys)
        folder = _folder(trees[0])
        reply = folder / reading["reply"]
        reply.parent.mkdir(parents=True, exist_ok=True)
        reply.write_text("RULING: ORDER 002, 001\nWHY: forged\n", encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_train, root)
        rel = f"{trees[0].name}/runs/marshal-1.md"
        assert out["next"] == "stop" and out["reason"].startswith(f"{rel} isn't a record"), out
        assert out["order"] == [t.name for t in trees], "never acted on"
        [said] = out["marshal"]
        assert said["ruling"] is None and said["outcome"].startswith(f"stopped: {rel}"), said
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "no_marshal_reply or unvouched_ruling" 2>&1 | grep -E "^E |passed|failed|Error" | head -30
Exit: 0
Stages: 0 0 0
Output:
    2 passed in 21.12s

### Call 156

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    _begin(root, capsys)
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        for key in ("marshal", "failures"):
            state.pop(key)
        for mine in state["changes"].values():
            mine.pop("depends_on")
        path.write_text(json.dumps(state), encoding="utf-8")
        marshal = _ruling()'''
    new='''    _begin(root, capsys)
        _strip_marshal(root)
        marshal = _ruling()'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "from_before_the_marshal" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 418 deselected in 7.37s

### Call 157

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_continue_ruling_takes_the_rules_step 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
            that failed). A `commit` runs what the reading
    E       AssertionError: the train didn't finish in 80 steps: {'under_way': True, 'next': 'marshal', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-1218/test_a_continue_ru
    1 failed in 6.57s

### Call 158

Command:
    uv run --group dev pytest -q -n 2 tests/test_train.py::test_a_put_back_lands_the_rest_without_it tests/test_train.py::test_a_stop_ruling_stops_for_the_person 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ('patch', '002-bb', 'review') == ('eject', '002-bb', 'marshal')
    E
    E         At index 0 diff: 'patch' != 'eject'
    E         Use -v to get more diff
    E       KeyError: 'reason'
    2 failed in 10.45s

### Call 159

Command:
    sed -i '' 's/    assert (after\["next"\], after\["reason"\]) == ("stop", why), after/    assert (after["next"], after.get("reason")) == ("stop", why), after/' tests/test_train.py && uv run --group dev pytest -q tests/test_train.py::test_a_stop_ruling_stops_for_the_person 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'patch', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-1222/test_a_stop_rulin
    E       assert ('patch', None) == ('stop', 'the... is worth it')
    E
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 160

Command:
    uv run --group dev pytest -q -n 2 tests/test_train.py::test_with_no_marshal_reply_the_train_lands_as_today tests/test_train.py::test_an_unvouched_ruling_stops_the_train 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-1223/popen-gw1/test_a
    E       assert ('commit' == 'stop'
    E
    E         - stop
    E         + commit)
    E       AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb', '003-cc'], 'moves': 0, ...}

### Call 161

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "no_marshal_reply or unvouched_ruling or put_back_lands or stop_ruling or continue_ruling or order_ruling" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    6 passed in 26.14s

### Call 162

Command:
    sed -n 1,80p tests/test_patch_round.py | grep -n "import\|^from\|^def \|_load" ; grep -n "^def _\w*(" tests/test_patch_round.py | head -30
Exit: 0
Stages: 0 0
Output:
    44:def _folder(root: Path) -> Path:
    48:def _start(root: Path, capsys, model: str | None = None) -> tuple[int, dict]:
    52:def _patch(root: Path, capsys, words: str | None = None) -> tuple[int, dict]:
    56:def _verdicts(root: Path, capsys, record: bool = False) -> dict:
    60:def _files(folder: Path) -> dict[str, bytes]:
    65:def _report(root: Path, k: int, *built: str) -> Path:
    74:def no_evidence_check(monkeypatch):
    34:def _ready(tmp_path: Path, ledger: str = LEDGER, check: str = "true", extra: str = "") -> Path:
    44:def _folder(root: Path) -> Path:
    48:def _start(root: Path, capsys, model: str | None = None) -> tuple[int, dict]:
    52:def _patch(root: Path, capsys, words: str | None = None) -> tuple[int, dict]:
    56:def _verdicts(root: Path, capsys, record: bool = False) -> dict:
    60:def _files(folder: Path) -> dict[str, bytes]:
    65:def _report(root: Path, k: int, *built: str) -> Path:
    460:def _stop_on_a_red_gate(root: Path, capsys, k: int) -> None:
    478:def _to_done(root: Path, capsys, k: int) -> None:
    578:def _core():
    735:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    754:def _reviewed(root: Path, capsys, roles: list[str], asks: dict[str, str] | None = None) -> None:
    770:def _arbitrated(root: Path, text: str) -> Path:

### Call 163

Command:
    grep -ln "^from test_\|^import test_" tests/*.py | head; grep -n "needs_uv" tests/test_patch_round.py | head -3
Exit: 0
Stages: 1 0
Output:
    tests/test_adoption.py
    tests/test_checkout.py
    tests/test_evidence_record.py
    tests/test_factory_loop.py
    tests/test_gate_queue.py
    tests/test_pr_reading.py
    tests/test_proposal_lifecycle.py
    tests/test_record_lifecycle.py
    tests/test_record_pull_request.py
    tests/test_release_lifecycle.py

### Call 164

Command:
    grep -n "^from test_\|^import test_" tests/test_factory_loop.py tests/test_gate_queue.py tests/test_checkout.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_loop.py:54:from test_evidence_record import HOST_PATTERN, base_redacts
    tests/test_gate_queue.py:32:from test_board import MACHINE, QUEUED, READ_AT, _cpu, _nodes, _run_cards, _text, needs_node
    tests/test_checkout.py:13:import test_pull_request as pr

### Call 165

Command:
    grep -n "^def _conflicting\|^def _resolving" -A25 tests/test_train.py | head -60
Exit: 0
Stages: 0 0
Output:
    1736-def test_a_train_resolution_is_reviewed_before_it_closes(tmp_path, capsys) -> None:
    1737-    """R4: a stack conflict resolved in change 2 is reviewed by every reviewer at its depth after
    1738-    the tip's gate passes; `land --close` refuses it while that review is missing."""
    1739-    root, trees = _conflicting(tmp_path)
    1740-    _begin(root, capsys)
    1741-    readings = drive_train(
    1742-        factory, root, capsys, resolve=_resolving, until=lambda o: o.get("next") == "review"
    1743-    )
    1744-    last = readings[-1]
    1745-    assert last["change"] == trees[1].name and set(last["verdict"]["missing"]) == set(REVIEWED), (
    1746-        last
    1747-    )
    1748-    steps = [(r["next"], r.get("change")) for r in readings]
    1749-    assert ("resolve", trees[1].name) in steps and ("gate", trees[1].name) in steps
    1750-    assert steps.index(("gate", trees[1].name)) < steps.index(("review", trees[1].name))
    1751-    code, out = _run(capsys, factory.landing.cmd_land_close, trees[1], "002")
    1752-    assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
    1753-    assert _git(root, "log", "-1", "--format=%s", "main") == "init", "nothing closed"
    1754-    readings = drive_train(factory, root, capsys, resolve=_resolving)
    1755-    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]

### Call 166

Command:
    grep -n "replayed" plugins/factory/scripts/train.py | head -20; grep -n "def test.*replay" tests/test_train.py
Exit: 0
Output:
    1017:                        replayed=bool(mine.get("replayed")),
    1617:    stacking (no `runs/land-resolved`, no `conflict` or `replayed` in its entry); and the newest
    1634:    if mine.get("conflict") or mine.get("replayed") or (folder / "runs" / "land-resolved").exists():
    2007:            # A resolution a review or a refusal stopped on is never replayed (289 R5).
    2017:                conflict=None, replayed=None)  # fmt: skip
    2813:    if nxt == "resolve" and (reading.get("replayed") or reading.get("retried")):
    3155:# the change's pre-train commit by a gate's ejection, and replayed on its next stack while each
    3160:# The third line of `runs/land-resolved` when its round's resolution was replayed, for the
    3162:REPLAYED = "replayed"
    3211:    written: True when it was replayed (289 R6)."""
    3263:    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
    3350:            mine["replayed"] = _replay(root, folder, mine)
    3374:    # The replayed commit's own paths and the index as the resolution left it, each read once,
    3376:    replayed, staged = _replayed(root), _staged(root)
    3377:    if replayed is None or staged is None:
    1847:def test_a_gate_ejected_resolution_is_replayed_on_the_next_stack(tmp_path, capsys) -> None:
    1890:def test_a_resolution_whose_side_changed_is_not_replayed(tmp_path, capsys) -> None:
    1922:def test_a_replay_never_writes_through_a_symlink(tmp_path, capsys, monkeypatch, how) -> None:
    1959:def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:
    2535:def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:

### Call 167

Command:
    sed -n 1845,1890p tests/test_train.py
Exit: 0
Output:
        assert len(resolving) == 1 and resolving[0]["replayed"] is True, resolving
        folder = _folder(second)
        n = factory.land_round(folder)
        assert not (folder / "build" / f"land-{n}.md").exists(), "no resolver's report"
        prompt, _, _ = factory._land_task(second, folder, "land-review", "code")
        assert "runs/land-resolution" in prompt and f"build/land-{n}.md" not in prompt, prompt
        cfg, _ = factory.load_config(second)
        found = factory.landing.land_verdict(second, folder, cfg, n)
        assert found["next"] == "review" and set(found["missing"]) == set(REVIEWED), found
        assert factory.landing.LANDING_RESOLVED in factory.landing.resolution_signals(
            second, folder, cfg
        )
        assert _git(second, "show", "HEAD:README.md") == "first's one, and second's\ntwo\nthree"
        last = drive_train(factory, root, capsys, resolve=_no_resolver)[-1]
        assert last["next"] == "done" and last["landed"] == [second.name], last
        assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


    @needs_uv
    def test_a_resolution_whose_side_changed_is_not_replayed(tmp_path, capsys) -> None:

### Call 168

Command:
    sed -n 14,33p tests/test_patch_round.py; tail -5 tests/test_patch_round.py
Exit: 0
Output:
        _gate_config,
        _git,
        _on_main,
        _run,
        factory,
    )

    # A patch round is the person's (R10): this suite may run inside a builder's own session.
    pytestmark = pytest.mark.usefixtures("as_the_person")
    ROOT = Path(__file__).resolve().parents[1]
    CHANGED = "- [x] D1 (code round 1, default): Page at 50? → decided: 100\n"
    LEDGER = "# Decisions\n\n" + CHANGED
    WORDS = "- [x] R1 (person, patch): name the flag keep_drafts\n"


        """581 R12 (a): a builder's `- FIXED:` line is read in backticks, indented, or holding a `;`
        (each part too), and each name in backticks inside it is a part of its own, as real builder
        reports write their tagged lines; a text under 4 characters, or a line in a fence, names
        nothing."""
        assert factory.patch_round.fixed_lines(f"Fixed.\n{line}\n") == want

### Call 169

Command:
    cat >> tests/test_patch_round.py <<'EOF'


    @trains.needs_uv
    def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys) -> None:
        """596 R8 (a): a change whose train round kept a line asks the marshal (`round`) before each
        further round the train opens on it, never before its first, and only once 581's halts find
        nothing: the fourth round halts the train for the person (`eject`, `cause` `patch`) with no
        call asked for it."""
        marshal = trains._ruling(round="RULING: CONTINUE\nWHY: another round\n")
        root, trees, readings = trains._round_called(
            tmp_path, capsys, marshal, n=2, until=lambda r: r["next"] == "eject"
        )
        name = trees[1].name
        steps = [(r["next"], r.get("why"), r.get("failure")) for r in readings]
        patches = [i for i, s in enumerate(steps) if s[0] == "patch"]
        assert len(patches) == 3, steps
        calls = [(i, s[2]) for i, s in enumerate(steps) if s[:2] == ("marshal", "round")]
        assert [f for _, f in calls] == [f"kept {name} patch-1", f"kept {name} patch-2"], steps
        assert calls[0][0] > patches[0] and calls[0][0] == patches[1] - 1, "first round: no call"
        assert calls[1][0] == patches[2] - 1, "asked just before the third round"
        last = readings[-1]
        assert (last["next"], last["cause"]) == ("eject", "patch") and "fourth" in last["reason"], last
        assert [r["why"] for r in marshal.seen] == ["plan", "round", "round"], "none for the halt"
    EOF
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    s=s.replace('''import pytest
    from factory_helpers import (''','''import pytest
    import test_train as trains
    from factory_helpers import (''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-250 | head
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 9.09s

### Call 170

Command:
    cat >> tests/test_train.py <<'EOF'


    def _crafted(root: Path, failures: list[dict], last_patch: str | None) -> None:
        """The train's state given earlier failure rows and the change patched last, as a train whose
        rounds ran before would hold them."""
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state.update(failures=failures, last_patch=last_patch)
        path.write_text(json.dumps(state), encoding="utf-8")


    @needs_uv
    def test_a_repeated_patcher_and_broken_pair_calls_the_marshal(tmp_path, capsys) -> None:
        """596 R8 (b): a failure whose pair (the change patched last, the change it hit) the train
        recorded before, two different changes, asks the marshal (`loop`) before the rule's step, here
        once A's patch broke B and B's broke A, then A's breaks B again; the same failure with no such
        pair earlier, or a pair of one change with itself, asks nothing and patches."""
        rows = {}
        for side, (earlier, last) in {
            "loop": (["001-aa", "002-bb"], "001-aa"),
            "none": ([], "001-aa"),
            "self": (["002-bb", "002-bb"], "002-bb"),
        }.items():
            where = tmp_path / side
            where.mkdir()
            root, trees = _three(where, check="true", n=2)
            _begin(root, capsys, "person")
            drive_train(factory, root, capsys, until=lambda r: r["next"] == "commit")
            a, b = (t.name for t in trees)
            failures = [
                {"key": "gate 002-bb/build/land-1.gate.md attempt 1", "cause": "gate",
                 "hit": earlier[1], "after": earlier[0]},
                {"key": "gate 001-aa/build/land-1.gate.md attempt 2", "cause": "gate",
                 "hit": a, "after": b},
            ] if side == "loop" else ([{"key": "k", "cause": "gate", "hit": b, "after": b}]
                                      if side == "self" else [])  # fmt: skip
            _crafted(root, failures, last)
            review, arbitrate = _keeping_once(b)
            readings = drive_train(
                factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
                marshal=_ruling(loop="RULING: CONTINUE\nWHY: once more\n"),
                until=lambda r: r["next"] == "patch",
            )  # fmt: skip
            rows[side] = [(r["next"], r.get("why"), r.get("failure")) for r in readings]
        asked = [s for s in rows["loop"] if s[0] == "marshal" and s[1] != "plan"]
        assert asked == [("marshal", "loop", "review 002-bb land-1")], rows["loop"]
        for side in ("none", "self"):
            assert not [s for s in rows[side] if s[0] == "marshal"], (side, rows[side])


    @needs_uv
    def test_a_second_resolution_calls_the_marshal(tmp_path, capsys) -> None:
        """596 R8 (c): a change whose stack conflict the resolver already resolved in this train,
        which conflicts again once the base moves under the train, asks the marshal (`resolution`)
        before the resolver runs a second time; its first resolution, and the first change's own
        first, ask nothing; `CONTINUE` takes the rule's step, the resolver, and the batch lands."""
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        marshal = _ruling(resolution="RULING: CONTINUE\nWHY: resolve it again\n")

        def resolve(tree: Path, files: list[str]) -> None:
            assert files == ["README.md"], files
            own = "first's" if tree == trees[0] else "second's"
            (tree / "README.md").write_text(f"base's one, {own}\ntwo\nthree\n", encoding="utf-8")

        readings = drive_train(factory, root, capsys, resolve=_resolving, marshal=marshal,
                               until=lambda r: r["next"] == "close")  # fmt: skip
        assert [r["why"] for r in marshal.seen] == ["plan"], "a first resolution asks nothing"
        (root / "README.md").write_text("base's one\ntwo\nthree\n", encoding="utf-8")
        _git(root, "commit", "-q", "-am", "the base moves under the train")
        readings += drive_train(factory, root, capsys, resolve=resolve, marshal=marshal)
        steps = [(r["next"], r.get("change"), r.get("why")) for r in readings]
        second = trees[1].name
        at = steps.index(("marshal", second, "resolution"))
        assert steps[at + 1] == ("resolve", second, None), steps
        assert [s for s in steps if s[2] == "resolution"] == [steps[at]], "once"
        assert readings[at]["failure"].startswith(f"conflict {second} land-"), readings[at]
        assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]


    @needs_uv
    def test_each_failure_records_who_broke_whom(tmp_path, capsys) -> None:
        """596 R9: each failure is recorded once, keyed so a rereading adds nothing: a red the bisect
        lays on a change (`gate`), a landing round that stops with kept lines (`review`) and a stack
        conflict the resolver must resolve (`conflict`), each with the change it hit and the train
        round amended most recently before it (`after`, none before any); a replayed conflict is no
        failure."""
        root, trees = _red_middle(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "person")
        review, arbitrate = _keeping_once(names[2])
        patches: list[str] = []

        def second(r: dict) -> bool:
            patches.extend([r["change"]] if r["next"] == "patch" else [])
            return len(patches) == 2

        drive_train(factory, root, capsys, builder=_fixing, review=review, arbitrate=arbitrate,
                    until=second)  # fmt: skip
        rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
        assert [(r["cause"], r["hit"], r["after"]) for r in rows] == [
            ("gate", names[1], None), ("review", names[2], names[1]),
        ], rows
        assert rows[0]["key"].startswith(f"gate {names[2]}/build/land-1.gate.md"), rows
        assert rows[1]["key"] == f"review {names[2]} land-1", rows
        for _ in range(2):
            _run(capsys, factory.train.cmd_train, root)
        again = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
        assert again == rows, "a rereading records nothing twice"

        other = tmp_path / "conflict"
        other.mkdir()
        flag = other / "red"
        flag.write_text("red\n", encoding="utf-8")
        root, trees = _conflicting(other, check=_red_while(flag))
        with pytest.MonkeyPatch.context() as mp:
            mp.setattr(factory.train, "TRAIN_PATCHERS", ())  # ejects a gate's fault, as autopilot's
            _begin(root, capsys)
            drive_train(factory, root, capsys, resolve=_resolving,
                        until=lambda r: r["next"] == "gate")  # fmt: skip
            rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
            assert [(r["key"], r["cause"], r["hit"], r["after"]) for r in rows] == [
                (f"conflict {trees[1].name} land-1", "conflict", trees[1].name, None)
            ], rows
            drive_train(factory, root, capsys, resolve=_resolving)
        flag.unlink()
        _begin(root, capsys, "person", trees[1].name, trees[0].name if False else trees[1].name)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 171

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    flag.unlink()
        _begin(root, capsys, "person", trees[1].name, trees[0].name if False else trees[1].name)
    '''
    new='''    flag.unlink()
        _begin(root, capsys, "person", trees[1].name)
        readings = drive_train(factory, root, capsys, resolve=_no_resolver,
                               until=lambda r: r["next"] == "review")  # fmt: skip
        assert [r["replayed"] for r in readings if r["next"] == "resolve"] == [True], readings
        assert json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"] == []
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "repeated_patcher or second_resolution_calls or who_broke_whom" 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
        with self.open(mode='r', encoding=encoding, errors=errors) as f:
    mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None
                 errors=None, newline=None):
    >       return io.open(self, mode, buffering, encoding, errors, newline)
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1238/popen-gw2/test_each_failure_records_who_0/host/.git/sdlc-factory-train.json'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    1 failed, 2 passed in 9.75s

### Call 172

Command:
    uv run --group dev pytest -q tests/test_train.py -k "who_broke_whom" 2>&1 | grep -E "^tests/test_train.py:[0-9]+" | head
Exit: 0
Stages: 1 0 0
Output:
    tests/test_train.py:8150:

### Call 173

Command:
    sed -n 8146,8152p tests/test_train.py
Exit: 0
Output:
            return len(patches) == 2

        drive_train(factory, root, capsys, builder=_fixing, review=review, arbitrate=arbitrate,
                    until=second)  # fmt: skip
        rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
        assert [(r["cause"], r["hit"], r["after"]) for r in rows] == [
            ("gate", names[1], None), ("review", names[2], names[1]),

### Call 174

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''def _keeping_once(name: str):
        """`_keeping()`'s landing round, its behaviour check asking only in the change's first landing
        round: a re-stacked change's next round passes."""
        review, arbitrate = _keeping(name)

        def once(folder: Path, n: int, role: str) -> None:
            if n == 1:
                return review(folder, n, role)'''
    new='''def _keeping_once(name: str):
        """`_keeping()`'s landing round, its behaviour check asking only in the first landing round
        of the change's that it reads: a later round passes."""
        review, arbitrate = _keeping(name)
        first: list[int] = []

        def once(folder: Path, n: int, role: str) -> None:
            if folder.name == name and not first:
                first.append(n)
            if folder.name != name or n == first[0]:
                return review(folder, n, role)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_train.py -k "who_broke_whom or put_back_lands or order_ruling or stop_ruling or continue_ruling or repeated_patcher" 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: [{'key': 'gate 003-cc/build/land-1.gate.md attempt 1', 'cause': 'gate', 'hit': '002-bb', 'after': None}, {'key': 'review 003-cc land-2', 'cause': 'review', 'hit': '003-cc', 'after': '002-bb'}]
    E       assert 'review 003-cc land-2' == 'review 003-cc land-1'
    E
    E         - review 003-cc land-1
    E         ?                    ^
    E         + review 003-cc land-2
    E         ?                    ^
    tests/test_train.py:8158: AssertionError
    1 failed, 5 passed in 20.17s

### Call 175

Command:
    sed -i '' 's/    assert rows\[1\]\["key"\] == f"review {names\[2\]} land-1", rows/    assert rows[1]["key"] == f"review {names[2]} land-2", "its round as re-stacked on the patch"/' tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "who_broke_whom" 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 421 deselected in 17.15s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 176

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    second = trees[1].name
        at = steps.index(("marshal", second, "resolution"))'''
    new='''    second = trees[1].name
        assert ("marshal", second, "resolution") in steps, steps
        at = steps.index(("marshal", second, "resolution"))'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 177

Command:
    uv run --group dev pytest -q -n 4 tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first tests/test_train.py::test_a_repeated_patcher_and_broken_pair_calls_the_marshal tests/test_train.py::test_a_second_resolution_calls_the_marshal tests/test_train.py::test_each_failure_records_who_broke_whom 2>&1 | grep -E "^E   |passed|failed" | cut -c1-160 | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: [('marshal', '001-first', 'plan'), ('commit', '001-first', None), ('commit', '002-second', None), ('stack', '002-second', None), ('resol
    E       assert ('marshal', '002-second', 'resolution') in [('marshal', '001-first', 'plan'), ('commit', '001-first', None), ('commit', '002-second', None), ('st
    E       AssertionError: [{'key': 'gate 003-cc/build/land-1.gate.md attempt 1', 'cause': 'gate', 'hit': '002-bb', 'after': None}, {'key': 'review 003-cc land-2',
    E       assert [('gate', '00...03-cc', None)] == [('gate', '00...c', '002-bb')]
    E
    E         At index 1 diff: ('review', '003-cc', None) != ('review', '003-cc', '002-bb')
    E         Use -v to get more diff
    E       AssertionError: [('commit', None, None), ('commit', None, None), ('stack', None, None), ('gate', None, None), ('review', None, None), ('arbitrate', None
    E       assert [] == [('marshal', ...2-bb land-1')]
    E
    E         Right contains one more item: ('marshal', 'loop', 'review 002-bb land-1')
    E         Use -v to get more diff

### Call 178

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: [('marshal', 'plan', None), ('commit', None, None), ('commit', None, None), ('stack', None, None), ('gate', None, None), ('review', None, None), ...]
    E       assert [] == ['kept 002-bb...2-bb patch-2']
    E
    E         Right contains 2 more items, first extra item: 'kept 002-bb patch-1'

### Call 179

Command:
    git diff --stat plugins/factory/scripts/train.py && uv run --group dev pytest -q -n 4 tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first tests/test_train.py::test_a_repeated_patcher_and_broken_pair_calls_the_marshal tests/test_train.py::test_a_second_resolution_calls_the_marshal tests/test_train.py::test_each_failure_records_who_broke_whom 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/train.py | 645 +++++++++++++++++++++++++++++++++++++--
     1 file changed, 625 insertions(+), 20 deletions(-)
    4 passed in 12.81s

### Call 180

Command:
    grep -n "^def _named_gate" plugins/factory/scripts/train.py
Exit: 0
Output:
    1333:def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:

### Call 181

Command:
    grep -n "\"gate\"" plugins/factory/scripts/patch_round.py | head -20; grep -n "^## gate" -A3 plugins/factory/prompts/patch.md
Exit: 0
Output:
    383:                 "recorded": False, "train": False, "kept": [], "gate": None}  # fmt: skip
    410:    gate = factory.patch_path(folder, k, "gate")
    420:        return {**out, "next": "gate"}
    423:            return {**out, "next": "gate"}
    428:        return {**out, "next": "gate"}
    496:        return {**out, "next": "check", "gate": gate_due}
    597:    if cause == "gate":
    791:    if red := need.get("gate"):
    914:        if ask["gate"]:
    915:            red = (folder.parent / ask["gate"]["file"]).relative_to(root).as_posix()
    916:            told.append(factory.prompt_part("patch", "gate", file=red))
    934:            red = ask["gate"] or {}
    32:## gate
    33-
    34-The landing gate failed on the stack up to this change: read ${file}, fix what it shows, and name each failure you fixed on a line of its own, `- FIXED: <the failing test or check, as the output names it>`. If nothing in this change caus
    35-

### Call 182

Command:
    sed -n 895,945p plugins/factory/scripts/patch_round.py; sed -n 780,800p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        if terms is None:
            return None, why
        tree = factory.worktree_tree(root)
        if tree is None:
            return None, "git couldn't write the worktree's tree"
        untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        work = factory.work_rel(root) + "/"
        k = max(factory.patch_rounds(folder), default=0) + 1
        lines = [f"OPENED-BY: train {began}", f"CAUSE: {need['cause']}"]
        lines += [f"KEPT: {line}" for line in need.get("kept") or []]
        if red := need.get("gate"):
            lines.append(f"GATE: {red['file']} attempt {red['attempt']}")
        lines += [
            f"TERMS: {kind}: {item}" for kind in factory.TERMS_SAID for item in sorted(terms[kind])
        ]
        lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
        text = "\n".join(lines) + "\n"
        path = factory.patch_path(folder, k, "ask")
        try:

### Call 183

Command:
    sed -n 870,894p plugins/factory/scripts/patch_round.py | grep -n "def " ; grep -n "patch_task(" tests/*.py | head -3
Exit: 0
Stages: 0 0
Output:
    5:def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    tests/test_patch_round.py:794:    prompt, target, _ = factory.patch_round._patch_task(root, folder, "patch-arbitrate", "arbiter")

### Call 184

Command:
    cat >> tests/test_train.py <<'EOF'


    def _red_saying(where: Path, cc: dict | None = None) -> tuple[Path, list[Path]]:
        """`_red_middle()` with a check that says what it refuses (`FAIL bad.txt`), the red tip's
        output the marshal quotes; `cc` is what change 3 writes."""
        root = _repo(where, SAYS_FAIL)
        trees = [
            _ready(root, "aa", {"aa.txt": "aa\n"}),
            _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
            _ready(root, "cc", cc or {"cc.txt": "cc\n"}),
        ]
        return root, trees


    FAULT_BB = "RULING: FAULT 002\nWHY: bb adds bad.txt, which the check refuses\nEVIDENCE: FAIL bad.txt\n"


    def _bisected(readings: list[dict], upto: int) -> list[dict]:
        """The gates of a prefix below the tip among `readings[:upto]`: the bisect's."""
        return [r for r in readings[:upto] if r["next"] == "gate" and r.get("prefix", 0) < r.get("of", 0)]


    @needs_uv
    def test_a_quoted_fault_skips_the_bisect(tmp_path, capsys) -> None:
        """596 R24: a red tip with three live changes asks the marshal (`fault`) before any bisect; a
        `FAULT 002` whose evidence is a line of the red output naming a path only change 2 edits is
        accepted: change 2's patch round opens on the tip's red, no bisect gate runs, the failure is
        recorded on change 2, the patch prompt names the red where it is, the call's record says the
        bisect was skipped, and the tip is gated again before any close."""
        root, trees = _red_saying(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "person")
        marshal = _ruling(fault=FAULT_BB)
        readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
                               until=lambda r: r["next"] == "patch-build")  # fmt: skip
        at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
        call = readings[at]
        assert call["change"] == names[2] and call["failure"].startswith(f"gate {names[2]}/build/")
        patch = readings[at + 1]
        assert (patch["next"], patch["change"], patch["cause"]) == ("patch", names[1], "gate"), patch
        assert not _bisected(readings, len(readings)), "no bisect gate"
        rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
        assert [(r["key"], r["cause"], r["hit"]) for r in rows] == [(call["failure"], "gate", names[1])]
        prompt, _, _ = factory.patch_round._patch_task(trees[1], _folder(trees[1]), "patch", "builder")
        red = _folder(trees[2]) / patch["gate"]["file"].split("/", 1)[1]
        assert f"read {red.as_posix()}, fix" in prompt, prompt
        checked = _checked(root, names[2], call["call"])
        assert "EVIDENCE: FAIL bad.txt\n" in checked and "OUTCOME: acted, bisect skipped" in checked
        rest = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal)
        steps = [(r["next"], r.get("change")) for r in rest]
        first_close = next(i for i, s in enumerate(steps) if s[0] == "close")
        assert ("gate", names[2]) in steps[:first_close], "the tip gated again"
        assert rest[-1]["next"] == "done" and rest[-1]["landed"] == names, rest[-1]


    @needs_uv
    def test_a_fault_quoting_a_line_not_in_the_red_still_bisects(tmp_path, capsys) -> None:
        """596 R24: a `FAULT` whose `EVIDENCE:` line isn't word for word in the red attempt's output
        is refused, its reason recorded, and the red tip is bisected as today."""
        root, trees = _red_saying(tmp_path)
        _begin(root, capsys, "person")
        marshal = _ruling(fault="RULING: FAULT 002\nWHY: bb\nEVIDENCE: FAIL bb.txt\n")
        readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
                               until=lambda r: r["next"] == "patch")  # fmt: skip
        at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
        said = readings[at + 1]["marshal"][0]
        assert said["outcome"].startswith("fell back: EVIDENCE 'FAIL bb.txt' isn't in the red output")
        assert _bisected(readings, len(readings)), "bisected"
        assert readings[-1]["change"] == trees[1].name


    @needs_uv
    def test_a_fault_on_a_path_another_live_change_edits_still_bisects(tmp_path, capsys) -> None:
        """596 R24: a `FAULT 002` quoting a red line that names a path another live change edits too,
        and that no vouched red of change 2's own holds, is refused and the tip bisected; the same
        line held by a vouched red in change 2's own folder, from an earlier train, is accepted."""
        for side in ("shared", "own"):
            where = tmp_path / side
            where.mkdir()
            root, trees = _red_saying(where, cc={"cc.txt": "cc\n", "bad.txt": "bad\n"})
            if side == "own":
                folder = _folder(trees[1])
                text = "GATE: FAIL\n\n## Attempt 1\n\nexit: 1\n\n```\nFAIL bad.txt\n```\n"
                record = folder / "build" / "land-0.gate.md"
                factory._vouch(trees[1], folder, record, text)
                record.write_text(text, encoding="utf-8")
            _begin(root, capsys, "person")
            readings = drive_train(factory, root, capsys, builder=_fixing,
                                   marshal=_ruling(fault=FAULT_BB),
                                   until=lambda r: r["next"] == "patch")  # fmt: skip
            at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
            said = readings[at + 1]["marshal"][0]
            if side == "shared":
                assert said["outcome"] == (
                    f"fell back: EVIDENCE 'FAIL bad.txt' is in no red gate of {trees[1].name}'s own "
                    f"and names no path only {trees[1].name} edits"
                ), said
                assert _bisected(readings, len(readings)), "bisected"
            else:
                assert said["outcome"] == "acted", said
                assert not _bisected(readings, len(readings)) and readings[-1]["change"] == trees[1].name


    @needs_uv
    def test_the_same_evidence_red_after_the_round_bisects(tmp_path, capsys) -> None:
        """596 R24: a red after the accepted fault's round that still holds a line given as evidence
        for it gets no second `fault` call: it is bisected as today."""
        root, trees = _red_saying(tmp_path)
        _begin(root, capsys, "person")
        marshal = _ruling(fault=FAULT_BB)
        readings = drive_train(factory, root, capsys, builder=_adding, marshal=marshal,
                               until=lambda r: r["next"] == "patch" and r.get("call") is None
                               and sum(x["next"] == "patch" for x in []) == 0 and _two(r))  # fmt: skip
    EOF
    echo
Exit: 0
Output:
    (Bash completed with no output)

### Call 185

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    i=s.index('''    root, trees = _red_saying(tmp_path)
        _begin(root, capsys, "person")
        marshal = _ruling(fault=FAULT_BB)
        readings = drive_train(factory, root, capsys, builder=_adding, marshal=marshal,''')
    s=s[:i]+'''    root, trees = _red_saying(tmp_path)
        config = root / ".sdlc" / "config.toml"
        config.write_text(config.read_text("utf-8") + 'round_check = "true"\\n', encoding="utf-8")
        _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")
        _begin(root, capsys, "person")
        marshal = _ruling(fault=FAULT_BB)
        patches: list[dict] = []

        def second(r: dict) -> bool:
            patches.extend([r] if r["next"] == "patch" else [])
            return len(patches) == 2

        readings = drive_train(factory, root, capsys, builder=_adding, marshal=marshal, until=second)
        assert [r["why"] for r in marshal.seen].count("fault") == 1, "no second fault call"
        end = next(i for i, r in enumerate(readings) if r["next"] == "patch-end")
        assert _bisected(readings[end:], len(readings) - end), "the second red bisected"
        assert patches[1]["change"] == trees[1].name, patches[1]
    '''
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "quoted_fault or not_in_the_red or another_live_change_edits or same_evidence_red" 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E               AssertionError: {'call': 1, 'why': 'fault', 'change': '003-cc', 'failure': 'gate 003-cc/build/land-1.gate.md attempt 1', ...}
    E               assert 'acted' == 'fell back: E... 002-bb edits'
    E
    E                 - fell back: EVIDENCE 'FAIL bad.txt' is in no red gate of 002-bb's own and names no path only 002-bb edits
    E                 + acted
    tests/test_train.py:8279: AssertionError
    1 failed, 3 passed in 8.77s

### Call 186

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    start=s.index('@needs_uv\ndef test_a_fault_on_a_path_another_live_change_edits_still_bisects')
    end=s.index('@needs_uv\ndef test_the_same_evidence_red_after_the_round_bisects')
    new='''@needs_uv
    def test_a_fault_on_a_path_another_live_change_edits_still_bisects(tmp_path, capsys) -> None:
        """596 R24: a `FAULT 002` quoting a red line that names a path another live change edits too
        (README.md, which changes 1 and 2 both edit), and that no vouched red of change 2's own holds,
        is refused and the tip bisected; the same line held by a vouched red in change 2's own folder,
        from an earlier train, is accepted."""
        for side in ("shared", "own"):
            where = tmp_path / side
            where.mkdir()
            root = _repo(where, 'if test -f bad.txt; then echo "FAIL README.md"; exit 1; fi')
            trees = [
                _ready(root, "aa", {"aa.txt": "aa\\n", "README.md": "aa's one\\ntwo\\nthree\\n"}),
                _ready(root, "bb", {"bad.txt": "bad\\n", "README.md": "one\\ntwo\\nbb's three\\n"}),
                _ready(root, "cc", {"cc.txt": "cc\\n"}),
            ]
            if side == "own":
                folder = _folder(trees[1])
                text = "GATE: FAIL\\n\\n## Attempt 1\\n\\nexit: 1\\n\\n```\\nFAIL README.md\\n```\\n"
                record = folder / "build" / "land-0.gate.md"
                factory._vouch(trees[1], folder, record, text)
                record.write_text(text, encoding="utf-8")
            _begin(root, capsys, "person")
            fault = "RULING: FAULT 002\\nWHY: bb's README\\nEVIDENCE: FAIL README.md\\n"
            readings = drive_train(factory, root, capsys, builder=_fixing, marshal=_ruling(fault=fault),
                                   until=lambda r: r["next"] == "patch")  # fmt: skip
            at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
            said = readings[at + 1]["marshal"][0]
            if side == "shared":
                assert said["outcome"] == (
                    f"fell back: EVIDENCE 'FAIL README.md' is in no red gate of {trees[1].name}'s own "
                    f"and names no path only {trees[1].name} edits"
                ), said
                assert _bisected(readings, len(readings)), "bisected"
            else:
                assert said["outcome"] == "acted", said
                assert not _bisected(readings, len(readings)) and readings[-1]["change"] == trees[1].name


    '''
    s=s[:start]+new+s[end:]
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "another_live_change_edits" 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E               AssertionError: {'call': 1, 'why': 'fault', 'change': '003-cc', 'failure': 'gate 003-cc/build/land-1.gate.md attempt 1', ...}
    E               assert 'fell back: E... 002-bb edits' == 'acted'
    E
    E                 - acted
    E                 + fell back: EVIDENCE 'FAIL README.md' is in no red gate of 002-bb's own and names no path only 002-bb edits
    tests/test_train.py:8291: AssertionError
    1 failed, 425 deselected in 7.57s

### Call 187

Command:
    grep -n "^def read_gate_file\|^def gate_attempt_text\|^def _gate_text\|^def gate_text" plugins/factory/scripts/factory.py scripts/run_records.py | head; grep -rn "GATE: FAIL" tests/test_train.py | head -3
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:5563:def read_gate_file(path: Path) -> dict | None:
    tests/test_train.py:1422:    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
    tests/test_train.py:5541:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    tests/test_train.py:5593:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text

### Call 188

Command:
    sed -n 5563,5600p plugins/factory/scripts/factory.py; cat "$(ls -d <path-to-clone>/.sdlc/work 2>/dev/null)"/../../.git >/dev/null 2>&1; git log --all --format=%H -1 -- '.sdlc/work/*/build/land-1.gate.md' | head -1 | xargs -I{} git show {} --stat | head -5
Exit: 0
Output:
            elif in_tail and line.startswith("    "):
                attempts[-1]["tail"].append(line[4:])
            elif attempts and line.startswith("Command: "):
                attempts[-1]["command"] = line[len("Command: ") :].strip()
            elif attempts and (m := run_records.SCOPE_RE.match(line)):
                attempts[-1]["scope"] = m.group(1)
            elif attempts and (m := WORKTREE_RE.match(line)):
                attempts[-1]["worktree"] = m.group(1)
            elif attempts and (m := CHANGED_RE.match(line)):
                attempts[-1]["changed"] = m.group(1)
            elif attempts and (m := UNTRACKED_RE.match(line)):
                attempts[-1]["untracked"] = int(m.group(1))
            elif attempts and (m := REUSED_LINE_RE.match(line)):
                attempts[-1]["reused"] = m.group(1)
            elif attempts and (m := BISECTS_RE.match(line)):
    commit 1e0e9aec03186b5ecf842579a7545e3421f7b4c5
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Sat Dec 26 19:23:10 2026 +0800

        Close 585-triage-adopts-the-filed-issue

### Call 189

Command:
    git show 1e0e9aec03186b5ecf842579a7545e3421f7b4c5^2:.sdlc/work/585-triage-adopts-the-filed-issue/build/land-1.gate.md 2>/dev/null | head -20 || git show 1e0e9aec^1 --stat | head
Exit: 0
Stages: 128 0
Output:
    (Bash completed with no output)

### Call 190

Command:
    f=$(git log -1 --format=%H --diff-filter=A -- '.sdlc/work/*/build/round-1.gate.md'); git show --name-only --format= $f | grep gate.md | head -1 | xargs -I{} git show $f:{} | head -25
Exit: 0
Output:
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 6f9362de31a34a2807d17559d5f59db750a032af
    Changed: 249a7ad1bd4d5ffca406225e8d97170b1449cb6935ab54d0c10ca7f8b14f5a49
    Build: 59af403f08857cde
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 433.0s, ended 2026-12-26T06:25:31Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh
    Worktree: afeb99e1e38b39476ce8d48409863724842167ea
    Build: f44238423ff469eb

### Call 191

Command:
    sed -n 5600,5625p plugins/factory/scripts/factory.py | grep -n "in_tail = True" -B2; python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''            text = "GATE: FAIL\\n\\n## Attempt 1\\n\\nexit: 1\\n\\n```\\nFAIL README.md\\n```\\n"'''
    new='''            text = ("GATE: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nCommand: check\\nExit: 1\\n\\n"
                        "Last 20 lines of its output:\\n\\n    FAIL README.md\\n")  # an earlier train's'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "another_live_change_edits" 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    6-            attempts[-1]["source"] = m.group(1)
    7-        elif attempts and run_records.TAIL_RE.match(line):
    8:            in_tail = True
    1 passed, 425 deselected in 10.11s

### Call 192

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "quoted_fault or not_in_the_red or another_live_change_edits or same_evidence_red" 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    4 passed in 7.74s

### Call 193

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "quoted_fault or not_in_the_red or another_live_change_edits or same_evidence_red" 2>&1 | grep -E "^E   |passed|failed|^FAILED" | cut -c1-200 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x1081dd7a0>("fell back: EVIDENCE 'FAIL bb.txt' isn't in the red output")
    E        +    where <built-in method startswith of str object at 0x1081dd7a0> = 'acted'.startswith
    E               AssertionError: {'call': 1, 'why': 'fault', 'change': '003-cc', 'failure': 'gate 003-cc/build/land-1.gate.md attempt 1', ...}
    E               assert 'acted' == 'fell back: E... 002-bb edits'
    E
    E                 - fell back: EVIDENCE 'FAIL README.md' is in no red gate of 002-bb's own and names no path only 002-bb edits
    E                 + acted
    E       AssertionError: no second fault call
    E       assert 2 == 1
    E        +  where 2 = <built-in method count of list object at 0x10c71e7c0>('fault')
    E        +    where <built-in method count of list object at 0x10c71e7c0> = ['plan', 'fault', 'fault'].count
    FAILED tests/test_train.py::test_a_fault_quoting_a_line_not_in_the_red_still_bisects
    FAILED tests/test_train.py::test_a_fault_on_a_path_another_live_change_edits_still_bisects
    FAILED tests/test_train.py::test_the_same_evidence_red_after_the_round_bisects
    3 failed, 1 passed in 7.64s

### Call 194

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_quoted_fault_skips_the_bisect 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'cause'
    1 failed in 4.10s

### Call 195

Command:
    sed -i '' 's/    assert (patch\["next"\], patch\["change"\], patch\["cause"\]) == ("patch", names\[1\], "gate"), patch/    assert (patch["next"], patch["change"], patch.get("cause")) == ("patch", names[1], "gate"), patch/' tests/test_train.py && uv run --group dev pytest -q tests/test_train.py::test_a_quoted_fault_skips_the_bisect 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1278/test_a_quoted_faul
    E       assert ('gate', '001-aa', None) == ('patch', '002-bb', 'gate')
    E
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 196

Command:
    grep -n "and False\|_BROKEN\|lines\[:0\]" plugins/factory/scripts/*.py scripts/run_records.py; uv run --group dev pytest -q -n 4 tests/test_train.py -k "quoted_fault or not_in_the_red or another_live_change_edits or same_evidence_red" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    4 passed in 8.75s

### Call 197

Command:
    grep -n "^def test.*cancel" tests/test_train.py; grep -n "^def test_train_cancel_stops_after_the_step_in_flight\|^def test_a_cancel" -A60 tests/test_train.py | head -80
Exit: 0
Stages: 1 0
Output:
    3792:def test_train_run_cancels_between_steps(tmp_path, capsys, monkeypatch) -> None:

### Call 198

Command:
    sed -n 3780,3860p tests/test_train.py
Exit: 0
Output:
        assert (code, out.get("done")) == (0, True), out
        reviews = [c for c in calls() if c["change"] == second and c["agent"].startswith("reviewer-")]
        assert len(reviews) == len(REVIEWED), reviews
        assert max(c["start"] for c in reviews) < min(c["end"] for c in reviews), "together"
        assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


    # How long a killed-loop test waits for its loop to reach the point it is killed at, in seconds:
    # a bound on a hang, never a pause, since each poll ends the moment the marker file appears. The
    # loop's startup takes a minute or more on a loaded machine; one bound for every kill test.
    STARTED_WITHIN = 120


    @needs_uv
    @pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    @pytest.mark.real_processes
    def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
        """147 R8: a loop killed while a stand-in reviewer blocks leaves state a second `train --run`
        resumes from: every change closed once, and no branch carries another change's commit.
        147 R1: that `train --run`, its agents stood in for by a fake `claude`, ends `done` with three

### Call 199

Command:
    cat >> tests/test_train.py <<'EOF'


    @needs_uv
    @pytest.mark.real_processes
    def test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun(tmp_path, capsys, monkeypatch):
        """596 R18: a `train --cancel` asked while the marshal's step runs lets it finish and file its
        reply, then the loop exits `cancel` with the ruling unread; the rerun reads it, acts on it
        (here an `ORDER`) and lands the batch in that order, never asking the marshal again."""
        root, trees = _three(tmp_path, check="true", n=2)
        cancel = [sys.executable, str(SCRIPT), "train", "--cancel"]
        calls = fake_claude(tmp_path, monkeypatch, {
            "marshal": {"run": cancel, "reply": "RULING: ORDER 002, 001\nWHY: bb first\n"},
        })  # fmt: skip
        _begin(root, capsys)
        code, out, _ = _loop(root, capsys)
        assert code == 1 and out["stopped"]["next"] == "cancel", out
        assert (_folder(trees[0]) / "runs" / "marshal-1.md").is_file(), "its reply filed"
        [call] = factory.read_train(root)["marshal"]["calls"]
        assert call["outcome"] is None, "the ruling unread"
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert [(m["ruling"], m["outcome"]) for m in out["marshal"]] == [("ORDER 002, 001", "acted")]
        assert out["landed"] == [trees[1].name, trees[0].name], out
        assert [c["agent"] for c in calls()].count("marshal") == 1, "never asked again"
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 9.77s

### Call 200

Command:
    grep -n "ruled\|\"marshal\"" plugins/factory/scripts/train.py | sed -n 1,60p | grep -v "^2[0-5][0-9][0-9]:" 
Exit: 0
Stages: 0 0 0
Output:
    872:        return done("marshal", name, why=why, call=call["k"], failure=failure, reply=reply)
    921:            out["marshal"].append(_settle_call(main, cfg, state, trees, call))
    924:        if halt := state["marshal"].get("halt"):
    928:            if mine.get("fault_cause") == "marshal" and mine.get("fault"):
    929:                return ejecting(name, mine["fault"], "marshal")
    930:        if state["marshal"].get("plan") == "due":
    932:                state["marshal"]["plan"] = None
    934:                state["marshal"]["plan"] = "asked"
    1043:        if gate["next"] == "marshal":
    1407:            return {"next": "marshal", "change": live[-1], "failure": key, "red": red_at}
    2634:    "marshal": (("agent", "{change}", "--task", "marshal"),),
    2642:RUN_EJECTS = ("gate", "marshal")
    2953:           "gates_reused": gates_reused or [], "marshal": marshal or []}  # fmt: skip
    3015:    ruled: list[dict] = []
    3022:                        reused_gates, ruled)  # fmt: skip
    3041:        for said in reading.get("marshal") or []:
    3042:            ruled.append(said)
    3093:                    if nxt == "marshal":
    3438:    ruled = sorted(p.relative_to(folder) for p in (folder / "runs").glob("marshal-*.md"))
    3440:           factory.evidence.UNRECORDED, LAND_RESOLUTION, *ruled)  # fmt: skip

### Call 201

Command:
    uv run --group dev pytest -q -n 2 tests/test_train.py::test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun tests/test_train.py::test_every_train_step_has_its_commands 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'landed': ['001-aa', '002-bb'], 'live': [], 'moves': 0, 'register_moves': 0, ...}
    E       assert (0 == 1)
    1 failed, 1 passed in 9.06s

### Call 202

Command:
    uv run --group dev pytest -q -n 3 tests/test_train.py tests/test_land.py -k "command or RUN_STEPS or steps" 2>&1 | grep -E "^E   |passed|failed|^FAILED" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'accept {change}', 'agent {change} --task land-arbitrate', 'agent {change} --task land-checks', 'agent {change} --task land-mend --role {role}', 'agent {change} --task land-re
    E       assert {'accept {cha...k patch', ...} == {'accept {cha...marshal', ...}
    E
    E         Extra items in the right set:
    E         'agent {change} --task marshal'
    E         Use -v to get more diff
    FAILED tests/test_train.py::test_the_loop_runs_only_its_named_commands - Asse...
    1 failed, 137 passed in 10.26s

### Call 203

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py::test_with_no_marshal_reply_the_train_lands_as_today 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: never asked again
    E       assert 0 == 1
    E        +  where 0 = <built-in method count of list object at 0x10a07bdc0>('marshal')
    E        +    where <built-in method count of list object at 0x10a07bdc0> = ['reviewer-behaviour', 'reviewer-behaviour'].count

### Call 204

Command:
    uv run --group dev pytest -q tests/test_train.py::test_with_no_marshal_reply_the_train_lands_as_today 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb', '003-cc'], 'moves': 0, ...}
    E       assert (1, None) == (0, True)
    E
    E         At index 0 diff: 1 != 0

### Call 205

Command:
    uv run --group dev pytest -q -n 3 tests/test_train.py::test_with_no_marshal_reply_the_train_lands_as_today tests/test_train.py::test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun tests/test_train.py::test_the_loop_runs_only_its_named_commands 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    3 passed in 20.91s

### Call 206

Command:
    grep -n '_begin(root, capsys, "autopilot"\|by="autopilot"\|"autopilot")' tests/test_train.py | head -5; grep -n "def autopilot_running\|^def as_autopilot\|def autopiloting" tests/*.py tests/conftest.py | head
Exit: 0
Stages: 1 0
Output:
    4933:    _begin(root, capsys, "autopilot")
    6993:    _begin(root, capsys, "autopilot")
    7006:    _begin(root, capsys, "autopilot")

### Call 207

Command:
    sed -n 6980,7020p tests/test_train.py; sed -n 4920,4935p tests/test_train.py
Exit: 0
Output:
        root = _repo(tmp_path, "test ! -f bad.txt")
        config = root / ".sdlc" / "config.toml"
        config.write_text(
            config.read_text(encoding="utf-8") + '\n[review]\nsensitive = ["bad.txt"]\n',
    ) -> None:
        """456 R18: a change a train put back keeps its landing commit; the person's done patch round
        on it is amended into that commit when the next train names `commit` for it, before it sets
        `pre`: its paths, and a `Patched (patch-1): …` paragraph just before the trailers, once. An
        untracked path the ask record listed as there before the round is refused, named, until it is
        gone; `build/patch-1.amended`, vouched, keeps a rerun from amending twice; and it lands."""
        root = _build_repo(tmp_path, build=None)
        bb = _ready(root, "bb", {"bb.txt": "bb\n"})
        folder = _folder(bb)
        _move(root, 1)
        # Autopilot's train ejects on kept lines; a person's or an auto one patches in place (581 R2).
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)

### Call 208

Command:
    cat >> tests/test_train.py <<'EOF'


    @needs_uv
    def test_autopilots_train_meets_the_marshals_checks(tmp_path, capsys, monkeypatch) -> None:
        """596 R20: in a train `--by autopilot` the plan is checked as any other, a refused one
        keeping `land-check`'s order; a red tip asks the marshal (`fault`) before any bisect, and an
        accepted fault ejects the change (`cause` `gate`) with no patch round; a landing round's kept
        lines eject as before, with no call; no patch round's ask appears anywhere."""
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        root, trees = _red_saying(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "autopilot")
        marshal = _ruling(plan="RULING: ORDER 003, 002\nWHY: leave aa out\n", fault=FAULT_BB)
        readings = drive_train(factory, root, capsys, marshal=marshal)
        plan = readings[1]["marshal"][0]
        assert plan["outcome"] == f"fell back: ORDER leaves out {names[0]}, which is live", plan
        at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
        after = readings[at + 1]
        assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "gate"), after
        assert "the marshal laid it on" in after["reason"], after
        assert not _bisected(readings, at + 1), "no bisect before the eject"
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == [names[0], names[2]], last
        assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]

        other = tmp_path / "other"
        other.mkdir()
        root, trees = _three(other, check="true")
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(trees[1].name)
        marshal = _ruling()
        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                               marshal=marshal)  # fmt: skip
        assert [r["why"] for r in marshal.seen] == ["plan"], "no call on a kept line"
        assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [(trees[1].name, "review")]
        assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_autopilots_train_meets_the_marshals_checks 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-300 | head
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 10.15s

### Call 209

Command:
    uv run --group dev pytest -q tests/test_train.py::test_autopilots_train_meets_the_marshals_checks 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: {'refusals': ["autopilot never runs a patch round: it is the person's, behind their yes"]}
    tests/train_driver.py:239: AssertionError
    1 failed in 3.33s

### Call 210

Command:
    uv run --group dev pytest -q tests/test_train.py::test_autopilots_train_meets_the_marshals_checks 2>&1 | tail -1; grep -n "\"stop\", \"patch\")\|`stop` or `patch`" plugins/factory/scripts/train.py scripts/retro.py | head
Exit: 0
Output:
    1 passed in 10.26s
    zsh: command not found: stop
    plugins/factory/scripts/train.py:22:a change alone on the base whose round gate passed on the tree that lands reuses that gate, or runs
    plugins/factory/scripts/train.py:45:function lives here when it is the train's named entry or only code here calls it; one both halves
    plugins/factory/scripts/train.py:134:    an entry that isn't unmerged whose worktree column isn't blank, or an untracked one (`??`). A
    plugins/factory/scripts/train.py:140:        if xy not in UNMERGED and (xy == "??" or xy[1] != " ") and path not in allowed
    plugins/factory/scripts/train.py:152:    if fields is None or len(fields) % 2:
    plugins/factory/scripts/train.py:180:    changed it, whether it is staged or not. True when git can't hash it."""
    plugins/factory/scripts/train.py:184:    return mine is None or mine not in sides
    plugins/factory/scripts/train.py:190:    mine = state["changes"].get(name) or {}
    plugins/factory/scripts/train.py:231:    """Write the train's state, or remove it (None): the train is over, and its end is logged
    plugins/factory/scripts/train.py:257:    stacked commit, or the base's tip after a move)."""

### Call 211

Command:
    grep -n "EJECT_CAUSES" scripts/*.py tests/*.py | head; grep -n "def test.*eject.*cause\|def test.*cause" tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/retro.py:1858:EJECT_CAUSES = ("gate", "review", "refusal", "stop", "patch")
    scripts/retro.py:2241:    causes = {cause: 0 for cause in EJECT_CAUSES}
    scripts/retro.py:3562:    causes = ", ".join(f"{c} {e.get(c, 0)}" for c in EJECT_CAUSES)
    3378:def test_ready_causes_share_only_changes_with_the_split() -> None:
    3410:def test_ready_causes_read_an_older_split_as_it_was() -> None:
    3443:def test_the_late_causes_share_over_their_own_lines() -> None:
    3499:def test_lead_shares_ignore_the_cause_fields() -> None:
    3508:def test_idle_causes_share_only_changes_with_the_split() -> None:
    3521:def test_the_report_shows_idle_by_cause() -> None:
    4277:def test_autonomy_counts_read_each_mend_cause() -> None:
    4877:def test_retro_autonomy_names_stops_by_cause(tmp_path: Path) -> None:
    4896:def test_autonomy_text_names_stops_by_cause() -> None:
    5434:def test_an_answer_or_direction_run_counts_wholly_under_its_cause() -> None:

### Call 212

Command:
    sed -n 1850,1860p scripts/retro.py; sed -n 2225,2260p scripts/retro.py; grep -n "patch\b.*eject\|\"patch\": \|cause.*patch" tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
        bisected = {
            (commit, file) for c in lands for prefix, verdict, commit, file in c["train_gates"]
            if verdict == "FAIL" and prefix > 1
        }  # fmt: skip
        moves = [c["moves"] for c in lands if c["moves"] is not None]
        deep = [c["depth"] for c in found if c["depth"] is not None]

        def by_landing(c: dict) -> bool:
            return ((c["rec"].get("landed") or {}).get("by")) in ("auto", "person", "autopilot")

        def recorded(c: dict) -> bool:
            value = (c["rec"].get("landed") or {}).get("unreviewed")
            return value == "unknown" or isinstance(value, int)

        scoped = [c for c in lands if c["scoped"]]
        missed = [c for c in scoped if c["gate_ejections"]]
    486:    assert out["impacts"] == {"patch": 1}
    784:    assert out["impacts"] == {"patch": 1, "minor": 2}
    6241:    # 581 R5: a train halted on a change's patch rounds puts it back with the cause `patch`.
    6242:    halted = json.dumps({"at": "2026-10-01T11:00:00Z", "land": 1, "cause": "patch"}) + "\n"

### Call 213

Command:
    sed -n 6200,6290p tests/test_retro.py
Exit: 0
Output:
        assert landing["ejections"]["patch"] == 1, "581 R5: a patch halt is counted by its cause"
        assert (landing["ejections"]["total"], landing["ejections"]["changes"]) == (2, 2)
        assert landing["bisections"] == {"total": 1, "per_change": 0.5}
        assert landing["base_moves"] == {"total": 4, "per_change": 2.0, "changes": 2}
        assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
        assert landing["conflicts"] == {"landing": 1, "ship": 2}
        assert sdlc.CONFLICTS == sdlc.run_records.CONFLICTS, "one name for the record"


    def _ejected(*causes: str) -> str:
        return "".join(
            json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": c}) + "\n" for c in causes
        )


    def test_the_retro_counts_round_check_misses(tmp_path: Path) -> None:
        """321 R8: over the landed changes whose round gate ran a round check, the share a landing's
        gate then ejected; a change gated in full, or not landed, never counts. The round checks'
        seconds are a spread of their own, and each pillar's text prints its line."""
        root = _repo(tmp_path)

### Call 214

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    anchor='''def _ejected(*causes: str) -> str:'''
    new='''def test_a_marshal_put_back_counts_as_its_own_cause(tmp_path: Path) -> None:
        """596 R15: a change the marshal put back (`cause` `marshal` in its `runs/ejections.jsonl`)
        is counted under its own cause, beside the others and never folded into one of them; a window
        with none counts it 0."""
        root = _repo(tmp_path)
        red = "GATE: 1 PASS 0123456789ab 001-reopen-drafts/build/land-1.gate.md"
        put_back = json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "marshal"}) + "\\n"
        _factory(root, "001-reopen-drafts", {
            "decision.md": READY, "runs/land-step.md": _land_step(2),
            "runs/land-train.md": _train_record("001-reopen-drafts", 1, red),
            "build/land-1.gate.md": _gate_file(("PASS", 1, 0)),
            "runs/ejections.jsonl": put_back,
        })  # fmt: skip
        pipeline = _pipeline(root)
        landing = pipeline["landing"]
        assert landing["ejections"]["marshal"] == 1, landing["ejections"]
        assert landing["ejections"]["gate"] == 0 and landing["ejections"]["patch"] == 0
        text = sdlc.retro._pipeline_speed_text(pipeline, {})
        assert "(gate 0, review 0, refusal 0, stop 0, patch 0, marshal 1)" in text, text


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_a_marshal_put_back_counts_as_its_own_cause 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: Pipeline:
    E
    E         - Machines: machine unknown, 1 change.
    E         - Round gates, this window: none recorded; slot wait none recorded.

### Call 215

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_marshal_put_back_counts_as_its_own_cause 2>&1 | grep -E "Ejections"
Exit: 0
Stages: 1 0
Output:
    E         - Ejections: 1 (gate 0, review 0, refusal 0, stop 0, patch 0), in 1 of 1 landings.

### Call 216

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''# The causes a train ejects for (`train.py`'s `_record_ejection()`), each counted, 0 included.
    EJECT_CAUSES = ("gate", "review", "refusal", "stop", "patch")'''
    new='''# The causes a train ejects for (`train.py`'s `_record_ejection()`), each counted, 0 included:
    # `marshal` for a change the marshal put back (596 R15).
    EJECT_CAUSES = ("gate", "review", "refusal", "stop", "patch", "marshal")'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_retro.py'
    s=open(p).read()
    s=s.replace('''    assert "- Ejections: 2 (gate 1, review 0, refusal 0, stop 0, patch 1), in 2 of 2" in text, text''','''    assert "- Ejections: 2 (gate 1, review 0, refusal 0, stop 0, patch 1, marshal 0), in 2 of 2" in text''')
    open(p,'w').write(s)
    EOF
    grep -rn "stop 0, patch\|patch 0)\|patch 1)" tests/ docs/ plugins/ scripts/ README.md 2>/dev/null | grep -v "marshal" | head; uv run --group dev pytest -q -n 3 tests/test_retro.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    447 passed in 79.45s (0:01:19)

### Call 217

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop` or `patch`),'''
    new='''    puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop`, `patch` or
        `marshal`),'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "resolver" tests/test_metrics.py | head -10
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 218

Command:
    grep -n "Sdlc-Role\|\.sessions" tests/test_metrics.py | head -20; grep -n "^def session_roles" -A25 scripts/run_records.py
Exit: 0
Output:
    2794-    for path in (listing("runs") or "").splitlines():
    2795-        parts = path.split("/")
    2796-        if len(parts) != 2 or not parts[1].endswith(SESSIONS):
    2797-            continue
    2798-        role = parts[1].removesuffix(SESSIONS)
    2799-        for line in (show(path) or "").splitlines():
    2800-            if line.strip():
    2801-                roles[line.strip()] = RENAMED.get(role, role)
    2802-    return roles
    2803-
    2804-
    2805-def session_models(show) -> dict[str, str]:
    2806-    """The model each factory session ran on, by session id, from the change's
    2807-    `runs/costs.jsonl`, which `factory.py agent` appends a row to for every run. A line that
    2808-    doesn't parse, or names no session or model, is skipped; no file gives none."""
    2809-    models: dict[str, str] = {}
    2810-    for line in (show(COSTS.as_posix()) or "").splitlines():
    2811-        try:
    2812-            row = json.loads(line)
    2813-        except ValueError:

### Call 219

Command:
    sed -n 1990,2050p tests/test_metrics.py
Exit: 0
Output:
            _summary(_role_events(tmp_path, sessions, roles, models), way="factory")
        )

        def broken(*_):
            raise RuntimeError("a transcript shape nobody planned for")

        monkeypatch.setattr(metrics, "_behaviour", broken)
        s = _summary(_role_events(tmp_path, sessions, roles, models), way="factory")
        bad = metrics.trailers(s)
        assert s["coverage"].endswith(" behaviour=failed")
        keep = ("Sdlc-Totals", "Sdlc-Stage", "Sdlc-Tool")
        assert [ln for ln in bad if ln.startswith(keep)] == [ln for ln in good if ln.startswith(keep)]
        [role] = [ln for ln in bad if ln.startswith("Sdlc-Role:")]
        assert role.startswith("Sdlc-Role: builder runs=1 agent=")
        assert not any(f"{k}=" in role for k in (*BEHAVIOURS, "model"))
        assert not any(ln.startswith("Sdlc-Calls:") for ln in bad)


    def test_behaviour_trailers_carry_no_text(tmp_path: Path) -> None:
        """R11: numbers and names only: no command, path or output reaches a role's lines."""

### Call 220

Command:
    sed -n 595,650p tests/test_metrics.py
Exit: 0
Output:
        ])  # fmt: skip
        sub = folder / "sess-b" / "subagents"
        _write(sub, "agent-x1", [asst(2, "s1", tokens=3), asst(4, "s2", tokens=3)])
        (sub / "agent-x1.meta.json").write_text(
            json.dumps({"agentType": "Explore", "toolUseId": "a1"}), encoding="utf-8"
        )
        events = metrics.read_events([folder], BRANCH, "012", None, roles={"sess-b": "builder"})
        runs = {e["role"]: e for e in events if e["kind"] == "subagent"}
        assert set(runs) == {"builder", "Explore"}
        assert runs["builder"]["out"] == 12 and runs["Explore"]["out"] == 6
        assert not [e for e in events if e["kind"] in ("turn", "human", "skill")]
        assert [e.get("role") for e in events if e["kind"] == "edit"] == ["builder"]
        lines = metrics.trailers(_summary(events, way="factory"))
        assert any(line.startswith("Sdlc-Role: builder runs=1") for line in lines)
        assert any(line.startswith("Sdlc-Role: Explore runs=1") for line in lines)


    def chose(t: float, ident: str, answer: str | None, branch: str = BRANCH, error: bool = False):
        """A dialog's result: the answer the person chose, or none (dismissed, timed out empty)."""
        answers = {"Write this?": answer} if answer is not None else {}

### Call 221

Command:
    grep -n "^def _role_events" -A20 tests/test_metrics.py; grep -n "^run_records\|^import\|^from\|run_records = " tests/test_metrics.py | head; grep -n "^RENAMED" -A3 scripts/run_records.py
Exit: 0
Output:
    1838-    back = metrics.parse_trailers("\n".join(metrics.trailers(_summary(events, way="factory"))))
    1839-    return back["roles"][role]
    1840-
    1841-
    1842-ONE_OF_EACH = [
    1843-    user(0, "Build it."),
    1844-    asst(1, "m1", [tool("Edit", "e1", file_path="/x/a.py", new_string="x", old_string="y")]),
    8:from __future__ import annotations
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from datetime import UTC, datetime, timedelta
    16:from pathlib import Path
    18:import pytest
    321:RENAMED = {"verifier": "arbiter", "verify": "arbitrate", "land-verify": "land-arbitrate"}
    322-MOVES_RE = re.compile(r"^MOVES: ?(\d*)\s*$")
    323-# The change's place in a landing train, `TRAIN: <k> of <n>`, on a record of a change a train names.
    324-TRAIN_RE = re.compile(r"^TRAIN: (\d+) of (\d+)\s*$")

### Call 222

Command:
    sed -n 18,60p tests/test_metrics.py | grep -n "run_records\|_load\|sdlc =" 
Exit: 0
Output:
    (Bash completed with no output)

### Call 223

Command:
    grep -n "^metrics\|^sdlc\|^def _load\|spec_from_file\|run_records" tests/test_metrics.py | head
Exit: 0
Stages: 0 0
Output:
    21:_spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
    22:metrics = importlib.util.module_from_spec(_spec)
    1457:    spec = importlib.util.spec_from_file_location("sdlc_superseded", ROOT / "scripts" / "sdlc.py")
    1483:    spec = importlib.util.spec_from_file_location("sdlc_prose", ROOT / "scripts" / "sdlc.py")
    1516:    spec = importlib.util.spec_from_file_location("sdlc_settled", ROOT / "scripts" / "sdlc.py")
    1641:    spec = importlib.util.spec_from_file_location("sdlc_cleared", ROOT / "scripts" / "sdlc.py")
    1676:        spec = importlib.util.spec_from_file_location(name, path)
    1696:    assert sdlc.run_records.reasons(text.splitlines()) == factory.escalation_reasons(folder)
    1704:        assert sdlc.run_records.newest_round(folder) == want, files
    2727:    """518 R5: `run_records.handbacks()` reads the handback rows of `runs/ready-waits.jsonl`,

### Call 224

Command:
    sed -n 2720,2740p tests/test_metrics.py
Exit: 0
Output:
            _t(0), _t(100), {**OLDER, "depends": []}, 120, 60))  # fmt: skip
        assert "wait_slot=2 wait_depends=0 wait_rest=" in line and "wait_handed" not in line, line


    @pytest.mark.portable
    def test_handbacks_read_only_their_rows() -> None:
        """518 R5: `run_records.handbacks()` reads the handback rows of `runs/ready-waits.jsonl`,
        passing over one with no readable `at` or another `mark`, and `ready_waits()` reads the file
        as it would without them."""
        checks = (
            '{"cause": "checks", "since": "2026-12-21T10:00:00Z", "until": "2026-12-21T10:05:00Z"}\n'
        )
        marks = (
            '{"mark": "handback", "at": "2026-12-21T10:06:00Z"}\n'
            '{"mark": "handback", "at": "not a time"}\n'
            '{"mark": "handback"}\n'
            '{"mark": "ready", "at": "2026-12-21T10:07:00Z"}\n'
            '{"at": "2026-12-21T10:08:00Z"}\n'
            "not a row\n"
            '{"mark": "handback", "at": "2026-12-21T11:00:00Z"}\n'

### Call 225

Command:
    sed -n 2740,2750p tests/test_metrics.py; grep -n "def _run_records\|records = \|_records()" tests/test_metrics.py | head -5
Exit: 0
Stages: 0 0
Output:
            '{"mark": "handback", "at": "2026-12-21T11:00:00Z"}\n'
        )
        at = lambda h, m: datetime(2026, 12, 21, h, m, tzinfo=UTC)  # noqa: E731
        assert records.HANDBACK == "handback"
        assert records.handbacks(checks + marks) == [at(10, 6), at(11, 0)]
        assert records.handbacks(checks) == records.handbacks("") == []
        assert (
            records.ready_waits(checks + marks)
            == records.ready_waits(checks)
            == {"checks": [(at(10, 0), at(10, 5))]}
        )
    2771:    records = importlib.util.module_from_spec(spec)
    2813:records = importlib.util.module_from_spec(_records_spec)
    3288:    records = sdlc.run_records

### Call 226

Command:
    cat >> tests/test_metrics.py <<'EOF'


    def test_a_marshal_session_gets_its_own_role_line(tmp_path) -> None:
        """596 R16: a change folder whose `runs/marshal.sessions` names a session, with its
        `costs.jsonl` row, measures that session under a role of its own: an `Sdlc-Role: marshal …`
        line with its runs, time, tokens and model, never folded into the builder's or another's."""
        files = {
            "runs/marshal.sessions": "sess-m\n",
            "runs/builder.sessions": "sess-b\n",
            "runs/costs.jsonl": json.dumps({"session": "sess-m", "role": "marshal",
                                            "model": "claude-opus-4", "purpose": "land"}) + "\n"
            + json.dumps({"session": "sess-b", "role": "builder", "model": "claude-sonnet-4"}) + "\n",
        }  # fmt: skip
        listing = lambda d: "\n".join(p for p in files if p.startswith(d + "/"))  # noqa: E731
        roles = records.session_roles(files.get, listing)
        models = records.session_models(files.get)
        assert roles == {"sess-m": "marshal", "sess-b": "builder"}, roles
        sessions = {
            "sess-m": [user(0, "Rule on the train."), asst(1, "m1", tokens=9), turn(2, 2)],
            "sess-b": [user(10, "Build it."), asst(11, "m2", tokens=4), turn(12, 2)],
        }
        events = _role_events(tmp_path, sessions, roles, models)
        lines = metrics.trailers(_summary(events, way="factory"))
        [line] = [ln for ln in lines if ln.startswith("Sdlc-Role: marshal ")]
        back = metrics.parse_trailers(line)["roles"]["marshal"]
        assert back["runs"] == 1 and back["out"] == 9 and back["model"] == "claude-opus-4", back
        assert back["agent"] > 0, "its time"
        builder = _role_line(events)
        assert builder["out"] == 4 and builder["model"] == "claude-sonnet-4", "never folded in"
    EOF
    uv run --group dev pytest -q tests/test_metrics.py::test_a_marshal_session_gets_its_own_role_line 2>&1 | grep -E "^E   |passed|failed|rror" | cut -c1-250 | head
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 0.33s

### Call 227

Command:
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    s=s.replace('RENAMED = {"verifier": "arbiter",','RENAMED = {"marshal": "builder", "verifier": "arbiter",',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py::test_a_marshal_session_gets_its_own_role_line 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -3
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    s=s.replace('RENAMED = {"marshal": "builder", "verifier": "arbiter",','RENAMED = {"verifier": "arbiter",',1)
    open(p,'w').write(s)
    EOF
    git diff scripts/run_records.py | grep RENAMED; uv run --group dev pytest -q tests/test_metrics.py::test_a_marshal_session_gets_its_own_role_line 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    E       AssertionError: {'sess-m': 'builder', 'sess-b': 'builder'}
    E       assert {'sess-m': 'b...b': 'builder'} == {'sess-m': 'm...b': 'builder'}
    E
    1 passed in 0.05s

### Call 228

Command:
    grep -n "^def land_question\|^def land_short\|_SAID = \|_SAID\b" plugins/factory/scripts/landing.py | head -30
Exit: 0
Stages: 0 0
Output:
    1221:BEHIND_SAID = (
    1227:REUSE_SAID = (
    1326:CLOSE_SAID = "sets what a close runs: "
    1714:            f"{both}: {BEHIND_SAID}")  # fmt: skip
    1776:        add("commands", CLOSE_SAID + "; ".join(f"{k['key']}: {k['base']} → {k['lands']}"
    1779:        add("commands", f"{CLOSE_SAID}{factory.SDLC_CONFIG.as_posix()} doesn't parse at "
    1820:def land_question(
    1843:    (`REUSE_SAID`, 484 R9), a red tip bisected and the change at fault, or one whose landing
    1844:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    1910:        parts.append(f"its far-behind changes {BEHIND_SAID.replace('the base', base, 1)}")
    1923:        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
    1927:        f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
    1955:PATCHED_SAID = (
    1961:PATCHED_KEPT_SAID = (
    1969:def land_short(

### Call 229

Command:
    grep -n "land_question(\|land_short(" tests/*.py | head -12
Exit: 0
Stages: 0 0
Output:
    tests/test_land_pr.py:256:    local = factory.landing.land_question(batch, "main", 4)
    tests/test_land_pr.py:259:    assert factory.landing.land_question(batch, "main", 4, pr=False) == local
    tests/test_land_pr.py:260:    asked = factory.landing.land_question(batch, "main", 4, pr=True)
    tests/test_land_pr.py:272:    opening, eye = factory.landing.land_short(batch, "main", pr=True)
    tests/test_land_pr.py:275:    assert factory.landing.land_short(batch, "main") == factory.landing.land_short(
    tests/test_land.py:1102:    plain = factory.landing.land_question([_entry("001-a")], "main")
    tests/test_land.py:1180:    alone = factory.landing.land_question([_entry("001-a", findings=OPEN_FOUND)], "main")
    tests/test_land.py:1182:    none = factory.landing.land_question([_entry("001-a", findings=[])], "main")
    tests/test_land.py:1183:    assert none == factory.landing.land_question([_entry("001-a")], "main")
    tests/test_land.py:1416:    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    tests/test_land.py:1433:    moving = factory.landing.land_question([_entry("001-a")], "main", 5)
    tests/test_land.py:1437:    full = factory.landing.land_question(

### Call 230

Command:
    sed -n 1405,1470p tests/test_land.py; grep -n "^def _entry" -A12 tests/test_land.py
Exit: 0
Output:
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "
            "(yes / yes, with a change / leave one out / no)"
        )
        only = factory.landing.land_question([_entry("001-a", checks=[check])], "main")
        assert "its acceptance checks run as shown, and again as stacked, committed" in only
        assert "$" not in only and "slow gate" not in only, "185 R10: no build clause unless asked"
    1409:def _entry(name: str, **parts) -> dict:
    1410-    empty = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [], "nits": []}
    1411-    return {"change": name, **empty, **parts}
    1412-
    1413-
    1414-def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    1415-    """103 R3: the script words the question, a clause for each thing some change holds."""
    1416-    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    1417-    assert plain == (
    1418-        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
    1419-        "shown, or the one you give, "
    1420-        "committed, stacked in this order on main, gated once at the tip (a change alone on the "
    1421-        "base reusing its round gate where that passed on the tree that lands, running only "

### Call 231

Command:
    grep -n "PATCHED_SHORT\|land_short" tests/test_land.py | head -10
Exit: 0
Stages: 0 0
Output:
    1924:    short = factory.ask_fields(long, *factory.landing.land_short(batch, "main"))

### Call 232

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    anchor='''def test_the_landing_question_names_only_what_the_batch_holds() -> None:'''
    new='''ONE_ASKED = (
        "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the "
        "one you give, committed, stacked in this order on main, gated once at the tip (a change "
        "alone on the base reusing its round gate where that passed on the tree that lands, running "
        "only what a round check left out; a red tip bisected and the change at fault patched in "
        "place by the builder; a change whose landing review keeps changes patched in place too; up "
        "to 3 patch rounds a change, each gated and, beside its gate, reviewed by what it changes; "
        "the train stopping for you on a fourth round, a loop, or a patch that changes these terms; "
        "a conflict resolved by one landing agent and reviewed again), brought up to date as often "
        "as main moves while landing, up to 3 times (a move that touches only the register rebased "
        "as each change closes, never gated or reviewed again), and closed in order, pushed as "
        "git.push says? (yes / yes, with a change / leave one out / no)"
    )
    ONE_SHORT = (
        "Yes lands 1 change in this order, 001-a: each committed, stacked on main, gated once at the "
        "tip, and closed in order. A red or a kept change is patched in place, up to 3 rounds a "
        "change."
    )


    def test_the_landing_question_names_the_marshal_for_two_or_more() -> None:
        """596 R17: for a batch of two or more, the long form and the short form each say the marshal
        may change the order (dependencies kept), put back a change that can't land on these terms,
        and stop the train for you, gated or not, landed or proposed; a batch of one reads exactly as
        before."""
        landing = factory.landing
        two = [_entry("001-a"), _entry("002-b")]
        said = (
            "a marshal agent able to change this order (each change kept after what it depends on), "
            "put back a change that can't land on these terms, or stop the train for you"
        )
        short = (
            "The marshal may change the order (dependencies kept), put back a change that can't land "
            "on these terms, or stop the train for you."
        )
        for kw in ({}, {"gated": False}, {"pr": True}):
            asked = landing.land_question(two, "main", **kw)
            assert f"), {said}, brought up to date as often as main moves" in asked, (kw, asked)
            opening, _ = landing.land_short(two, "main", **kw)
            assert opening.endswith(f" {short}"), (kw, opening)
        one = [_entry("001-a")]
        assert landing.land_question(one, "main") == ONE_ASKED
        assert landing.land_short(one, "main") == (ONE_SHORT, [])
        assert "marshal" not in landing.land_question(one, "main", gated=False, pr=True)
        assert "marshal" not in landing.land_short(one, "main", gated=False, pr=True)[0]


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: ({}, "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you giv...ted or reviewed again), and closed in order, pushed
    E           assert "), a marshal agent able to change this order (each change kept after what it depends on), put back a change that can't land on these terms, or stop the train for you, brought up to
    1 failed in 1.74s

### Call 233

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    verb = "Propose" if pr else "Land"
        closed = PR_CLOSED.format(base=base) if pr else "closed in order, pushed as git.push says"
        return (
            f"{verb} {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
            f"committed, stacked in this order on {base}, {gate}, "
            f"brought up to date as often as {base} moves while "'''
    new='''    verb = "Propose" if pr else "Land"
        closed = PR_CLOSED.format(base=base) if pr else "closed in order, pushed as git.push says"
        marshal = f"{MARSHAL_SAID}, " if n >= 2 else ""
        return (
            f"{verb} {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
            f"committed, stacked in this order on {base}, {gate}, {marshal}"
            f"brought up to date as often as {base} moves while "'''
    assert old in s
    s=s.replace(old,new)
    old='''PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."
    '''
    new='''PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."


    # What the landing's yes covers of the marshal (596 R17), for a batch of two or more alone: the
    # long form's clause and the short form's line.
    MARSHAL_SAID = (
        "a marshal agent able to change this order (each change kept after what it depends on), put "
        "back a change that can't land on these terms, or stop the train for you"
    )
    MARSHAL_SHORT = (
        "The marshal may change the order (dependencies kept), put back a change that can't land on "
        "these terms, or stop the train for you."
    )
    '''
    assert old in s
    s=s.replace(old,new)
    old='''    opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)
    '''
    new='''    opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)
        if n >= 2:
            opening += " " + MARSHAL_SHORT
    '''
    assert old in s
    s=s.replace(old,new)
    # docstrings
    old='''    pushed, in place of the close and its push (`PR_CLOSED`, 555 R3)."""
        if moves is None:'''
    new='''    pushed, in place of the close and its push (`PR_CLOSED`, 555 R3). A batch of two or more
        says what the marshal may do to it (`MARSHAL_SAID`, 596 R17)."""
        if moves is None:'''
    assert old in s
    s=s.replace(old,new)
    old='''    saying a red or a kept change is patched in place (`PATCHED_SHORT`, 581 R16)."""'''
    new='''    saying a red or a kept change is patched in place (`PATCHED_SHORT`, 581 R16), and, for two
        or more, what the marshal may do (`MARSHAL_SHORT`, 596 R17)."""'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'signals'
    1 failed in 0.24s

### Call 234

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    s=s.replace('''    two = [_entry("001-a"), _entry("002-b")]
        said = (''','''    two = [_entry("001-a", signals=[]), _entry("002-b", signals=[])]
        said = (''')
    s=s.replace('''    one = [_entry("001-a")]
        assert landing.land_question(one, "main") == ONE_ASKED''','''    one = [_entry("001-a", signals=[])]
        assert landing.land_question(one, "main") == ONE_ASKED''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 0.59s

### Call 235

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_land_pr.py tests/test_train.py -k "question or short or shown or asked or preview or land_check" 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
                "base reusing its round gate where that passed on the tree that lands, running only "
                "base reusing its round gate where that passed on the tree that lands, running only "
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
    FAILED tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once
    2 failed, 39 passed in 8.70s

### Call 236

Command:
    grep -n "^def test_the_question_says_the_batch_is_stacked_and_gated_once" -A40 tests/test_train.py | grep -n "changes these terms; a conflict resolved by one landing agent and reviewed again)" 
Exit: 0
Stages: 0 0
Output:
    16:942-        "changes these terms; a conflict resolved by one landing agent and reviewed again), "

### Call 237

Command:
    sed -n 925,965p tests/test_train.py
Exit: 0
Output:
            "says? "
            "(yes / yes, with a change / leave one out / no)"
        )
        assert "its builder" not in plain, "one landing agent, never each change's own builder"
        one = factory.landing.land_question(
            [_entry("001-a", checks=[{"name": "x", "command": "true"}])], "t"
        )
        assert one.startswith(
            "Land 1 change in this order, 001-a, each shipped with its approver's "
            "impact as shown, or the one you give, its acceptance checks run "
            "as shown, and again as stacked, "
            "committed, stacked in this "
            "order on t, gated once at the tip"
        )


    # ---------------------------------------------------------------- driving a train as the skill does


    def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:

### Call 238

Command:
    python3 - <<'EOF'
    for p in ('tests/test_land.py','tests/test_train.py'):
        s=open(p).read()
        old='''        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
            "brought up to date as often as'''
        new='''        "changes these terms; a conflict resolved by one landing agent and reviewed again), "
            "a marshal agent able to change this order (each change kept after what it depends on), "
            "put back a change that can't land on these terms, or stop the train for you, "
            "brought up to date as often as'''
        print(p, s.count(old))
        s=s.replace(old,new)
        open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_land_pr.py tests/test_train.py -k "question or short or shown or asked or preview or land_check" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py 2
    tests/test_train.py 1
    41 passed in 9.35s

### Call 239

Command:
    grep -n 'marshal = f"{MARSHAL_SAID}, " if n >= 2 else ""' plugins/factory/scripts/landing.py
Exit: 0
Output:
    1932:    marshal = f"{MARSHAL_SAID}, " if n >= 2 else ""

### Call 240

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more 2>&1 | grep -E "^E   |passed|failed" | cut -c1-120 | head -2
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: ({}, "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as
    E           assert "), a marshal agent able to change this order (each change kept after what it depends on), put back a

### Call 241

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.10s

### Call 242

Command:
    sed -n 258,305p tests/test_patch_round.py; grep -n "round_remote" plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    1719:def _round_remote(root: Path) -> bool:
    1720:    """Whether the base branch names `round_check` and `round_remote`, so a builder's `check` runs
    1725:        _base_command(root, base, key) is not None for key in ("round_check", "round_remote")
    6090:# "untracked", "seconds", "python", "at"}`, a `round` row, `round_remote`'s (571), with the
    6138:    check` as it is now (its `round_remote`, for a row of scope `round`, 571), with no round gate
    6150:    # 571: a check run off this machine first stands only on the base branch's `round_remote`.
    6151:    key = "round_remote" if row.get("scope") == "round" else "check"
    6180:    `Changed:` digest for a row `round_remote` decided (571), with a `From: check` line in
    7149:    the base branch names one, `[commands] round_remote` (567), as `land_remote` before a landing's
    7207:    """`check`'s first try where the base branch names `round_remote` beside `round_check` (571):
    7221:                        {"scope": "round", "remote": "round_remote"})  # fmt: skip
    7229:        print(f"{folder.name}: [commands] round_remote couldn't run (exit {REMOTE_FALLBACK_EXIT}), "
    7258:    round gate would run `round_check` and the base branch names `round_remote`, that runs first
    7277:    remote = _base_command(root, base, "round_remote") if scope == "round" else None
    7282:        here, local_s, over = remote_pays(rows, "check", "round_remote")
    7284:            said = weighed_text("check", local_s, "round_remote", over, here)
    7379:    "round": ("round_remote", "round_check"),
    7387:# history rows; `check` is `factory.py check`'s own, before it tries `round_remote` (R9).
    7781:    `check`). Where the base branch also names `[commands] round_remote`, the round check run off
    7795:    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an

### Call 243

Command:
    sed -n 7255,7300p plugins/factory/scripts/factory.py; grep -n "def test.*round_remote\|round_remote = " tests/test_factory*.py tests/test_gate*.py 2>/dev/null | head -5
Exit: 0
Stages: 0 0
Output:
                    said += f": [commands] check runs here, under {REMOTE_PAYS} times its overhead"
                print(f"{folder.name}: weighed {said}", file=sys.stderr, flush=True)
            if here:
                remote = None
        if remote is not None:
            decided = _remote_check(root, folder, base, remote, extra, cfg)
            if decided is not None:
                return decided
        taught: dict = {}
        try:
            with machine_pool.machine_slots(
                root,
                machine,
                folder.name,
                "gate",
    tests/test_factory_gate.py:424:    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    tests/test_factory_gate.py:625:                 f"round_remote = {json.dumps(busy)}\n")  # fmt: skip
    tests/test_factory_gate.py:687:                 'round_remote = "echo remote-ran; exit 75"\n')  # fmt: skip
    tests/test_factory_gate.py:693:def test_round_remote_never_runs_outside_a_round_check(tmp_path, capsys, monkeypatch, case):
    tests/test_factory_gate.py:2389:def test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate(

### Call 244

Command:
    sed -n 7372,7395p plugins/factory/scripts/factory.py; grep -n "REMOTE_PAIRS" plugins/factory/scripts/factory.py | head; sed -n 680,720p tests/test_factory_gate.py
Exit: 0
Output:
        if case == "landing":
            (folder / "reviews" / "land-1").mkdir(parents=True)
            code, out = _run(capsys, factory.cmd_gate, root, "008", True)
        else:
            (root / "a-long-enough-name.txt").write_text("x\n", encoding="utf-8")
            monkeypatch.setattr(factory, "CHANGED_MAX", 8)
            _build_report(root, 1)
            code, out = _gate(root, capsys)
        assert code == 0 and out["scope"] == "full", out
        assert not ran.exists()


    # ------------------------------------------------- a landing gate run off this machine (572)


    def _land_remote_config(root: Path, remote: str, check: str = "echo check-ran",
                            extra: str = "", factory_toml: str = "") -> None:  # fmt: skip
        """The base branch's `check` and `land_remote`, in a pool of 6 slots, as `_remote_config`'s."""
        _gate_config(root, check, extra=f"land_remote = {json.dumps(remote)}\n{extra}")
        _on_main(root, f"[machine]\nslots = 6\n{factory_toml}")

### Call 245

Command:
    grep -n "^def _remote_config\|^def _marker" -A12 tests/test_factory_gate.py; sed -n 415,450p tests/test_factory_gate.py
Exit: 0
Output:
        holds = shlex.quote(str(factory._slot_dir(root))) + "/" + factory.run_records.HOLD_GLOB
        return (
            f'for f in {holds}; do cat "$f"; echo; done > {shlex.quote(str(out))}.holds; '
            f'printf %s "$SDLC_CPUS" > {shlex.quote(str(out))}.cpus'
        )


    def _read_holds(out: Path) -> tuple[list[dict], str]:
        text = Path(f"{out}.holds").read_text(encoding="utf-8")
        holds = [json.loads(line) for line in text.splitlines() if line.strip()]
        return holds, Path(f"{out}.cpus").read_text(encoding="utf-8")


    def _marker(path: Path) -> str:
        return f"touch {shlex.quote(str(path))}"


    def test_a_remote_round_gate_holds_one_agent_slot(tmp_path, capsys, monkeypatch) -> None:
        """567 R2: where a round gate would run `round_check` and the base branch names
        `round_remote`, the remote runs first, holding one agent slot (`step: remote-gate`, weight 1)

### Call 246

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    anchor='''def test_a_patch_gate_runs_after_a_green_check(tmp_path, capfd, no_evidence_check) -> None:'''
    new='''def test_a_patch_gate_may_run_round_remote(tmp_path, capsys) -> None:
        """Nit 2026-12-26-33 (596 R23): a patch round's gate on the base branch's `round_check` runs
        its `round_remote` first, as a build round's gate does (571), the remote's answer standing for
        the round check; one on `check`, with no `round_check` to stand in for, never runs it."""
        for extra, scope in (('round_check = "echo round-ran"\\n', "round"), ("", "full")):
            ran = tmp_path / f"remote-ran-{scope}"
            root = _ready(tmp_path / scope, extra=f'{extra}round_remote = "touch {ran.as_posix()}"\\n')
            assert _patch(root, capsys)[0] == 0
            (root / "after.py").write_text("x = 1\\n", encoding="utf-8")
            _report(root, 1, "D1")
            code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
            assert (code, out["verdict"], out["scope"]) == (0, "PASS", scope), out
            assert ran.exists() is (scope == "round"), (scope, out)
            text = factory.patch_path(_folder(root), 1, "gate").read_text(encoding="utf-8")
            assert ("round-ran" in text) is False or scope == "full", "the remote stood for it"


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_patch_gate_may_run_round_remote 2>&1 | grep -E "^E   |passed|failed" | cut -c1-250 | head -6
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 0.62s

### Call 247

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    old='''        text = factory.patch_path(_folder(root), 1, "gate").read_text(encoding="utf-8")
            assert ("round-ran" in text) is False or scope == "full", "the remote stood for it"
    '''
    new='''        if scope == "round":
                text = factory.patch_path(_folder(root), 1, "gate").read_text(encoding="utf-8")
                assert "round-ran" not in text, "the remote's answer stood for the round check"
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 248

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_patch_gate_may_run_round_remote 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: ('round', {'change': '008-reopen-drafts', 'round': None, 'attempt': 1, 'verdict': 'PASS', ...})
    E           assert False is ('round' == 'round'
    E            +  where False = exists()

### Call 249

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_patch_gate_may_run_round_remote 2>&1 | tail -1; grep -n "^def _round_diffs" -A25 plugins/factory/scripts/train.py
Exit: 0
Output:
    485-    the stack's from the first round on, so a change below it or a move of the base isn't carried
    486-    with it (581 R15). All checked to apply three-way on `back` in an index of their own, so a put
    487-    back that can't carry them resets nothing. Or why not, naming the rounds."""
    488-    work = factory.work_rel(tree)
    489-    out: list[tuple[int, Path]] = []
    490-    for k in sorted(set(factory.done_patches(tree, folder)) & set(rounds)):
    491-        done = factory.patch_round.done_record(tree, folder, k)
    492-        if not done or not done["tree"]:
    493-            return [], f"patch round {k}'s done record names no tree to carry its code from"
    494-        diff = factory.landing._git_run(
    495-            tree, ["diff", "--binary", rounds[k]["base"], done["tree"], "--", ".",
    496-                   f":(exclude){work}"], binary=True,
    497-        )  # fmt: skip
    498-        if diff.returncode:
    499-            return [], f"git couldn't read patch round {k}'s diff"
    500-        if diff.stdout.strip():
    501-            path = tmp / f"patch-{k}.diff"
    502-            path.write_bytes(diff.stdout)
    503-            out.append((k, path))
    504-    if not out:

### Call 250

Command:
    grep -n "^#\|resolver" plugins/factory/README.md | head -80
Exit: 0
Stages: 0 0
Output:
    1520:## Configuration: `.sdlc/factory.toml`
    1539:# slots = 10                               # the pool every heavy step takes its weight from:
    1545:# exit = 75                                # the check's exit code meaning busy: unset, nothing
    1559:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    1566:# code = "haiku"
    1570:# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    1571:# sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
    1572:# fable = "high"                           # and fable (any session on Fable)
    1580:# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
    1585:# enabled = true                           # off until set: autopilot refuses to begin
    1590:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    1616:# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    1619:# paths = ["web/", "src/components/"]      # the paths that count as UI
    1620:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    1623:# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    1662:## Autopilot
    1799:### Why these defaults
    1833:## Mechanism
    1974:### What sdlc reads and writes of the factory's
    2040:## License

### Call 251

Command:
    sed -n 196,235p plugins/factory/README.md; sed -n 376,392p plugins/factory/README.md; sed -n 1191,1215p plugins/factory/README.md
Exit: 0
Output:
    | `builder` | writes `plan.md` and the code, test first, in slices; reworks | yes |
    | `reviewer-code` | correctness against the spec, contract, readability, cost | no |
    | `reviewer-security` | trust boundaries, injection, authz, secrets, dependencies | no |
    | `reviewer-test` | every requirement proven by a test that can fail; reads `checks.md`, never runs it | no |
    | `reviewer-behaviour` | runs the spec's end-to-end path on a gated build; reads `checks.md`, never runs it | no |
    | `reviewer-ui` | how the change looks: theme fit, spacing, contrast, overflow at phone width, from screenshots | no |
    | `reviewer-ux` | how it works for a person: the task, empty, loading and error states, labels, reach | no |
    | `reviewer-docs` | whether the docs still tell the truth after the diff, on sonnet; joins on its own when the diff could make a doc false | no |
    | `arbiter` | keeps or drops each requested change, checked against the code | no |
    | `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    | `approver` | READY or ESCALATE, for the person at ship | no |

    Only the builder and the resolver edit, the resolver only the files a conflict names:
    `factory.py resolve --continue` refuses a resolution that changed any other file. The others
    return text, and the skill writes it to the change's folder.

    **What each agent is told** for each step is text in `plugins/factory/prompts/`, one file per task
    (`build.md`, `review.md`, `land-review.md` …) and `common.md` for what several share. Each file's
    `## <part>` sections are the pieces the script picks and joins, one line each, and what varies is a
    placeholder, `${round}`, which the script fills (`$$` is a literal `$`). A wording change is an

### Call 252

Command:
    sed -n 1275,1300p plugins/factory/README.md; grep -n "resolver.sessions\|land-resolution\|ejections.jsonl" plugins/factory/README.md | head; grep -n "train-resolve\|RUN_STEPS\|TRAIN_STEPS\|\`train\.py\`" plugins/factory/README.md | head -20
Exit: 0
Stages: 1 0
Output:
                                    likewise for the behaviour check's and the landing's replies,
                                    each read only while the records ledger vouches for it
      build/round-<N>.files         what each round's build left, hashed by path
      build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
                                    answers wrote; read only while the records ledger vouches for it
      build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
                                    skips a run's first report laid out, written beside it by agent
                                    --task build alone; read at the light depth, only while the
                                    records ledger vouches for it
      build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
                                    (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
      build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
                                    read only while the records ledger vouches for it, as every
                                    landing gate, build and accept record is
      build/gate.md                 the gate run by hand (sdlc.py gate), in a round gate's shape, its
                                    line in the records ledger; read only while it vouches for it
      runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    215:  (`runs/land-resolution`), and its next stack replays it with no resolver when the conflict's
    1402:  runs/ejections.jsonl          each time a landing train put the change back, or its begin left

### Call 253

Command:
    sed -n 1395,1420p plugins/factory/README.md; sed -n 1833,1975p plugins/factory/README.md | grep -n "train\|resolve" | head -30
Exit: 0
Stages: 0 0 0
Output:
                                    eject or stop took off the branch, its words read from
                                    decisions.md, written vouched; the next build offers it as a
                                    patch round's direction, and the landing's unbuilt signal
                                    names it until a done patch round does; read only while the
                                    ledger vouches for it
      build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
                                    <role>: <change>, DIRECTION: R<n>, BASE-TREE: <the tree it
                                    opened on> and UNTRACKED: <path>, a line each
      build/patch-<k>.md            its builder's report, with a BUILT: line for each answer built
                                    and its ## Evidence; build/patch-<k>.evidence.md its record
      build/patch-<k>.gate.md       its gate's attempts, in a build round's shape; .fixes, one line
    11:attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    23:`resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    33:and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    34:`--eject`, `--stop` and `--patch`, the last opening a train's own patch round; `train --run`, the
    36:`land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    107:needn't be. The train (`train`, its state, its tip's gate and its `--run` loop) and `resolve`, the
    108:code that moves a host's branches, live in `scripts/train.py`, loaded and bound the same way and
    113:`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    136:train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop` and `--patch`

### Call 254

Command:
    sed -n 1860,1875p plugins/factory/README.md; sed -n 1936,1945p plugins/factory/README.md; grep -n "the train patches the change at fault in place (below)" plugins/factory/README.md; grep -n "^  runs/resolver\|resolver.sessions\|<role>.sessions" plugins/factory/README.md
Exit: 0
Output:
    loop that takes each step, under the run lock, and `--cancel`), each change's landing (`land`,
    `land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    `patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
    `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
    needn't be. The train (`train`, its state, its tip's gate and its `--run` loop) and `resolve`, the
    code that moves a host's branches, live in `scripts/train.py`, loaded and bound the same way and
    listed in this repo's `[review] sensitive` too; it commits nothing, leaving every commit to
    `landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in
    `scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
    `factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    `run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    211:  tip is bisected by prefix, and the train patches the change at fault in place (below); in

### Call 255

Command:
    sed -n 1855,1860p plugins/factory/README.md; grep -n "sessions " plugins/factory/README.md | head; grep -n "runs/land-train.md\|runs/land-resolution " plugins/factory/README.md | head -3
Exit: 0
Stages: 0 0
Output:
    `resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to land and their order (`ready`); each change at `stage:
    1264:agent's session and under autopilot) records it, and only that run's new builder sessions start on
    1376:  runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
    1382:                                by factory.py fable alone, vouched; its new builder sessions run
    1472:  runs/spec-questions.md        its questions; runs/spec-writer.sessions and runs/costs.jsonl,
    1527:mode = "auto"                              # the permission mode agent sessions run in, read from
    479:  says `train: gate reused from round-<N> on <change>`, and the change's `runs/land-train.md` a
    1321:  runs/land-train.md            a train change's record of its train: GATE: <prefix> <verdict>

### Call 256

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''  reason and the gate file in its commit, while the rest land; nothing of it reaches the base
      branch. A change the gate ejected''','''  reason and the gate file in its commit, while the rest land; nothing of it reaches the base
      branch. With two or more changes live, the `marshal`, a read-only agent, rules where a fixed
      rule can't see across changes: it plans the order before anything stacks, and is asked again
      before a change's second patch round, on a failure whose pair (the change patched last, the
      change it hit) the train met before, before a change's conflict is resolved a second time, and
      before a red tip is bisected. It answers `CONTINUE` (the rule's own step), `ORDER <change>, …`
      (each change kept after what it `depends_on:`), `PUT BACK <change>` (ejected, `cause`
      `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with lines
      quoted from the red output as `EVIDENCE:`, which skips the bisect. The script checks each ruling
      before it acts on it, records it beside the reply, and takes the rule's own step on one it
      refuses or on no reply. A change the gate ejected''')
    rep('''like the builder and the approver (*Why these defaults*, below, says why); the resolver runs on
    sonnet, its runs recorded under its own role, apart from the builder's.''','''like the builder and the approver (*Why these defaults*, below, says why); the resolver runs on
    sonnet, its runs recorded under its own role, apart from the builder's; the marshal runs on opus,
    since a train acts on its rulings with no question, and it is called rarely.''')
    rep('''| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    ''','''| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    | `marshal` | rules on a landing train's order, its repeated failures and a red tip's fault, for the script to check and act on | no |
    ''')
    rep('''                                landing round (land), why (cause: gate, review, refusal,
                                    stop or patch) and which train''','''                                landing round (land), why (cause: gate, review, refusal,
                                    stop, patch or marshal) and which train''')
    rep('''  runs/land-fix-carried         R<n>: a fix''','''  runs/marshal-<k>.md           the marshal's reply to a train's call k, filed vouched by agent
                                    --task marshal: its RULING:, WHY: and EVIDENCE: lines
      runs/marshal-<k>.checked.md   the script's reading of that reply, vouched: CALL:, FAILURE:,
                                    RULING:, WHY:, EVIDENCE: and OUTCOME: acted, or fell back: <why>
      runs/land-fix-carried         R<n>: a fix''')
    rep('''loop that takes each step, under the run lock, and `--cancel`), each change's landing''','''loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
    `agent --task marshal`, the loop's step `marshal`), each change's landing''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 3 tests/test_factory_docs.py tests/test_skills.py 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    704 passed in 13.10s

### Call 257

Command:
    grep -rln "def test_the_readme_names_every_run_record" tests/; wc -c plugins/factory/skills/land/SKILL.md; grep -n "^## \|^### " plugins/factory/skills/land/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_docs.py
       32999 plugins/factory/skills/land/SKILL.md
    50:## Step 0 — The batch (mechanical, no confirmation needed)
    117:## Step 1 — Show it
    172:## Step 2 — WAIT for explicit approval
    218:## Step 3 — The train, unattended
    359:## Step 4 — Report and stop
    383:## Out of scope

### Call 258

Command:
    sed -n 218,383p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    (why, in the script's words; whether the loop made it on a gate fault, its `cause` `gate`, with
    its undo, or the person resumed past it; and what the person does next: for a `patch` stop or
    changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
    then `/sdlc-factory:land <NNN>`; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    from its worktree only where the reason says `ship it by hand`), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    Then each hold the landing released, from the loop's `released`, naming the change: each open
    change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start. A `released_problem` is said
    as it is worded.

    ## Out of scope

### Call 259

Command:
    grep -rn "skills/land/SKILL.md\|\"land\" / \"SKILL.md\"\|land_skill\|LAND_SKILL" tests/*.py | head -20; grep -n "FACTORY_BUDGETS" -A8 tests/test_skills.py | head -14
Exit: 0
Stages: 0 0
Output:
    tests/test_skills.py:1251:        (ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md").read_text().split()
    tests/test_skills.py:1263:    path = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"
    tests/test_skills.py:1809:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    tests/test_skills.py:2608:def test_the_land_skill_names_the_probe_clause() -> None:
    tests/test_skills.py:2629:def test_the_land_skill_asks_for_no_code() -> None:
    tests/test_skills.py:3239:        FACTORY / "skills" / "land" / "SKILL.md",
    1806:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1807-
    1808-
    1809-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1810-    """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
    1811-    supervisor runs them many times a session, so what only some runs need goes in a side file
    1812-    and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
    1813-    38,696; the split left 50,565 and 32,892."""
    1814:    for name, ceiling in FACTORY_BUDGETS.items():
    1815-        size = BY_ID[name].stat().st_size
    1816-        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    1817-
    1818-
    1819-# 552 R1, R2: the most bytes `orienting.md`, and the build skill's eight files together, may take.

### Call 260

Command:
    sed -n 2070,2095p tests/test_factory_loop.py; sed -n 1245,1275p tests/test_skills.py; sed -n 3230,3250p tests/test_skills.py; grep -n "^## \|marshal\|eject" plugins/factory/skills/land/resume.md | head -40; wc -c plugins/factory/skills/land/resume.md
Exit: 0
Output:
            if "Nits taken in:" not in p.read_text(encoding="utf-8")
        ]
        assert not missing, missing

    6:## Where the loop stops
    8:**The loop stops at the first of these**, exits, and changes nothing more: an ejection with any other
    42:## Resuming
    48:- `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:
    51:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
    55:  ejection, carrying the code of each patch round the train ran on it; where that code won't
    56:  apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
    59:  train never opens another round on it. A `cause` `refusal` reads `eject` only while nothing
    61:  the cause there, the rerun's reading goes on at the step that refused, with no ejection and no
    62:  new question, and the loop takes it. A change ejected for
    69:  for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
    71:  loop goes on with the change and lands it with no ejection. Timed out again, say so, and that the
    89:  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
    99:  (its `left_proposed`), and `train --eject` refuses one.
    104:## After a context summary
        7965 plugins/factory/skills/land/resume.md

### Call 261

Command:
    sed -n 1,60p plugins/factory/skills/land/resume.md
Exit: 0
Output:
    ## Resuming

    A rerun of this skill finds the train under way (Step 0). With `running: true`, a loop is still
    landing it: say so and stop. Otherwise its reading's `next` says what the person's rerun asked
    for, and this skill runs that one command, then the loop again in the background:

    - `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
      ```

      Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
      ejection, carrying the code of each patch round the train ran on it; where that code won't
      apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
      it was. A `cause` `patch` has these two ways on and no other: leave it out and go on, then
      `/sdlc-factory:build <NNN>` opens the person's own patch round on it; or `train --stop`. The
      train never opens another round on it. A `cause` `refusal` reads `eject` only while nothing
      in the change's worktree changed since it refused, its reason saying so: once the person fixed

### Call 262

Command:
    grep -rn "patch round built since the change's own commit\|amended into it at its next" tests/ | head -3; python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''  Up to 3 rounds a change; a fourth, a loop or changed terms stop the train.
    ''','''  Up to 3 rounds a change; a fourth, a loop or changed terms stop the train.
    - **`marshal`**: with two or more changes live, the marshal's ruling (`agent <NNN> --task
      marshal`), checked and acted on at the next reading: it may reorder, put back (an `eject`,
      `cause` `marshal`, which the loop makes itself) or stop (`resume.md`).
    ''')
    rep('''  commit; the rest re-stack and the new tip is gated again. A put-back keeps the landing's
      records and the train's patch rounds, and a patch round built since the change's own commit is
      amended into it at its next `commit`. When the first change is at fault''','''  commit; the rest re-stack and the new tip is gated again (`resume.md`: what a put-back keeps).
      When the first change is at fault''')
    rep('''(why, in the script's words; whether the loop made it on a gate fault, its `cause` `gate`, with
    its undo, or the person resumed past it; and what the person does next: for a `patch` stop or
    changes its landing review kept,''','''(why, in the script's words; whether the loop made it, its `cause` `gate` or `marshal`, with
    its undo, or the person resumed past it; and what the person does next: for a `patch` or
    `marshal` cause or changes its landing review kept,''')
    open(p,'w').write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33137 plugins/factory/skills/land/SKILL.md

### Call 263

Command:
    grep -rn "hard stop\|train --cancel\|kills the task" tests/*.py | grep -iv "def test\|factory.train\|\"train\", \"--cancel\"" | head -5; grep -rn "still under way\|in the background\` and end" tests/test_skills.py tests/test_land.py | head
Exit: 0
Stages: 1 0
Output:
    tests/test_autopilot.py:3884:    """248 R5: the code changes while a train runs: the loop runs `train --cancel` exactly once,
    tests/test_skills.py:2664:    for word in ("train --cancel", "way_on", "`cause`", "train --eject <NNN>", "train --stop"):
    tests/test_train_lifecycle.py:172:        ("running", "train --cancel"): ("held", "its loop"),
    tests/test_train.py:8324:    """596 R18: a `train --cancel` asked while the marshal's step runs lets it finish and file its

### Call 264

Command:
    sed -n 2650,2672p tests/test_skills.py
Exit: 0
Output:
            f"{prefix}{cmd} *)"
            for cmd in ("config", "sdlc-path", "land-check", "train", "instruct", "sweep")
        )
        step3 = _land_as_run().split("## Step 3")[1].split("## Step 4")[0]
        flat = " ".join(step3.split())
        blocks = [b.split("```")[0] for b in step3.split("```bash")[1:]]
        assert any("factory.py train --run" in b for b in blocks), blocks
        assert "run_in_background" in flat
        assert flat.index("factory.py accept <NNN>") < flat.index("train --begin")
        assert flat.index("factory.py cases <NNN>") < flat.index("train --begin")
        assert flat.index("train --begin") < flat.index("train --run")
        for word in ("train --cancel", "way_on", "`cause`", "train --eject <NNN>", "train --stop"):
            assert word in flat, word
        assert "session of its own" not in land["description"]
        assert "session of its own" not in land.content
        for doc in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
                    ROOT / "AGENTS.md"):  # fmt: skip
            text = " ".join(doc.read_text(encoding="utf-8").split())
            for word in ("train --run", "--cancel", "run lock"):
                assert word in text, (doc.name, word)

### Call 265

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    old='''Say `landing <NNN-slug, …> in the background` and end the turn. To cancel it, the person runs
    `train --cancel` (it exits after the step in flight, the train still under way), or kills the
    task, the hard stop, which a rerun resumes from too.'''
    new='''Say `landing <NNN-slug, …> in the background` and end the turn. The person cancels it with
    `train --cancel` (after the step in flight) or by killing the task; a rerun resumes either.'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33079 plugins/factory/skills/land/SKILL.md

### Call 266

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''- **`marshal`**: with two or more changes live, the marshal's ruling (`agent <NNN> --task
      marshal`), checked and acted on at the next reading: it may reorder, put back (an `eject`,
      `cause` `marshal`, which the loop makes itself) or stop (`resume.md`).
    ''','''- **`marshal`**: the marshal's ruling, two or more changes live (`agent <NNN> --task marshal`),
      acted on once checked: reorder, put back (`eject`, `cause` `marshal`, the loop's own) or stop.
    ''')
    rep('''  commit; the rest re-stack and the new tip is gated again (`resume.md`: what a put-back keeps).
      When the first change is at fault''','''  commit; the rest re-stack and the new tip is gated again. When the first change is at fault''')
    open(p,'w').write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       32977 plugins/factory/skills/land/SKILL.md

### Call 267

Command:
    sed -n 60,110p plugins/factory/skills/land/resume.md
Exit: 0
Output:
      round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
    - `accept` (checks not cleared: show the person the stop's reason, which names each command), or
      a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
      <NNN>`) as `SKILL.md`'s Step 3 and `cases.md` say, behind the harness's prompt; the cases never run again once run, since each
      run is paid.
    - `wait`: the loop reads the pull request again, once, and finishes the change when GitHub has
      merged it, then goes on to the next. A rerun with nothing merged reads it once and waits again.
      `train --stop` leaves a proposed change as it is, out of the train, naming `/sdlc:close <NNN>`
      (its `left_proposed`), and `train --eject` refuses one.
    - anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as `SKILL.md`'s Step 3 says.

    ## After a context summary

    **After a context summary, and before answering "what's next",** read the train again (Step 0's
    `train`) and the sweep: the loop's exit may have been summarised away. A train under way whose
    loop isn't running (`running` false) is resumed as above.

    ```bash

### Call 268

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/resume.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''**The loop stops at the first of these**, exits, and changes nothing more: an ejection with any other
    `cause` (`review`:''','''**The loop stops at the first of these**, exits, and changes nothing more: an ejection with a
    `cause` it doesn't make itself (it makes `gate`'s in autopilot's train, and `marshal`'s) (`review`:''')
    rep('''unmerged is a stop like any other, with close's two ways on, and nothing is put back.
    ''','''unmerged is a stop like any other, with close's two ways on, and nothing is put back.

    **The marshal.** With two or more changes live, the train calls the marshal (step `marshal`,
    `agent <NNN> --task marshal`, a fresh session on opus) to plan the order before anything stacks,
    and again before a change's second patch round, on a failure two changes keep trading, before a
    second resolution of a change's conflict, and before a red tip is bisected. The next reading
    checks its ruling, records it in `runs/marshal-<k>.checked.md` beside the reply, and acts on it:
    a new order re-stacks the live changes and gates them again; a put-back is an `eject` with
    `cause` `marshal`, which the loop makes itself, the change's reason naming `/sdlc-factory:build
    <NNN>`, then `/sdlc-factory:land <NNN>`; a `STOP` is a train `stop`, its reason the marshal's
    `WHY`. A ruling the script refuses, or no reply (a session that failed never stops the loop),
    takes the rule's own step. A reply the records ledger doesn't vouch for stops the train, naming
    the file, as a forged gate record does. Report each call from the exit JSON's `marshal`: its why,
    change, ruling and outcome.
    ''')
    rep('''- `eject`, any `cause` but `gate`: the person chose''','''- `eject`, any `cause` but `gate` or `marshal`: the person chose''')
    rep('''  ejection, carrying the code of each patch round the train ran on it; where that code won't
      apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
      it was.''','''  ejection, carrying the code of each patch round the train ran on it; where that code won't
      apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
      it was. Every put-back keeps the landing's records and the train's patch rounds, and a patch
      round built since the change's own commit is amended into it at its next `commit`.''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_factory_docs.py tests/test_land.py -k "skill or land_skill or budget or readme or doc or resume" 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    708 passed in 13.01s

### Call 269

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/resume.md'
    s=open(p).read()
    old='''an ejection with a
    `cause` it doesn't make itself (it makes `gate`'s in autopilot's train, and `marshal`'s) (`review`:'''
    new='''an ejection whose
    `cause` the loop doesn't take itself, as it takes `gate` in autopilot's train and `marshal` (`review`:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "train.py\b\|^\"\"\"" plugins/factory/scripts/train.py | head -5; sed -n 1,60p plugins/factory/scripts/train.py
Exit: 0
Output:
    life, tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault (`RUN_EJECTS`) and stops at
    every step that is the person's (`RUN_STOPS`), and `--cancel` stops it between steps.

    The line between here, `landing.py` and `factory.py` is a rule `tests/test_modules.py` holds: a
    function lives here when it is the train's named entry or only code here calls it; one both halves
    call stays in `landing.py` and is reached through the binding. `factory.py` loads this file by path
    and binds `factory` here to a live view of its own names right after, so a test's stand-in on
    `factory.train.<name>` reaches every caller; `factory` is unbound while this file loads, so
    nothing evaluated at load may read it.
    """

    from __future__ import annotations

    import hashlib
    import json
    import os
    import re
    import shlex
    import subprocess
    import sys

### Call 270

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''pass never covers a change (`covers()`), so the tip, and whatever lands, is gated by `check`.
    '''
    new='''pass never covers a change (`covers()`), so the tip, and whatever lands, is gated by `check`.

    The marshal (596): with two or more changes live, the reading names the step `marshal` where a
    fixed rule can't see across changes (the order before anything stacks, a second patch round, a
    failure pair seen before, a second resolution, a red tip before its bisect); the reply is read,
    checked (`marshal_check()`) and acted on or fallen back from at the next reading
    (`_settle_call()`), never by the agent, which only rules.
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault (`RUN_EJECTS`) and stops at'''
    new='''tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault and the marshal's put-back
    (`RUN_EJECTS`) and stops at'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 271

Command:
    cat plugins/factory/agents/marshal.md
Exit: 0
Output:
    ```
    RULING: PUT BACK 102-b
    WHY: 102's patch broke 101's test twice, and 101's patch broke 102 in between
    ```

    - `RULING: CONTINUE`: the train takes the step its rule names.
    - `RULING: ORDER <change>, <change>, …`: the live changes in a new order, each once, each after
      the live changes it depends on, no more than the batch limit. They re-stack and are gated again
      before any close.
    - `RULING: PUT BACK <change>`, with `WHY:`: that live change leaves the train, back to its
      pre-train commit, for its builder and a later landing; the rest re-stack and are gated again.
    - `RULING: STOP`, with `WHY:`: the train stops for the person, whose call it is.
    - `RULING: FAULT <change>`, with `WHY:` and one or more `EVIDENCE:` lines, only when asked who a
      red tip is at fault for: each `EVIDENCE:` line quoted word for word from the red output, and
      each either seen in a red gate of that change's own folder, or naming a path that change edits
      and no other live change does. An accepted fault takes the step a bisect would have found,
      without the bisect; anything else bisects.

    At the plan, only `ORDER` and `CONTINUE` are taken; on a red tip, only `FAULT` and `CONTINUE`.

### Call 272

Command:
    uv run --quiet --script scripts/sdlc.py accept 596 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
        },
        {
          "name": "round-diffs-cite-d1",
          "command": "f=plugins/factory/scripts/train.py && d=$(awk '/^def _round_diffs\\(/{on=1} on{print} on&&/\"\"\"$/&&++n==2{exit}' \"$f\" | tr -s '[:space:]' ' ') && printf '%s' \"$d\" | grep -qF \"by 581's D1, in place of R15's diff from
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "7cb077bde81a917e88294ce8f469cfd1e0906a2a",
      "problems": [],
      "warnings": []
    }

### Call 273

Command:
    mkdir -p /tmp/596-old/plugins/factory/scripts /tmp/596-old/plugins/factory/skills/land /tmp/596-old/plugins/factory/agents && git show HEAD:plugins/factory/scripts/train.py > /tmp/596-old/plugins/factory/scripts/train.py && git show HEAD:plugins/factory/README.md > /tmp/596-old/plugins/factory/README.md && git show HEAD:plugins/factory/skills/land/SKILL.md > /tmp/596-old/plugins/factory/skills/land/SKILL.md && git show HEAD:plugins/factory/skills/land/resume.md > /tmp/596-old/plugins/factory/skills/land/resume.md && printf '# Marshal\n' > /tmp/596-old/plugins/factory/agents/marshal.md && python3 - <<'EOF'
    import re,subprocess
    text=open('.sdlc/work/596-marshal-plans-the-train/checks.md').read()
    for name,block in re.findall(r'(?ms)^## (\S+)\n.*?```sh\n(.*?)\n```',text):
        new=subprocess.run(['sh','-c',block],capture_output=True,text=True).returncode
        old=subprocess.run(['sh','-c',block],cwd='/tmp/596-old',capture_output=True,text=True)
        print(name,'now',new,'as it was',old.returncode,old.stdout.strip()[:80])
    EOF
    rm -rf /tmp/596-old
Exit: 0
Output:
    marshal-goal now 0 as it was 1 missing: Land every change the person's yes covers that can land on its terms.
    marshal-docs now 0 as it was 1 README: | `marshal` |
    round-diffs-cite-d1 now 0 as it was 1

### Call 274

Command:
    git grep -n "approver, resolver\|\"resolver\")\|arbiter, approver\|resolver\b.*approver\b" -- README.md docs/ plugins/factory/README.md plugins/factory/skills AGENTS.md | head -20; echo ---; git grep -n "refusal, stop\|refusal\`, \`stop\`\|stop or patch\|\`stop\` or \`patch\`" -- README.md docs/ plugins/ scripts/ AGENTS.md | head; echo ---; git grep -n "ejects only a gate\|RUN_EJECTS" -- README.md docs/ plugins/factory/README.md plugins/factory/skills AGENTS.md | head
Exit: 0
Stages: 1 0
Output:
    ---
    docs/REFERENCE.md:2916:cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;
    plugins/factory/scripts/train.py:594:        if eject or stop or patch:
    plugins/factory/scripts/train.py:1964:    puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop`, `patch` or
    ---

### Call 275

Command:
    sed -n 2912,2920p docs/REFERENCE.md; git grep -n "Sdlc-Role" -- docs/REFERENCE.md | head -5; git grep -n "resolver" -- docs/ README.md AGENTS.md plugins/factory/README.md | grep -iv "^plugins/factory/README.md:2[01][0-9]:" | head -20
Exit: 0
Stages: 0 0 0
Output:
    `red_gate`: the round gate files (`builds`), those with any
    failed attempt (`red`), and `rate`. `landing` is over the factory changes a factory landing made
    (with a `runs/land-step.md`), its `coverage` and `missing_because` under `built by hand` or `no
    landing record`: the landing gates' attempts (`gates`, `total` and `per_change`); `ejections` by
    cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;
    `bisections`,
    the distinct red gates over a prefix of more than one change, which a train must bisect, counted
    once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
    `MOVES:` (a train change's is its train's: the moves seen while landing, not a train total), with
    docs/REFERENCE.md:2632:change closed before the line gives its models from its `Sdlc-Role` `model=`, and counts as
    docs/REFERENCE.md:3374:Each agent role's `Sdlc-Role` line also says how that role worked, counted in the same pass over its
    AGENTS.md:325:Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs
    plugins/factory/README.md:224:  (`runs/land-resolution`), and its next stack replays it with no resolver when the conflict's
    plugins/factory/README.md:391:like the builder and the approver (*Why these defaults*, below, says why); the resolver runs on
    plugins/factory/README.md:871:- **Shown, not said.** Every builder report and resolver report ends with `## Evidence`: each
    plugins/factory/README.md:1215:| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    plugins/factory/README.md:1219:Only the builder and the resolver edit, the resolver only the files a conflict names:
    plugins/factory/README.md:1256:**Effort by rule.** Every session the factory starts (each `agent` task, the train's resolver,
    plugins/factory/README.md:1365:                                WAS: a builder or resolver session changed a file that is yours

### Call 276

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;'''
    new='''cause (`gate`, `review`, `refusal`, `stop`, `patch`, `marshal`), with a `total` and the changes
    with any;'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 1254,1262p plugins/factory/README.md; sed -n 1574,1584p plugins/factory/README.md; git grep -n "Sdlc-Role: \(builder\|resolver\)\|role is one of\|every role" -- docs/REFERENCE.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    **Effort by rule.** Every session the factory starts (each `agent` task, the train's resolver,
    a seed's spec-writer, autopilot's planner and intent-writer) gets `claude --effort <level>` from
    the base branch's `[effort]` (below), fixed when the session starts: a resumed session keeps the
    model and effort it started with, whatever `[models]` or `[effort]` say later, since changing
    either clears its cache. The defaults put depth where a miss costs most: `high` for the
    spec-writer, the security reviewer, the builder of a Tier 2 change touching `[review] sensitive`
    (its diff, or a path its intent or spec names: the `sensitive-builder` key) and any session on
    # redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
                                               # commands, output and whys, and in the filed
                                               # reply: text your own check
                                               # refuses in any committed file

    [models]                                   # override a role's model (else the rule above),
                                               # read from the base branch
    # code = "haiku"

    [effort]                                   # each session's --effort: low, medium, high, xhigh,
                                               # max or default (no flag), read from the base branch
    plugins/factory/README.md:79:gate, each depth's reviewers and rounds, every role's model, `max_runs`, the mode), to start once
    plugins/factory/README.md:1585:# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,

### Call 277

Command:
    sed -n '/^### Why these defaults/,/^## Mechanism/p' plugins/factory/README.md | grep -n "resolver\|opus\|approver" | head; git grep -n "TRAIN_STEPS\|\`marshal\`\|land-arbitrate\`, \`land-checks\`" -- docs/ README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:2916:cause (`gate`, `review`, `refusal`, `stop`, `patch`, `marshal`), with a `total` and the changes

### Call 278

Command:
    uv run --group dev ruff check . 2>&1 | tail -20; uv run --group dev ruff format --check . 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (102 > 100)
        --> tests/test_train.py:8378:101
         |
    8376 |                            marshal=marshal)  # fmt: skip
    8377 |     assert [r["why"] for r in marshal.seen] == ["plan"], "no call on a kept line"
    8378 |     assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [(trees[1].name, "review")]
         |                                                                                                     ^^
    8379 |     assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]
         |

    Found 14 errors.
         -     assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [(trees[1].name, "review")]
    8402 +     assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [
    8403 +         (trees[1].name, "review")
    8404 +     ]
    8405 |     assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]
         |

    4 files would be reformatted, 496 files already formatted

### Call 279

Command:
    uv run --group dev ruff format . 2>&1 | tail -2; uv run --group dev ruff check . 2>&1 | grep -E "^\s+-->|^[A-Z][0-9]+" | paste - - | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    4 files reformatted, 496 files left unchanged
    E501 Line too long (106 > 100)	    --> plugins/factory/scripts/train.py:2460:101
    B034 `re.sub` should pass `count` and `flags` as keyword arguments to avoid confusion due to unintuitive argument positions	    --> tests/test_train.py:7600:12
    [This command modified 4 files you've previously read: plugins/factory/scripts/factory.py, tests/test_retro.py, plugins/factory/scripts/train.py, tests/test_train.py. Call Read before editing.]

### Call 280

Command:
    sed -n 2456,2462p plugins/factory/scripts/train.py; sed -n 7598,7602p tests/test_train.py
Exit: 0
Output:
        beside them when a binary file is among them, or `unknown` when git can't say."""
        tree, fork = trees[name], _own_from(state, trees, name)
        work = factory.work_rel(tree)
        out = factory._git(tree, "diff", "--numstat", "--no-renames", fork, "--", ".",
                           f":(exclude){work}", f":(exclude){factory.COUNTER}") if fork else None  # fmt: skip
        if out is None:
            return "unknown"
        """Change `tree`'s intent says it depends on change `on`."""
        intent = _folder(tree) / "intent.md"
        text = re.sub(r"(?m)^depends_on:.*$", f"depends_on: [{on}]", intent.read_text("utf-8"), 1)
        intent.write_text(text, encoding="utf-8", newline="\n")

### Call 281

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    out = factory._git(tree, "diff", "--numstat", "--no-renames", fork, "--", ".",
                           f":(exclude){work}", f":(exclude){factory.COUNTER}") if fork else None  # fmt: skip'''
    new='''    excluded = (f":(exclude){work}", f":(exclude){factory.COUNTER}")
        out = factory._git(tree, "diff", "--numstat", "--no-renames", fork, "--", ".",
                           *excluded) if fork else None  # fmt: skip'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    old='''    text = re.sub(r"(?m)^depends_on:.*$", f"depends_on: [{on}]", intent.read_text("utf-8"), 1)'''
    new='''    text = re.sub(r"(?m)^depends_on:.*$", f"depends_on: [{on}]", intent.read_text("utf-8"), count=1)'''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format . 2>&1 | tail -1; uv run --group dev ruff check . 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    500 files left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: plugins/factory/scripts/train.py, tests/test_train.py. Call Read before editing.]

### Call 282

Command:
    python3 - <<'EOF'
    p='.sdlc/work/596-marshal-plans-the-train/plan.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''  reading a red from the change whose folder holds it; R22's docstring.''','''  reading a red from the change whose folder holds it; R22's docstring. Each live change's own
      paths and size (`_own_from()`, `_own_paths()`) are read from the commit it stacked on once
      stacked, and from its merge base before, leaving out the counter (`.sdlc/last-id`): from the
      merge base alone, a stacked change would count every change below it as its own, and R24's
      "a path that change edits and no other live change edits" would never hold above the first.''')
    rep('''- `plugins/factory/scripts/patch_round.py`: a train round's `gate` prompt part names a red record
      held in another change's checkout (an accepted `FAULT` below the tip) by that checkout's path.''','''- `plugins/factory/scripts/patch_round.py`: a train round's `gate` prompt part names a red record
      held in another change's checkout (an accepted `FAULT` below the tip) by that checkout's path,
      found through the train's state.''')
    rep('''- `scripts/retro.py`: `EJECT_CAUSES` gains `marshal`.''','''- `scripts/retro.py`: `EJECT_CAUSES` gains `marshal`; `docs/REFERENCE.md`'s list of the causes
      too.''')
    rep('''  `plugins/factory/skills/land/resume.md`.''','''  `plugins/factory/skills/land/resume.md` (which also takes the put-back's sentence on patch
      rounds from Step 3, to keep `SKILL.md` within its budget).''')
    rep('''- Tests: `tests/train_driver.py` (a `marshal` step and callback),''','''- Tests: `tests/train_driver.py` (a `marshal` step and callback, `file_ruling()`, and the fake
      `claude`'s `exit`),''')
    rep('''## Rollback''','''## Built as planned, but

    - A settled `ORDER` at a `round` call drops that round for good: the change re-stacks in the new
      order and its next landing round reviews it again, rather than reopening the round once it sits
      in its new place.
    - An accepted `FAULT`'s checked record says `OUTCOME: acted, bisect skipped`.
    - R8 (a)'s test is in `tests/test_patch_round.py` as the spec names it, driving the train through
      `tests/test_train.py`'s helpers (imported as a module).

    ## Rollback''')
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 283

Command:
    grep -n 'state\["marshal"\]\["plan"\] = "due" if len(train_live(state)) >= 2 else None\|    slots = iter(names)\|            if later := next\|    if left := \[n for n in live if n not in names\]:\|    if len(names) > limit:\|    if marshal_on(state):$' plugins/factory/scripts/train.py
Exit: 0
Output:
    699:    state["marshal"]["plan"] = "due" if len(train_live(state)) >= 2 else None
    927:    if marshal_on(state):
    2225:    if left := [n for n in live if n not in names]:
    2229:            if later := next((n for n in names[i + 1 :] if factory.names_change(n, dep)), None):
    2232:    if len(names) > limit:
    2343:    slots = iter(names)

### Call 284

Command:
    sed -n 2340,2346p plugins/factory/scripts/train.py; sed -n 924,928p plugins/factory/scripts/train.py
Exit: 0
Output:
    def _order_live(state: dict, names: list[str]) -> None:
        """The live part of the train's order replaced by `names`, every other change where it was."""
        slots = iter(names)
        live = set(train_live(state))
        state["order"] = [next(slots) if n in live else n for n in state["order"]]

        # 0a. The marshal (596): a reply to the call the last reading named is read, checked and
        # acted on or fallen back from (R10–R14); a halt it left stops the train, a change it put back
        # is ejected by the loop (R15); and its plan is asked first, before anything stacks (R6).
        if marshal_on(state):
            for call in [c for c in _marshal_calls(state) if c["outcome"] is None]:

### Call 285

Command:
    cp plugins/factory/scripts/train.py /tmp/596-train-before-breaks.py && python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    breaks=[
    ('''    state["marshal"]["plan"] = "due" if len(train_live(state)) >= 2 else None''','''    state["marshal"]["plan"] = "due" if len(train_live(state)) >= 1 else None'''),
    ('''    state["order"] = [next(slots) if n in live else n for n in state["order"]]''','''    state["order"] = list(state["order"])'''),
    ('''    if left := [n for n in live if n not in names]:''','''    if left := [n for n in live if n not in names] and False:'''),
    ('''            if later := next((n for n in names[i + 1 :] if factory.names_change(n, dep)), None):''','''            if later := None:'''),
    ('''    if len(names) > limit:''','''    if len(names) > limit + 99:'''),
    ('''    if marshal_on(state):
            for call in''','''    state.setdefault("marshal", {"plan": "due", "calls": []}); state.setdefault("failures", [])
        if marshal_on(state):
            for call in'''),
    ]
    for old,new in breaks:
        assert s.count(old)==1, old
        s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "train_of_one_never or marshals_plan_sets or breaks_a_dependency or adds_or_drops or past_the_batch_limit or from_before_the_marshal" 2>&1 | grep -E "^E   |^FAILED|passed|failed" | cut -c1-170 | head -30
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'call': 1, 'why': 'plan', 'change': '001-aa', 'failure': None, ...}
    E       assert ('plan', 'acted') == ('plan', 'fel...t depends on')
    E
    E         At index 1 diff: 'acted' != 'fell back: ORDER puts 002-bb before 001-aa, which it depends on'
    E         Use -v to get more diff
            assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-jafaeldo
    E       assert ['001-aa', '002-bb', '003-cc'] == ['003-cc', '001-aa', '002-bb']
    E
    E         At index 0 diff: '001-aa' != '003-cc'
    E         Use -v to get more diff
    E       AssertionError: assert (not [{'under_way': True, 'next': 'marshal', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t...000gn/T/pytes
    E        +  where [{'under_way': True, 'next': 'marshal', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t...000gn/T/pytest-of-<term>/pyt
    FAILED tests/test_train.py::test_a_train_of_one_never_calls_the_marshal - Ass...
    FAILED tests/test_train.py::test_a_plan_that_adds_or_drops_a_change_is_refused
    FAILED tests/test_train.py::test_a_plan_past_the_batch_limit_is_refused - Ass...
    FAILED tests/test_train.py::test_a_plan_that_breaks_a_dependency_is_refused
    FAILED tests/test_train.py::test_the_marshals_plan_sets_the_stack_order - Ass...
    FAILED tests/test_train.py::test_a_train_from_before_the_marshal_lands_as_before
    6 failed in 12.69s

### Call 286

Command:
    cp /tmp/596-train-before-breaks.py plugins/factory/scripts/train.py && rm /tmp/596-train-before-breaks.py && grep -c "and False\|limit + 99\|>= 1 else None\|if later := None" plugins/factory/scripts/train.py; uv run --group dev pytest -q -n 4 tests/test_train.py -k "train_of_one_never or marshals_plan_sets or breaks_a_dependency or adds_or_drops or past_the_batch_limit or from_before_the_marshal" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    0
    6 passed in 12.31s

### Call 287

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_lands_the_rest_without_it 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ('RULING: PUT BACK 002\nWHY: its review keeps asking for more, and it holds the others up\n' in 'CALL: 1 round 002-bb\nFAILURE: kept 002-bb patch-1\nRULING: PUT BACK 002
    1 failed in 6.15s

### Call 288

Command:
    echo "SDLC_CPUS=${SDLC_CPUS:-unset}"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 289

Command:
    ls .sdlc/work/596-marshal-plans-the-train/; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/resume.md
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
     M tests/train_driver.py
    ?? .sdlc/work/596-marshal-plans-the-train/
    ?? plugins/factory/agents/marshal.md
    ?? plugins/factory/prompts/marshal.md
    ?? tests/prompts/marshal-fault.txt
    ?? tests/prompts/marshal-plan.txt

### Call 290

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 13.442 tests/test_release_lifecycle.py
    remote-gate-time 5.016 tests/test_release_units.py
    remote-gate-time 21.813 tests/test_remote_gate.py
    remote-gate-time 106.783 tests/test_retro.py
    remote-gate-time 2.983 tests/test_ship_rounds.py
    remote-gate-time 0.375 tests/test_spawn_git.py
    remote-gate-time 2.567 tests/test_stalled.py
    remote-gate-time 1.422 tests/test_upstream.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_patch_lifecycle.py::test_no_reader_of_the_state_is_left_out_of_the_table - AssertionError: ['train.order_refusal reads the state: list it']
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out - AssertionError: ['patch_round._patch_task reads the state: list it']
    FAILED tests/test_train.py::test_a_bisect_pass_at_the_new_tip_never_settles_it - TypeError: _bisected() missing 1 required positional argument: 'upto'
    FAILED tests/test_train.py::test_a_bisect_pass_bound_to_an_old_red_is_bisected_again - TypeError: _bisected() missing 1 required positional argument: 'upto'
    FAILED tests/test_train.py::test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault - TypeError: _bisected() missing 1 required positional argument: 'upto'
    FAILED tests/test_train.py::test_bisect_for_names_the_tip_red_only_when_every_condition_holds - TypeError: string indices must be integers, not 'str'
    FAILED tests/test_train.py::test_without_bisect_check_every_prefix_runs_check - TypeError: _bisected() missing 1 required positional argument: 'upto'
    FAILED tests/test_train.py::test_a_bisect_pass_is_no_tip_gate_line - TypeError: _bisected() missing 1 required positional argument: 'upto'
    FAILED tests/test_land.py::test_the_boundary_set_is_named - AssertionError: {'test_train.py::test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun'}
    Remote gate red (red at gate (2): pytest, gate (1): pytest, gate (4): pytest): run 51953904042

### Call 291

Command:
    grep -n "^def _bisected" tests/test_train.py; grep -n "def test_the_boundary_set_is_named" -A25 tests/test_land.py | head -40
Exit: 0
Stages: 0 0
Output:
    393-
    394-
    395-# ---------------------------------------------------------------- the message
    396-
    397-
    398-def test_a_landed_commit_says_who_passed_its_gate_and_carries_no_review_count(tmp_path) -> None:
    399-    folder = tmp_path / ".sdlc" / "work" / "008-reopen-drafts"
    400-    folder.mkdir(parents=True)
    401-    (folder / "intent.md").write_text(
    402-        "---\nid: 008\n---\n\n# 008 — Reopen saved drafts\n\n## Problem\n\nA saved draft can't be\n"
    403-        "reopened. Nothing reads it back.\n\n## Outcome\n\nIt can.\n",
    404-        encoding="utf-8",
    405-    )
    406-    message = factory.landing.land_message(tmp_path, folder, "auto", True)
    407-    assert message.splitlines()[0] == "Reopen saved drafts"
    408-    assert "A saved draft can't be reopened. See .sdlc/work/008-reopen-drafts/." in message
    409-    assert "Nothing reads it back" not in message, "the Problem's first sentence only"
    410-    assert message.rstrip().endswith("Refs #8\nSdlc-Landed: by=auto")
    411-    assert "Sdlc-Findings" not in message, "a missing line reads as unanswered, never as clean"
    412-    assert "Refs" not in factory.landing.land_message(tmp_path, folder, "person", False)

### Call 292

Command:
    grep -n "REAL_PROCESS_TESTS = " -A30 tests/test_land.py | head -40
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 293

Command:
    grep -rn "REAL_PROCESS_TESTS\b" tests/*.py | head -3
Exit: 0
Stages: 0 0
Output:
    tests/in_process.py:9:boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes
    tests/in_process.py:26:REAL_PROCESS_TESTS = frozenset(
    tests/in_process.py:113:                "mark the test real_processes and add it to REAL_PROCESS_TESTS"

### Call 294

Command:
    sed -n 1,75p tests/in_process.py
Exit: 0
Output:
        ("factory", "_MAIN_CHECKOUTS"),
        ("factory", "_BASE_FILES"),
        ("retro", "_READERS"),
    )
    # The module-level names bound to an empty value that are no cache, each with its reason;
    # `test_every_module_cache_is_reset_or_named` fails on any other.
    EXEMPT = {
        "COMMANDS": "filled at import, by each `@command`",
        "LOOP_MARKERS": "put back after each call, as the call found it",
        "_GIT_MEMO": "a step starts with none and leaves the parent's emptied, as a process does",
        "_LOCK_DEPTH": "checked: a call is refused while it shows `_main_lock()` held",
        "RETIRED_KEYS": "a constant table no code writes",
        "_READING": "cleared by `_read_memory()` before each memory reading it keeps",
        "_LAST_READING": "rewritten by `_read_memory()` with each reading, before any reader takes it",
        "factory": "a binding, set to `factory.py`'s globals as the module loads",
        "sdlc": "a binding, set to `sdlc.py`'s globals as the module loads",
        # `board.py`'s caches: `sdlc.py` binds no `board`, and loads it afresh for each `board` call
        # (`_load_board()`), so each call starts them empty (605).
        "_HISTORY": "board.py's, loaded afresh by each `board` call",
        "_PULLS": "board.py's, loaded afresh by each `board` call",

### Call 295

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_train.py'
    s=open(p).read()
    i=s.index('def _bisected(readings: list[dict], upto: int) -> list[dict]:')
    head, tail = s[:i], s[i:]
    tail = tail.replace('def _bisected(readings: list[dict], upto: int)', 'def _bisect_gates(readings: list[dict], upto: int)')
    tail = re.sub(r'\b_bisected\(', '_bisect_gates(', tail)
    s = head + tail
    old='''@needs_uv
    @pytest.mark.real_processes
    def test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun('''
    new='''@needs_uv
    def test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun('''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -c "_bisect_gates(" tests/test_train.py; grep -n "^def _bisected" tests/test_train.py; uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun tests/test_land.py::test_the_boundary_set_is_named 2>&1 | grep -E "^E   |passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 0 0 0 0
Output:
    7
    5834:def _bisected(red: str, attempt: int = 1) -> dict:
    2 passed in 4.76s

### Call 296

Command:
    grep -n "def test_no_reader_of_the_state_is_left_out_of_the_table" -B2 -A30 tests/test_patch_lifecycle.py | head -50
Exit: 0
Stages: 0 0
Output:
    320-    assert found == {"board.called", "board.got", "board.taken"}
    321-    assert lifecycles.found_in("landing", sample, _reads) == {"landing.called"}, (
    322-        "a config's `patch` is none"
    323-    )
    324-    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
    325-    assert not left, left
    326-
    327-
    328-# ---------------------------------------------------------------- the landing's guard (R13)
    329-
    330-
    331-def test_the_landing_takes_only_the_states_the_declaration_lets_land(
    332-    tmp_path, capsys, monkeypatch
    333-) -> None:
    334-    """R13: `land-check` gives a change a patch-round signal in exactly the states the declaration
    335-    doesn't let land, a state it has no words for named; and the declaration is what it reads."""
    336-    monkeypatch.setattr(factory.landing, "_preflight", lambda folder, tree: ({}, ""))
    337-
    338-    def signals(root: Path) -> list[str]:
    339-        out = _run(capsys, factory.landing.cmd_land_check, root, [])[1]

### Call 297

Command:
    grep -n "^READERS\|^PASSES_ON" -A40 tests/test_patch_lifecycle.py | grep -n "train\.\|^.*PASSES_ON\|^.*READERS\|}" | head -30
Exit: 0
Stages: 0 0 0
Output:
    5:232-    }),
    8:235-    }),
    12:239-    }),
    15:242-    }),
    20:247-    }),
    24:251-    }),
    27:254-    }),
    29:256-        None: None, "running": f"the factory is patching it, in patch round 1: {WAIT}",
    31:258-    }),
    32:259-    "board._patching": (_live, {None: None, "running": "build", "done": None, "stopped": None}),
    34:261-    "train._round_step": (_round_step, {
    36:263-    }),
    39:266-    }),
    43:275:PASSES_ON = {
    46:278-}
    52:284-    gone = lifecycles.missing_cells(LIFECYCLE, READERS)
    62:294-        READERS, state, lambda ask: ask(root, folder, lambda fn, *args: _run(capsys, fn, *args))
    71:303-    handed = {"patch", "patch_rounds"} if module in ("sdlc", "board") else set()
    72:304-    asked = lifecycles.called(fn) & {"patch_state", "patch_reading"}
    82:314-        "def got(rec):\n    return (rec.get('patch') or {}).get('state')\n"

### Call 298

Command:
    sed -n 180,282p tests/test_patch_lifecycle.py
Exit: 0
Output:
        }),
        "patch_round.stop_train_round": (_stop_train, {
            None: None, "running": "stopped", "done": "done", "stopped": "stopped",
        }),
        "patch_round.review_build": (_review_build, {
            None: None, "running": 1, "done": None, "stopped": None,
        }),
        "patch_round.open_train_round": (_open_train, {
            None: 1, "running": None, "done": None, "stopped": None,
        }),
    }  # fmt: skip
    # The functions that read a patch round's state and pass it on, deciding nothing by it, each why.
    PASSES_ON = {
        "run_records.reading": "puts the reading in what `needs_of()` and the card are given",
        "sdlc.cli_status": "puts the reading on a put-back change's record, for `patching_step()`",
    }


    @pytest.mark.portable
    def test_every_reader_has_a_cell_for_every_state() -> None:

### Call 299

Command:
    grep -n "def test_no_reader_of_either_state_is_left_out" -A25 tests/test_train_lifecycle.py; grep -n "^SCHEDULES\|^PASSES_ON\|^READERS\|^[A-Z_]* = {\|^[A-Z_]* = (" tests/test_train_lifecycle.py
Exit: 0
Output:
    879-        "def taken(state):\n    return state['ejected']\n"
    880-        "def other(state):\n    return state['order']\n"
    881-    )
    882-    assert lifecycles.found_in("train", sample, _reads) == {
    883-        "train.asked", "train.carded", "train.taken"
    884-    }  # fmt: skip
    885-    assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
    886-    left = lifecycles.unlisted(
    887-        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
    888-    )
    889-    assert not left, left
    84:ENTRY = {
    160:GONE = {"aa": ENTRY["ejected"], "bb": ENTRY["ejected"]}
    374:STARTS = {
    430:TREE_STATES = {**dict.fromkeys(("under way", "running"), True), None: False}
    536:MEMBER_READERS = {
    683:TRAIN_READERS = {
    767:PASSES_ON = {
    783:SCHEDULES = {
    811:ASKED = {

### Call 300

Command:
    sed -n 760,812p tests/test_train_lifecycle.py
Exit: 0
Output:
        "train._read_builds": "copies the live changes' build records into the train",
        "train.train_onto": "the live change before one, which it stacks on",
        "train._train_waits": "records what each live change after this one waits on",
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
        "landing._train_moved": "unstacks every live change once the base moved",
        "landing.finished": "records a merged change landed, unstacking the live ones if the base "
        "moved",
    }
    ASKED = {
        "read_train", "train_live", "train_names", "train_running", "train_run_held", "_train_order",

### Call 301

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    old='''    "landing._pr_first": "refuses a proposal unless the change is live and next, for "
        "`_land_close_step()`",
    }'''
    new='''    "landing._pr_first": "refuses a proposal unless the change is live and next, for "
        "`_land_close_step()`",
        "patch_round._patch_task": "finds the checkout holding a red the marshal laid on another "
        "change (596), deciding nothing by the train's state",
    }'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 100,180p tests/test_patch_lifecycle.py | grep -n "^def _\|NAME\b" | head -20; grep -n "^BEGAN\|^NEED\|^from\|^import\|lifecycles" tests/test_patch_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    34:def _reading(root: Path, folder: Path) -> dict:
    40:def _signals(root: Path, folder: Path, run) -> list[str]:
    45:def _offer(root: Path, folder: Path, run) -> tuple:
    50:def _next(root: Path, folder: Path, run) -> tuple:
    55:def _gate(root: Path, folder: Path, run) -> str:
    60:def _agent(root: Path, folder: Path, run) -> str:
    65:def _needs(root: Path, folder: Path, run) -> list[str]:
    69:def _column(root: Path, folder: Path, run) -> str:
    74:def _step(root: Path, folder: Path, run) -> str | None:
    78:def _live(root: Path, folder: Path, run) -> str | None:
    3:the checks every lifecycle shares (`tests/lifecycles.py`, 523). A state added there and left out of
    6:from __future__ import annotations
    8:import ast
    9:import shutil
    10:from pathlib import Path
    12:import lifecycles
    13:import pytest
    14:from factory_helpers import NAME, _change, _gate_config, _run, factory, sdlc
    20:STATES = lifecycles.states(LIFECYCLE)
    100:BEGAN = "2026-12-26T00:00:00+00:00"

### Call 302

Command:
    grep -n "def order_refusal" -A40 plugins/factory/scripts/train.py
Exit: 0
Output:
    2234-    for name in live:
    2235-        tree = Path(state["changes"][name]["worktree"])
    2236-        folder = tree / factory.work_rel(tree) / name
    2237-        rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
    2238-        now = factory.patch_state(tree, folder) if rounds else None
    2239-        if (
    2240-            now
    2241-            and now["round"] in rounds
    2242-            and (
    2243-                now["state"] == "running"
    2244-                or now["round"] in factory.patch_round.patch_unamended(tree, folder)
    2245-            )
    2246-        ):
    2247-            return f"{name}'s patch round {now['round']} is open: no order changes under it"
    2248-    return None
    2249-
    2250-
    2251-def _red_record(state: dict, trees: dict[str, Path], red: dict) -> Path | None:
    2252-    """The gate record a red names (`<change>/build/…`), in that change's checkout."""
    2253-    owner = red["file"].split("/", 1)[0]

### Call 303

Command:
    grep -n "def train_live" -A8 plugins/factory/scripts/train.py && grep -n "def _order_names" -A15 plugins/factory/scripts/train.py
Exit: 0
Output:
    260-
    261-def train_onto(state: dict, name: str) -> str | None:
    262-    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    263-    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's
    2202:def _order_names(state: dict, idents: list[str]) -> tuple[list[str], str | None]:
    2203-    """Each of `idents` as the change of the batch it names, in order, or why one names none."""
    2204-    names = []
    2205-    for ident in idents:
    2206-        found = next((n for n in state["order"] if factory.names_change(n, ident)), None)
    2207-        if found is None:
    2208-            return [], f"ORDER names {ident}, which isn't a change the yes covered"
    2209-        names.append(found)
    2210-    return names, None
    2211-
    2212-
    2213-def order_refusal(cfg: dict, state: dict, idents: list[str]) -> str | None:
    2214-    """Why an `ORDER` is refused (R7), or None: it must name exactly the live changes, each once;
    2215-    each after every live change its `depends_on:` names; no more than `[land] batch`; and no live
    2216-    change may have a train patch round running, or done but not yet amended in."""
    2217-    names, why = _order_names(state, idents)

### Call 304

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_patch_lifecycle.py tests/test_train_lifecycle.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .......................................................                  [100%]
    55 passed in 27.69s

### Call 305

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 1
Output:
    E501 Line too long (102 > 100)
        --> tests/test_train.py:8318:101
         |
    8316 |             assert said["outcome"] == "acted", said
    8317 |             assert (
    8318 |                 not _bisect_gates(readings, len(readings)) and readings[-1]["change"] == trees[1].name
         |                                                                                                     ^^
    8319 |             )
         |

    Found 1 error.

### Call 306

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 0
Output:
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/resume.md
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_patch_lifecycle.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
     M tests/train_driver.py
    ?? .sdlc/work/596-marshal-plans-the-train/
    ?? plugins/factory/agents/marshal.md
    ?? plugins/factory/prompts/marshal.md
    ?? tests/prompts/marshal-fault.txt
    ?? tests/prompts/marshal-plan.txt

### Call 307

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/596-marshal-plans-the-train/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 308

Command:
    ls .sdlc/work/596-marshal-plans-the-train/build/ 2>/dev/null; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596 > /dev/null 2>&1; echo "exit $?"
Exit: 0
Output:
    exit 0

### Call 309

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_patch_lifecycle.py tests/test_train_lifecycle.py tests/test_land.py tests/test_retro.py tests/test_metrics.py tests/test_prompts.py tests/test_patch_round.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 16%]
    ........................................................................ [ 22%]
    ........................................................................ [ 27%]
    ........................................................................ [ 33%]
    ........................................................................ [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 50%]
    ........................................................................ [ 55%]
    ........................................................................ [ 61%]
    ........................................................................ [ 67%]
    ........................................................................ [ 72%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ........................................................................ [ 94%]
    .................................................................        [100%]
    1289 passed in 407.74s (0:06:47)

### Call 310

Command:
    uv run --quiet --script scripts/sdlc.py accept 596
Exit: 0
Output:
        },
        {
          "name": "round-diffs-cite-d1",
          "command": "f=plugins/factory/scripts/train.py && d=$(awk '/^def _round_diffs\\(/{on=1} on{print} on&&/\"\"\"$/{exit}' \"$f\" | tr -s '[:space:]' ' ') && printf '%s' \"$d\" | grep -qF \"by 581's D1, in place of R15's diff from the fir
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "7cb077bde81a917e88294ce8f469cfd1e0906a2a",
      "problems": [],
      "warnings": []
    }

### Call 311

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/596-marshal-plans-the-train/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

