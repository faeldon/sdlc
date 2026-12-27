# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a2b4a5be-2f73-4972-842d-47ab591181a0
Task: build

### Call 1

Command:
    ls .sdlc/work/604-marshal-adds-ready-changes && cat .sdlc/work/604-marshal-adds-ready-changes/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    second question, though often it would have landed without one. The person asked that the marshal
    (596, the agent that plans the train and rules on its patch rounds) be able to "bring in changes
    that are also ready to land". The limit, agreed in the same discussion: the person's yes approved a
    specific batch on terms they saw, which is the plugin's main promise, so only a change with no
    signal, one that would have landed without asking under `land.auto`, may join a train the person
    didn't name it in.

    ## Outcome

    - The marshal's plan, at any ruling after `train --begin`, may add a ready change the batch didn't
      hold, and only one `land-check` reads as clear (no signal: no sensitive path, no person's step,
      no assumed decision, no ESCALATE, and the rest `clear` counts).
    - A ready change with a signal is never added: the marshal proposes it for the next landing, and
      the train's report and `status` say so.
    - `train --run` checks each addition before it acts, as it checks the marshal's order: the
      change's dependencies, the batch limit (`land.batch`) and its signals, read afresh by
      `land-check`. An addition that fails a check is refused, with why, and the train goes on without
      it.
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/604-marshal-adds-ready-changes/intent.md | sed -n 25,200p; echo ======; cat .sdlc/work/604-marshal-adds-ready-changes/spec.md
Exit: 0
Output:
    - **Design notes:** the one section (a discussion with the person) agrees with the intent. Its
      decisions became R3 and R4 (no-signal only; a signalled change is proposed, never added), R5, R6
      and R3 (dependencies, limit, signals checked by `train --run`), and the `depends_on: [596]`
      ordering, which 596's landing has met. No disagreement, and no image or file named that I
      couldn't read.

    Left for the person:

    - **Should the train also call the marshal when a change becomes ready (a `join` call)?** With this
      spec, additions happen only at calls already made: the plan, and the four failure calls. A train
      where nothing goes wrong takes no newcomer. A `join` call fixes that, at the cost of one paid opus
      session per newcomer. Recommended: not in this change. See how often additions happen first.
    - **What counts toward `[land] batch`?** This spec counts live, proposed and landed changes (R6).
      Counting ejected ones too would cap everything a train ever touches, and would refuse more
      additions after an ejection.
    - **The new field's name, `joined=mid-train`.** Retro and any later reader key on it. Another name
      costs nothing now and something once history holds it.
    - **Autopilot's trains take no addition (R7).** This follows autopilot's bounded run (a seed comes
      in only when `--seeds` names it). If you want autopilot's trains to take clear newcomers too, its
      approval would need to say so.

### Call 3

Command:
    cat .sdlc/work/604-marshal-adds-ready-changes/plan.md; ls -R .sdlc/work/604-marshal-adds-ready-changes/runs | head -50
Exit: 0
Stages: 0 0
Output:
    2.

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
    spec-writer.sessions

### Call 4

Command:
    git status --short && git log --oneline -3 && wc -l plugins/factory/scripts/train.py plugins/factory/scripts/landing.py scripts/run_records.py plugins/factory/prompts/marshal.md plugins/factory/agents/marshal.md plugins/factory/tests/test_train.py tests/test_train.py 2>&1; ls plugins/factory; ls plugins/factory/tests 2>/dev/null | head
Exit: 0
Stages: 1 0
Output:
    ?? .sdlc/work/604-marshal-adds-ready-changes/
    9de967e1 Close 618-no-base-read-as-an-option
    e259392b No base branch or spike base reaches git as an option
    74c3d66b Close 617-release-paths-stay-literal
    wc: plugins/factory/tests/test_train.py: open: No such file or directory
        3567 plugins/factory/scripts/train.py
        4295 plugins/factory/scripts/landing.py
        4185 scripts/run_records.py
          29 plugins/factory/prompts/marshal.md
          63 plugins/factory/agents/marshal.md
        8497 tests/test_train.py
       20636 total
    agents
    hooks
    MACHINE.md
    NOTICE
    prompts
    README.md
    scripts
    skills

### Call 5

Command:
    grep -n "^def \|^[A-Z_]* = \|^class " plugins/factory/scripts/train.py
Exit: 0
Output:
    2773:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    2806:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    2884:def _clearance_now(main: Path, reading: dict) -> dict:
    2896:def deploy_said(deploy: dict) -> str:
    2917:def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    2945:def _wait_stop(name: str, out: dict) -> dict:
    2961:def _run_end(
    3011:def _met_lock(result: dict) -> bool:
    3021:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3043:def _run_loop(main: Path) -> int:
    3051:def _run_steps(main: Path) -> int:
    3166:def _settle_counter(root: Path) -> None:
    3180:def _rebase_settling(
    3204:LAND_RESOLUTION = Path("runs") / "land-resolution"
    3209:REPLAYED = "replayed"
    3213:SYMLINK_MODE = "120000"
    3216:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    3230:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    3250:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    3292:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:

### Call 6

Command:
    sed -n 1,80p plugins/factory/scripts/train.py && sed -n 200,300p plugins/factory/scripts/train.py
Exit: 0
Output:
            return None
        return state, state["changes"][folder.name]


    def _worktree_print(tree: Path, folder: Path) -> str | None:
        """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
        its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
        untracked file, which that diff leaves out: the change's own folder is untracked until the
        train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its
        path alone. The change's `runs/` is left out of all of them, since every refusal rewrites
        `runs/land-step.md` and a reading writes into other changes' copies. None when git, or an
        untracked file, can't be read."""
        runs = folder.relative_to(tree).as_posix() + "/runs"
        head = factory._git(tree, "rev-parse", "HEAD")
        entries = factory.landing._status_entries(tree)
        if not head or entries is None:
            return None
        try:
            diff = factory.landing._git_run(
                tree, ["diff", "--binary", "HEAD", "--", ".", f":(exclude){runs}"], binary=True

### Call 7

Command:
    sed -n 528,840p plugins/factory/scripts/train.py
Exit: 0
Output:
        """Each change's checkout by its branch, one mid-rebase included (its HEAD detached, its
        branch read from the rebase's own state, `current_branch()`), which `worktrees()` leaves out.
        A checkout's branch is the one the same `worktree list` names (407, as `sdlc.py`'s
        `_change_trees()`), `current_branch()` asked only where it names none; a checkout whose folder
        is gone has none, as git run in it had."""
        found = {}
        listed = dict(factory.worktrees(main))
        for path in factory._all_checkouts(main):
            if not path.is_dir():
                continue
            branch = listed[path] if path in listed else factory.current_branch(path)
            if factory.DIR_RE.match(branch):
                found[branch] = path
        return found


    def _train_reading(main: Path, cfg: dict, state: dict) -> int:
        base = state["base"]
        trees = _change_checkouts(main)
        out: dict = {

### Call 8

Command:
    sed -n 837,1104p plugins/factory/scripts/train.py
Exit: 0
Output:
                kept = [f"land-{n}: {line}" for line in verdict["kept"]]
                return patching(name, {"cause": "review", "kept": kept}, failure)
            if verdict["next"] == "stop":
                # Only checks out of time, alone in the round: running them again may land it (529 R12).
                only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
                late = {"timed_out": only} if only else {}
                return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = factory.landing.checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    # The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's
    # ejects a gate's fault and stops on a kept line, as before.
    TRAIN_PATCHERS = ("person", "auto")

### Call 9

Command:
    sed -n 2100,2630p plugins/factory/scripts/train.py
Exit: 0
Output:
            )  # fmt: skip
        records = factory.prompt_part(
            "marshal", "records", order=order, changes=changes, calls=_calls_said(state, call),
            failures=_failures_said(state), instructions=instructions,
        )  # fmt: skip
        return f"{head} {why}\n\n{records}", target


    # ---------------------------------------------------------------- the loop: train --run
    #
    # `train --run` takes the steps `train` names, each through the command the land skill ran, until
    # `done` or the first stop that is the person's (147). The loop is this script, never an agent:
    # it commits nothing itself, and each step is a subprocess of this script, so the step is the
    # command the tests pin, several agents run at once without sharing stdout, and the next reading
    # alone decides. It holds `TRAIN_RUN_LOCK` for its whole life, on an open descriptor, so the OS
    # frees it however the loop ends; its children are told by `TRAIN_RUN_ENV`, as `sdlc.py`'s
    # `LOCK_HELD_ENV` tells a handed-off close. `--cancel` writes `TRAIN_CANCEL`, read between steps.


    TRAIN_CANCEL = "sdlc-factory-train.cancel"

### Call 10

Command:
    grep -n "RULING\|def read_ruling\|def train_members\|def _train_table\|MEMBER_LIFECYCLE\|def member_state\|def read_train\|def marshal_path\|MARSHAL_CHECKED" scripts/run_records.py | head -40
Exit: 0
Stages: 0 0
Output:
    1195:RULING_EVIDENCE_RE = re.compile(r"^EVIDENCE:\s*(.+?)\s*$", re.I)
    1196:RULING_BODY_RE = re.compile(r"^(CONTINUE|STOP|PUT BACK|ORDER|FAULT)\b\s*(.*)$", re.I)
    1197:RULING_CHANGE_RE = re.compile(r"^\d+(?:-[a-z0-9][a-z0-9-]*)?$")
    1199:RULING_WRAP_RE = re.compile(r"^(?:[-*]\s+)?[`*_]*(.*?)[`*_]*$")
    1202:def marshal_path(k: int, checked: bool = False) -> Path:
    1203:    """Call `k`'s reply (`MARSHAL_REPLY`) or its checked record (`MARSHAL_CHECKED`), from the
    1205:    return Path((MARSHAL_CHECKED if checked else MARSHAL_REPLY).as_posix().replace("<k>", str(k)))
    1210:    return RULING_WRAP_RE.match(line.strip()).group(1).strip()
    1213:def read_ruling(text: str) -> dict | None:
    1214:    """A marshal's reply read (596 R11): its last `RULING:` line outside a fence, as `kind` (one of
    1215:    `RULINGS`), `changes` (the numbers or folder names it names, in its order), `said` (the ruling
    1221:    rulings = [m.group(1) for m in map(RULING_RE.match, lines) if m]
    1225:    m = RULING_BODY_RE.match(body)
    1230:    if not all(RULING_CHANGE_RE.match(c) for c in changes):
    1235:    whys = [w.group(1) for w in map(RULING_WHY_RE.match, lines) if w]
    1236:    evidence = [_unwrapped(e.group(1)) for e in map(RULING_EVIDENCE_RE.match, lines) if e]
    1514:# holds its lock; `begins` holds the states a second one may begin in. `MEMBER_LIFECYCLE` is one
    1531:MEMBER_LIFECYCLE = {
    1560:def member_state(train: dict | None, name: str) -> str | None:
    1561:    """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:

### Call 11

Command:
    sed -n 700,840p scripts/run_records.py; echo =====; sed -n 1180,1250p scripts/run_records.py; echo ====; sed -n 1500,1600p scripts/run_records.py
Exit: 0
Output:
    # builder's choice. Where a restart or an upgrade may begin is `starts_from()`.
    # `tests/test_stage_lifecycle.py`.
    _OPEN = ("plan", "spike", "design", "build", "test", "ship")
    STAGE_LIFECYCLE = {
        "states": (*_OPEN, "shipped", "dropped"),
        "transitions": (
            (None, "plan", "new"),
            *(
                (source, to, by)
                for source, to in (
                    ("plan", "design"), ("plan", "build"), ("design", "build"), ("build", "test"),
                    ("spike", "plan"), ("spike", "design"), ("spike", "build"), ("spike", "test"),
                )
                for by in ("stage", "by hand")
            ),
            ("test", "ship", "by hand"),
            ("spike", "ship", "by hand"),
            *((source, "spike", "by hand") for source in _OPEN if source != "spike"),
            ("build", "plan", "upgrade"),
            ("test", "build", "restart"),

### Call 12

Command:
    grep -n "def test_\|MEMBER_LIFECYCLE" tests/test_train_lifecycle.py | head -50
Exit: 0
Stages: 0 0
Output:
    2:`MEMBER_LIFECYCLE` declare their states, what moves them, when a second train may begin and when a
    37:TRAIN, MEMBER = records.TRAIN_LIFECYCLE, records.MEMBER_LIFECYCLE
    102:def test_the_trains_state_is_read_from_its_file_and_its_lock(tmp_path, capsys, made, state) -> None:
    118:def test_a_changes_state_is_read_from_the_trains_file(tmp_path, made, state) -> None:
    163:def test_each_command_makes_the_trains_declared_moves_and_no_other(
    212:def test_each_command_makes_a_changes_declared_moves_and_no_other(
    301:def test_train_members_reads_as_read_train(tmp_path, monkeypatch, text) -> None:
    314:def test_train_members_never_raises_on_a_garbled_entry() -> None:
    326:def test_a_train_begins_only_in_the_states_the_table_lets_it(
    382:def test_no_build_starts_on_a_change_live_in_a_train(tmp_path, monkeypatch, capsys, command):
    407:def test_fresh_never_moves_the_branch_of_a_change_live_in_a_train(tmp_path, capsys, state) -> None:
    835:def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
    854:def test_every_reader_of_a_changes_state_says_what_its_cell_does(
    864:def test_every_reader_of_the_trains_state_says_what_its_cell_does(
    875:def test_no_reader_of_either_state_is_left_out() -> None:

### Call 13

Command:
    sed -n 1,100p tests/test_train_lifecycle.py; sed -n 200,330p tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_train_members_never_raises_on_a_garbled_entry() -> None:
        """524 R7: a text `read_train()` accepts whose order holds no name, or whose entry is no table:
        the reading passes over the first and gives the second no state, where status would stop."""
        text = '{"order": [1, {}, "002-bb", "001-aa"], "changes": {"002-bb": 1, "001-aa": {}}}'
        assert records.train_members(text) == [
            {"change": "002-bb", "state": None}, {"change": "001-aa", "state": "live"}
        ]  # fmt: skip


    # ---------------------------------------------------------------- when a train may begin (R10)


    def test_a_train_begins_only_in_the_states_the_table_lets_it(
        tmp_path, monkeypatch, capsys, made
    ) -> None:
        """R10: `train --begin` begins with no train and refuses in every state `begins` leaves out;
        a state added to the table begins one, so the table is what it reads."""

### Call 14

Command:
    sed -n 120,200p tests/test_train_lifecycle.py; grep -n "def wrong_moves" -A40 tests/lifecycles.py
Exit: 0
Output:
    115-                    if (source, to, command) not in declared:
    116-                        problems.append(
    117-                            f"{command} moves {source} to {to}, which the table doesn't declare"
    118-                        )
    119-    owed = [row for row in table["transitions"] if row[2] != BY_HAND and row not in seen]
    120-    return problems + [f"never seen: {a} to {b} by {by}" for a, b, by in owed]
    121-
    122-
    123-# ---------------------------------------------------------------- the readers
    124-
    125-
    126-def missing_cells(table: dict, readers: dict[str, tuple]) -> list[str]:
    127-    """Each declared state, no record included, a reader has no cell for. `readers` is
    128-    `{"<module>.<function>": (ask, {state: answer})}`."""
    129-    return [
    130-        f"{state} in {name}"
    131-        for name, (_, cells) in readers.items() for state in states(table) if state not in cells
    132-    ]  # fmt: skip
    133-
    134-

### Call 15

Command:
    grep -n "marshal\|^def \|^from\|^import" tests/test_train.py | head -150
Exit: 0
Stages: 0 0
Output:
    2545:def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
    2560:def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:
    2618:def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    2642:def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:
    2682:def test_a_train_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:
    2723:def _file_an_idea(root: Path, capsys, n: int) -> None:
    2734:def test_a_move_mid_train_re_stacks_the_rest_and_counts_once(tmp_path, capsys) -> None:
    2787:def _title(root: Path, name: str) -> str:
    2796:def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    2805:def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None:
    2832:def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
    2879:def test_a_change_carrying_the_register_re_stacks_on_a_register_move(tmp_path, capsys) -> None:
    2901:def _ran(capsys, fn, *args) -> str:
    2910:def _waits(tree: Path) -> tuple[str, str | None]:
    2918:def test_a_waiting_change_records_what_it_waits_on(tmp_path, capsys) -> None:
    2947:def test_a_resolution_leaves_the_worktree_clean(tmp_path, capsys) -> None:
    2968:def test_a_failed_resolution_leaves_no_marker(tmp_path, capsys) -> None:
    2993:def test_the_train_driver_takes_every_step_a_reading_names() -> None:
    3032:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    3040:def _committed_step(root: Path, name: str) -> dict:

### Call 16

Command:
    grep -n "def test_.*marshal\|def test_.*ruling\|def test_.*fault\|def _marshal\|def test_a_train_from_before\|def test_a_cancel_during" tests/test_train.py; cat tests/train_driver.py | head -200
Exit: 0
Stages: 0 0
Output:
                for role in out["verdict"]["mend"]:
                    if mend is not None:
                        mend(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                        _recorded(reply)
                    with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n}\n")
            elif nxt == "reask":
                n = out["verdict"]["round"]
                for role in out["verdict"]["reask"]:
                    again = reask or mend
                    if again is not None:
                        again(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                        _recorded(reply)
                    with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:

### Call 17

Command:
    sed -n 200,400p tests/train_driver.py
Exit: 0
Output:
    bash_calls(reply, 0)
    print(json.dumps({"type": "assistant",
                      "message": {"role": "assistant", "content": [{"type": "text", "text": reply}]}}))
    print(json.dumps({"type": "result", "is_error": False, "result": reply}))
    """


    def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):
        """A stand-in `claude` on PATH for the agents `train --run` starts. `plan` maps
        `<change>:<agent>` or `<agent>` (`reviewer-behaviour`, `arbiter`, `builder`) to what it
        does: `reply`, its text (a passing one by default); `write`, files to write in its worktree;
        `sleep`, seconds; `run`, a command (an argv) to run before it replies; `block`, a flag file:
        the first call writes it and `<flag>.started`, then waits for good; `once`, the entry used
        on the agent's first call in that worktree alone, every later call replying `then_reply` (a
        passing one when unset) and doing nothing else; `exit`, a code it exits with, once logged,
        replying nothing (596 R12). Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)

### Call 18

Command:
    sed -n 7560,7800p tests/test_train.py
Exit: 0
Output:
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
            return 0, [reply], None, {"usd": 0.5, "duration_ms": 700, "turns": 1}, []

        monkeypatch.setattr(factory, "_claude", fake)
        code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
        assert code == 0 and out["role"] == "marshal" and out["model"] == "opus", out

### Call 19

Command:
    sed -n 7850,8060p tests/test_train.py; sed -n 8280,8500p tests/test_train.py
Exit: 0
Output:
        assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "gate"), after
        assert "the marshal laid it on" in after["reason"], after
        assert not _bisect_gates(readings, at + 1), "no bisect before the eject"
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
        assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [
            (trees[1].name, "review")
        ]
        assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]

### Call 20

Command:
    sed -n 825,1042p tests/test_train.py; grep -n "def _strip_marshal\|^FAULT_BB\|def _red_saying\|^needs_uv\|def _fixing\|def _bisect_gates" -A14 tests/test_train.py | head -100
Exit: 0
Stages: 0 0
Output:
    8269:FAULT_BB = (
    8270-    "RULING: FAULT 002\nWHY: bb adds bad.txt, which the check refuses\nEVIDENCE: FAIL bad.txt\n"
    8271-)
    8272-
    8273-
    8274:def _bisect_gates(readings: list[dict], upto: int) -> list[dict]:
    8275-    """The gates of a prefix below the tip among `readings[:upto]`: the bisect's."""
    8276-    return [
    8277-        r for r in readings[:upto] if r["next"] == "gate" and r.get("prefix", 0) < r.get("of", 0)
    8278-    ]
    8279-
    8280-
    8281-@needs_uv
    8282-def test_a_quoted_fault_skips_the_bisect(tmp_path, capsys) -> None:
    8283-    """596 R24: a red tip with three live changes asks the marshal (`fault`) before any bisect; a
    8284-    `FAULT 002` whose evidence is a line of the red output naming a path only change 2 edits is
    8285-    accepted: change 2's patch round opens on the tip's red, no bisect gate runs, the failure is
    8286-    recorded on change 2, the patch prompt names the red where it is, the call's record says the
    8287-    bisect was skipped, and the tip is gated again before any close."""
    8288-    root, trees = _red_saying(tmp_path)

### Call 21

Command:
    grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/landing.py | head -200
Exit: 0
Stages: 0 0
Output:
    3288:def _amend_patch(root: Path, folder: Path) -> str | None:
    3332:def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:
    3343:def _train_followed(root: Path, state: dict, tip: str) -> None:
    3351:def _train_moved(root: Path, folder: Path, state: dict, tip: str) -> int:
    3368:def cmd_land_close(root: Path, ident: str) -> int:
    3387:def _land_close_step(root: Path, ident: str) -> int:
    3411:def _close_guards(root: Path, folder: Path) -> int | None:
    3498:def _close_here(root: Path, main: Path, folder: Path, ident: str, named: tuple | None) -> int:
    3531:def _report_released(main: Path, name: str, closed: dict) -> None:
    3553:def _way_on(num: str) -> str:
    3557:def _pr_first(root: Path, folder: Path, state: dict | None, member: str | None) -> int | None:
    3583:def _close_check(main: Path, num: str) -> tuple[int, dict | None, str]:
    3588:def _approved(state: dict, name: str, shown: dict) -> tuple[list[str] | None, str | None]:
    3611:def _proposal(shown: dict) -> dict:
    3617:def _pr_propose(root: Path, main: Path, folder: Path, named: tuple | None) -> int:
    3675:def _own_commits(tree: Path, base: str) -> int:
    3681:def _pr_waiting(root: Path, folder: Path, state: dict, shown: dict | None = None) -> int:
    3731:LANDED_VIA = "Sdlc-LandedVia"
    3734:def closed_on_base(main: Path, state: dict, name: str) -> str | None:
    3765:def finished(main: Path, state: dict, mine: dict, close: str) -> None:

### Call 22

Command:
    sed -n 2034,2145p plugins/factory/scripts/landing.py
Exit: 0
Output:
        shown = "\n\n".join(blocks) if batch else None
        record, said = read_shown(root)
        changed = shown_changes(names, blocks, record) if batch else None
        text = shown if changed is None else f"{changed}\n\n{shown}"
        path = None
        if asking and batch and not clear:
            path, wrote = write_shown(root, names, blocks, text, record)
            warnings += [wrote] if wrote else []
        return factory.emit({
            "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
            **asked, "shown": shown, "changed": changed,
            "preview": factory._preview_cut(text, path) if text else None,
            "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],
            "warnings": warnings + ([said] if said else []),
        })  # fmt: skip


    # What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
    # in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.
    ENTRIES = "entries.md"

### Call 23

Command:
    sed -n 1617,1720p plugins/factory/scripts/landing.py
Exit: 0
Output:
        elif said.get("filed"):
            add("issue", f"came from a public issue (its own, #{said['filed'][0]})")
        elif said.get("filed_unread"):
            add("issue", f"may have come from a public issue: {said['filed_unread']}")
        ci = pre.get("ci") or {}
        if ci.get("state") == "red":
            said = f"CI on {ci.get('branch')} is red at {(ci.get('sha') or '')[:7]}"
            add("ci", said + (f": {ci['url']}" if ci.get("url") else ""))
        bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
        if behind and behind[0] >= bound:
            count, shared = behind
            both = f"; both changed {', '.join(shared[:5])}" if shared else ""
            add("behind", f"{count} commits behind {factory._base(worktree) or 'the base branch'}"
                f"{both}: {BEHIND_SAID}")  # fmt: skip
        impact = read_impact(folder)
        if impact is None:
            add("impact", "decision.md proposes no `- IMPACT:`")
        elif impact == "breaking":
            add("impact", "impact: breaking")
        if decision == "ESCALATE":

### Call 24

Command:
    sed -n 1720,1790p plugins/factory/scripts/landing.py; sed -n 1940,2020p plugins/factory/scripts/landing.py
Exit: 0
Output:
            opening = (
                f"Yes proposes {n} change{'s' if n != 1 else ''} in this order, {names}: each "
                f"committed, stacked on {base}, {gate}and proposed one pull request at a time, each "
                "finished once GitHub merges it."
            )
        opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)
        if n >= 2:
            opening += " " + MARSHAL_SHORT
        eye = [f"{c['change']}: {'; '.join(c['signals'])}." for c in batch if c["signals"]]
        if not gated:
            eye.append(f"Not gated, since {base} names no [commands] check.")
        if caps := [c["cases"].get("cap_usd") for c in batch if c["cases"]]:
            ceiling = sum(cap for cap in caps if cap is not None)
            unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
            eye.append(f"A paid run: the skills' cases run, at most ${_usd(ceiling)}{unknown}.")
        return opening, eye


    def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
        """How many commits the base branch has that the change's branch lacks, and the paths both

### Call 25

Command:
    sed -n 1820,1945p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if gated
            else f"not gated, since {base} names no [commands] check ({resolved}; "
            f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
        )
        verb = "Propose" if pr else "Land"
        closed = PR_CLOSED.format(base=base) if pr else "closed in order, pushed as git.push says"
        marshal = f"{MARSHAL_SAID}, " if n >= 2 else ""
        return (
            f"{verb} {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
            f"committed, stacked in this order on {base}, {gate}, {marshal}"
            f"brought up to date as often as {base} moves while "
            f"landing, up to {moves} times (a move that touches only the register rebased as each "
            f"change closes, never gated or reviewed again), and {closed}? "
            "(yes / yes, with a change / leave one out / no)"
        )


    # How the question says a batch ends where the base branch lands through pull requests (555 R3),
    # in place of the close and its push.
    PR_CLOSED = (

### Call 26

Command:
    sed -n 2573,2651p plugins/factory/scripts/landing.py; sed -n 2838,3024p plugins/factory/scripts/landing.py
Exit: 0
Output:
                retire_nits(folder, nits)
                _stage(root, (folder / ENTRIES).relative_to(root).as_posix())
            if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
                plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
                return _land_refused(root, folder, out, why, plain)
        elif meta.get("stage") == "shipped" and factory.patch_round.patch_unamended(root, folder):
            # A change a train put back, with a done patch round: amended into its landing commit
            # (456 R18), so a later put-back keeps it.
            if why := _amend_patch(root, folder):
                plain = PATCH_STRAYS if why.startswith("untracked") else None
                return _land_refused(root, folder, out, why, plain)
        # Else landed before, its commit made: it stands, and the train stacks it.
        if landing_:
            _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
        out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
        out.update(state="committed", round=factory.land_round(folder) or None)
        return factory.emit(out)


    def cmd_land_patched(root: Path, ident: str) -> int:

### Call 27

Command:
    sed -n 3120,3145p plugins/factory/scripts/landing.py; grep -rn "_relanded_by_person\|def persons_impact\|def _train_cleared" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
        _, cfg_out, _ = factory._sdlc(["config"], root)
        refs = ((cfg_out or {}).get("archive") or {}).get("ids_from") == "github"
        message = land_message(root, folder, by, refs, nits, unreviewed, persons, proposed)
        try:
            done = _git_run(root, ["commit", "-q", "-F", "-"], input=message)
        except OSError as e:
            return f"the commit failed: {e}"
        if done.returncode:
            said = (done.stderr or "").strip() or (done.stdout or "").strip()
            said = said or f"git exited {done.returncode}"
            return f"the commit failed: {said[-500:]}"
        return None


    def _status_entries(root: Path) -> list[tuple[str, str]] | None:
    plugins/factory/scripts/landing.py:3382:    the person began, is recorded as theirs first (`_relanded_by_person()`, 311 D2). git's
    plugins/factory/scripts/landing.py:3423:    if why := _relanded_by_person(root, folder):
    plugins/factory/scripts/landing.py:3839:def _relanded_by_person(root: Path, folder: Path) -> str | None:
    plugins/factory/scripts/landing.py:3978:def persons_impact(root: Path, folder: Path) -> str | None:
    plugins/factory/scripts/landing.py:3987:def _train_cleared(root: Path, folder: Path) -> None:

### Call 28

Command:
    sed -n 3835,3900p plugins/factory/scripts/landing.py; sed -n 3975,4000p plugins/factory/scripts/landing.py
Exit: 0
Output:
        approver's; None when they gave none."""
        named = factory.train.train_names(root, folder)
        given = named[1].get("impact") if named else None
        return given and factory.run_records.impact_now(given)


    def _train_cleared(root: Path, folder: Path) -> None:
        """The step a landing command refused on, since done (a `resolve --continue` that finished, a
        commit made on a rerun): the train that names the change forgets the refusal, its print and
        any retry (400 R7, R10), and the fault its reading made of it, so its next reading goes on
        (279). Read afresh, and only while the
        change is live: an ejection, the person's choice, is never undone."""
        named = factory.train.train_names(root, folder)
        if named is None:
            return
        state, mine = named
        if not mine.get("failed") and mine.get("fault_cause") != "refusal" and not mine.get("retried"):
            return
        mine.update(failed=None, failed_print=None, failed_in_rebase=None, retried=None)
        if mine.get("fault_cause") == "refusal":

### Call 29

Command:
    grep -n "gate=\|GATE_FIELD_RE" plugins/factory/scripts/landing.py | head -20; grep -n "def test_land_message\|def test_the_landing_question_names_the_marshal" -A30 tests/test_land.py | head -90
Exit: 0
Stages: 0 0
Output:
    1480-    short = (
    1481-        "The marshal may change the order (dependencies kept), put back a change that can't land "
    1482-        "on these terms, or stop the train for you."
    1483-    )
    1484-    for kw in ({}, {"gated": False}, {"pr": True}):
    1485-        asked = landing.land_question(two, "main", **kw)
    1486-        assert f"), {said}, brought up to date as often as main moves" in asked, (kw, asked)
    1487-        opening, _ = landing.land_short(two, "main", **kw)
    1488-        assert opening.endswith(f" {short}"), (kw, opening)
    1489-    one = [_entry("001-a", signals=[])]
    1490-    assert landing.land_question(one, "main") == ONE_ASKED
    1491-    assert landing.land_short(one, "main") == (ONE_SHORT, [])
    1492-    assert "marshal" not in landing.land_question(one, "main", gated=False, pr=True)
    1493-    assert "marshal" not in landing.land_short(one, "main", gated=False, pr=True)[0]
    1494-
    1495-
    1496-def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    1497-    """103 R3: the script words the question, a clause for each thing some change holds."""
    1498-    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    1499-    assert plain == (

### Call 30

Command:
    grep -n "land_message(" tests/*.py | head; grep -n "def test_.*message\|def test_.*landed_line\|def test_.*Landed" tests/test_land.py | head -20
Exit: 0
Stages: 1 0
Output:
    tests/test_autopilot.py:199:    text = factory.landing.land_message(root, folder, "autopilot", False)
    tests/test_autopilot.py:4042:    text = factory.landing.land_message(root, folder, "autopilot", False)
    tests/test_land.py:406:    message = factory.landing.land_message(tmp_path, folder, "auto", True)
    tests/test_land.py:412:    assert "Refs" not in factory.landing.land_message(tmp_path, folder, "person", False)
    tests/test_land.py:427:    message = factory.landing.land_message(tmp_path, folder, "person", True)
    tests/test_land.py:1134:    again = factory.landing.land_message(tree, folder, "person", False)
    tests/test_land.py:1135:    assert again == factory.landing.land_message(tree, folder, "person", False)
    tests/test_land.py:1291:    plain = factory.landing.land_message(tree, folder, "person", False)
    tests/test_land.py:1301:    message = factory.landing.land_message(tree, folder, "person", False)
    tests/test_land.py:1310:    assert factory.landing.land_message(tree, folder, "person", False) == message

### Call 31

Command:
    sed -n 390,430p tests/test_land.py; cat plugins/factory/prompts/marshal.md; cat plugins/factory/agents/marshal.md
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
      red tip is at fault for: each `EVIDENCE:` line a whole line of the red output, quoted word for
      word, never a part of one nor a line as short as `FAIL` or `Error`, which nearly every red
      holds; and each either seen in a red gate of that change's own folder, or naming a path that
      change edits and no other live change does. An accepted fault takes the step a bisect would
      have found, without the bisect; anything else bisects.

    At the plan, only `ORDER` and `CONTINUE` are taken; on a red tip, only `FAULT` and `CONTINUE`.

### Call 32

Command:
    grep -n "def train_of\|def _train_lines" -A45 scripts/sdlc.py | head -120
Exit: 0
Stages: 0 0
Output:
    6025-    `command`, `since` (its `at`), `running` (`deploy_running()`, tried only for a `deploying`
    6026-    entry), whether a landing train names it (`train`), its line as `said`, and a stopped or
    6027-    waiting one's `exit`, `line`, `tail`, `why` and `person_command` (516) when it has them;
    6028-    sorted by change. A `deploying` entry whose
    6029-    lock is free is read again, since its close writes the outcome before it lets the lock go.
    6030-    Writes nothing, and never makes a lock."""
    6031-    found = deploy_record(home)
    6032-    order = _train_order(home) if found else None
    6033-    out = []
    6034-    for name, entry in sorted(found.items()):
    6035-        running = entry.get("state") == "deploying" and deploy_running(home, name)
    6036-        if entry.get("state") == "deploying" and not running:
    6037-            entry = deploy_record(home).get(name)
    6038-            if entry is None:
    6039-                continue
    6040-        train = bool(order) and name in order
    6041-        shown = {"change": name, "state": entry.get("state"), "command": entry.get("command"),
    6042-                 "since": entry.get("at"), "running": running, "train": train}  # fmt: skip
    6043-        kept = ("exit", "line", "tail", "why", "person_command")
    6044-        shown |= {k: entry[k] for k in kept if k in entry}

### Call 33

Command:
    grep -n "train" tests/test_status.py | head -30
Exit: 0
Stages: 0 0
Output:
    476:    """The train's run lock, held as its loop holds it, until the descriptor is closed."""
    483:def test_status_prints_the_train_and_json_carries_it(tmp_path, capsys, monkeypatch) -> None:
    484:    """524 R5, R6: with a train under way, `■ Train: <n>` comes after the board's states and lists
    485:    each change in the train's order, landed, put back or at its landing step with what it waits
    487:    `--json`'s `train` holds the same."""
    489:    _train(root)
    497:    train = json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]
    498:    assert sdlc._train_lines(train) == section[1 : 2 + len(TRAIN)], "the text says what it holds"
    499:    assert [(c["change"], c["state"]) for c in train["changes"]] == [
    503:    assert (train["running"], train["command"]) == (False, "/sdlc-factory:land 008")
    507:        train = json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]
    511:    assert (train["running"], train["command"]) == (True, None)
    514:def test_status_leaves_the_train_out_with_none(tmp_path, capsys, monkeypatch) -> None:
    516:    section, and `train` is null. One with nothing left to land names no command."""
    523:        assert json.loads(_status(root, capsys, monkeypatch, "--json"))["train"] is None, text
    524:    _train(root, TRAIN[:2])
    529:def test_reading_the_train_writes_nothing(tmp_path, capsys, monkeypatch) -> None:
    530:    """524 R8: reading a train, its run lock absent, changes no file in the checkout, its worktrees
    533:    _train(root)
    549:    assert json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]

### Call 34

Command:
    sed -n 391,530p tests/test_status.py
Exit: 0
Output:
        assert (train["running"], train["command"]) == (True, None)


    def test_status_leaves_the_train_out_with_none(tmp_path, capsys, monkeypatch) -> None:
        """524 R5, R6: no state file, or one that won't read, bytes that are no text among them: no
        section, and `train` is null. One with nothing left to land names no command."""
        root = _repo(tmp_path)
        state = root / ".git" / sdlc.run_records.TRAIN_STATE
        for text in (None, b"not json", b'{"order": ["008-reopen-drafts"]}', b"\xff\xfe"):
            if text is not None:
                state.write_bytes(text)
            assert "■ Train" not in _status(root, capsys, monkeypatch), text
            assert json.loads(_status(root, capsys, monkeypatch, "--json"))["train"] is None, text
        _train(root, TRAIN[:2])
        section = _section(_status(root, capsys, monkeypatch), "Train")
        assert section[3].strip() == "no loop runs it, and nothing in it is left to land", section


    def test_reading_the_train_writes_nothing(tmp_path, capsys, monkeypatch) -> None:
        """524 R8: reading a train, its run lock absent, changes no file in the checkout, its worktrees

### Call 35

Command:
    grep -n "def ready" -A40 plugins/factory/scripts/parking.py | head -70; grep -n "def instructions_naming\|def closes\b\|def closes(\|def open_instructions\|def _sensitive\|def by_refusal\|^BY_VALUES" -A12 plugins/factory/scripts/factory.py | head -90
Exit: 0
Stages: 0 0
Output:
    8484-
    8485-def append_instruction(root: Path, row: dict, refuse=None) -> dict:
    8486-    """Append `row` to the supervisor ledger under `SUPERVISOR_LOCK`, waited for up to
    8487-    `SUPERVISOR_LOCK_WAIT` seconds: a `line` row given the next `S<n>`, and each its `at` when it
    8488-    has none. `refuse(rows)`, read under the lock, may name why not, raised as ValueError, writing
    8489-    nothing. The row as written; OSError when the ledger can't take it."""
    --
    13048:def closes(root: Path, base: str) -> tuple[dict[str, dict], list[dict]]:
    13049-    """Every `Close <name>` on the base branch's first-parent line: the change's own commit (the
    13050-    close's parent) and the `Sdlc-Base:` it recorded, by name; and every `Sdlc-Fixes:` line on
    13051-    them, as the bugs those changes fixed."""
    13052-    log = _git(root, "log", "--first-parent", "--format=%x1e%H%x00%P%x00%B", base) or ""
    13053-    by_name: dict[str, dict] = {}
    13054-    fixed: list[dict] = []
    13055-    for record in log.split("\x1e"):
    13056-        sha, _, rest = record.partition("\x00")
    13057-        parents, _, body = rest.partition("\x00")
    13058-        subject = body.strip().splitlines()[0] if body.strip() else ""
    13059-        if not subject.startswith(CLOSE_PREFIX) or not parents.split():
    13060-            continue

### Call 36

Command:
    grep -n "marshal" tests/test_prompts.py | head -30; ls tests/prompts | grep marshal
Exit: 0
Stages: 0 0
Output:
    412:def _marshal(c: Case, why: str) -> str:
    413:    """596 R4: the marshal's call on this change in a train of three, one of them landed: the
    438:        "marshal": {"plan": "settled", "calls": calls},
    453:    planned = factory._land_task(c.root, c.folder, "marshal", "marshal")
    663:    "marshal-plan": lambda c: _marshal(c, "plan"),
    664:    "marshal-fault": lambda c: _marshal(c, "fault"),
    marshal-fault.txt
    marshal-plan.txt

### Call 37

Command:
    sed -n 405,470p tests/test_prompts.py; cat tests/prompts/marshal-plan.txt
Exit: 0
Output:
    def _land_mend(c: Case, role: str) -> str:
        c.preamble = role == "code"
        problems = ["reviews/land-1/verified.md: C1 answered twice", "reviews/round-1/verified.md: x",
                    "reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. A landing train of 3 live changes is about to stack them, and you plan its order, before anything is stacked or gated (call 1, filed on 008-reopen-drafts). Put first the changes

    The train's order, each change's place in it: 006-landed (landed), 007-keep-tabs (live), 008-reopen-drafts (live), 009-trim-logs (live).

    Each live change, its own size and paths (since what it stacked on, or its merge base before it stacks, outside the change folders), its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
    - 007-keep-tabs: 007 — keep-tabs. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 008-reopen-drafts, 009-trim-logs. Depends on: none. Sensitive: none.
    - 008-reopen-drafts: 008 — Reopen saved drafts. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 007-keep-tabs, 009-trim-logs. Depends on: 007-keep-tabs. Sensitive: none.
    - 009-trim-logs: 009 — trim-logs. Size: +12 -3. Paths: README.md, src/a.py. Overlaps: 007-keep-tabs, 008-reopen-drafts. Depends on: none. Sensitive: none.

    Every earlier call in this train, with its ruling and its outcome: none.

    Every failure the train recorded, with who broke whom (`after` is the change whose patch round was amended most recently before it): none.

    The person's open instructions: I1: land 007 before the others.

    Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line.

### Call 38

Command:
    sed -n 2806,2890p plugins/factory/scripts/train.py; sed -n 2961,3170p plugins/factory/scripts/train.py
Exit: 0
Output:
                        since = waits.setdefault(name, factory._clock())
                        spent = (factory._clock() - since).total_seconds()
                        if reading.get("by") == "autopilot" or spent >= MERGE_WAIT:
                            return end(_wait_stop(name, out))
                        _pause(MERGE_EVERY)
                        last = None  # the same read again, on purpose: GitHub's to change
                    if result["argv"][:2] == ["train", "--eject"]:
                        undo = {"change": name, "undo": out.get("undo")}
                        if out.get("problems"):  # a row the ejection couldn't record (180 R5)
                            undo["problems"] = out["problems"]
                        undos.append(undo)
                        print(f"train: ejected {name} ({reading.get('cause')}): undo with "
                              f"{out.get('undo')}", file=sys.stderr, flush=True)  # fmt: skip


    def _settle_counter(root: Path) -> None:
        """`.sdlc/last-id` conflicted, as it is whenever two locally numbered changes land one after
        the other: never the builder's, it keeps the higher of the two numbers, as `sdlc.py base` does
        on a fast-forward, so no number is handed out twice."""
        if factory.COUNTER not in factory._conflicted(root):

### Call 39

Command:
    grep -n '"land": {' -A20 plugins/factory/scripts/factory.py | head -30; grep -n "by=\|joined\|LANDED" scripts/metrics.py | head -20; grep -n '"lands"' scripts/run_records.py
Exit: 0
Output:
    341-        "serve": None, "url": "http://127.0.0.1:{port}", "pages": ["/"], "paths": [],
    342-        "shoot": None, "widths": [[1280, 800], [390, 844]], "timeout": 60, "fixture": None,
    343-    },
    344-    # Autopilot's table (216), read from the base branch alone by `autopilot.autopilot_config()`.
    345-    "autopilot": {},
    346-    # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
    347-    # heavy step takes its weight from (`step_weight()`). Unset, the usable cores.
    348-    "machine": {"slots": None},
    349-    # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
    350-    # exit code meaning "busy", opt-in with no default; how many minutes a park may last; and how
    351-    # many minutes to wait before asking again when the host names no `SDLC-BUSY-UNTIL`.
    352-    "park": {"exit": None, "deadline": 60, "retry": 5},
    353-    # What an evidence record never holds beyond a credential (354), the base branch's alone
    354-    # (`_evidence()`): regular expressions a host's own content check refuses, each match written
    355-    # as `evidence.REDACTED` (`evidence_redact()`). Unset, only the credential shapes are.
    97:has none. Each is written at the end of the role's `Sdlc-Role` line: `model=` (sorted, `,`-joined,
    230:`Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    2036:LANDED_GATES = ("full", "reused", "rest", "train", "none")
    1477:    "lands": (None, "done"),
    1614:    "lands": ("test", "shipped"),

### Call 40

Command:
    grep -n '\["by"\]\|get("by")' plugins/factory/scripts/*.py scripts/*.py | grep -v "^.*#" | head -40
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/train.py:841:        "under_way": True, "next": None, "change": None, "worktree": None, "by": state["by"],
    plugins/factory/scripts/train.py:948:    if state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:994:            ready_ = factory.landing._land_readiness(tree, folder, state["by"])
    plugins/factory/scripts/train.py:1059:        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1083:        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1218:    if state["by"] not in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:2868:    fill = {"change": name, "by": reading.get("by"), "onto": reading.get("onto"),
    plugins/factory/scripts/train.py:3153:                    if reading.get("by") == "autopilot" or spent >= MERGE_WAIT:
    scripts/closing.py:729:    landed = (tip.get("landed") or {}).get("by") if isinstance(tip.get("landed"), dict) else None
    scripts/metrics.py:2364:    if not isinstance(landed, dict) or landed.get("by") not in ("auto", "person", "autopilot"):
    scripts/retro.py:1664:    by = Counter(((rec.get("landed") or {}).get("by") or "shipped") for rec, _ in found)
    scripts/retro.py:2256:        return ((c["rec"].get("landed") or {}).get("by")) in ("auto", "person", "autopilot")
    scripts/retro.py:2491:    by = landed.get("by") if isinstance(landed, dict) else None
    scripts/retro.py:6444:        found = {f.get("by") or "ship" for f in seen["findings"]}
    scripts/retro.py:6451:            row = rows[f.get("by") or "ship"]
    scripts/retro.py:6471:        if not any(f.get("by") in sdlc.AGENT_ROLES for f in found):
    scripts/run_records.py:2047:    asked = [p for p in read["pending"] if approver_line(p["by"], "blocking", p["text"])]
    scripts/sdlc.py:2352:    return [e for e in entries if e.get("by") in (None, "fresh", *SHIP_PASSES)]
    scripts/sdlc.py:2530:    fresh = [e for e in entries if e.get("by") == "fresh"]
    scripts/sdlc.py:2534:    by_pass = {p: [e for e in entries if e.get("by") == p] for p in SHIP_PASSES}

### Call 41

Command:
    sed -n 225,245p scripts/metrics.py; grep -n "def .*landed\|LANDED_RE\|Sdlc-Landed" scripts/metrics.py | head; grep -n "Sdlc-Landed" docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    from the operating system's accounting, `getrusage(RUSAGE_CHILDREN)`. `Sdlc-Use: <step> runs=<n>
    wall=<s> cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, whole numbers, one line a step in
    `USE_STEPS` order then any other by name, read back as `use: {step: {field: int}}`: `wall` and
    207:A change `/sdlc-factory:land` landed may say on its `Sdlc-Landed` how many paths changed after its
    224:it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    230:`Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    1530:    # Landed by `/sdlc-factory:land` (`Sdlc-Landed` on its commit): one gate stood for ship's and
    2034:# How a landing was gated, `Sdlc-Landed`'s `gate=` (484 R11): the factory's `landing.GATE_KINDS`,
    2359:def landed_unreviewed(summary: dict, tip: dict | None) -> None:
    2360:    """`unreviewed=` from the branch tip's `Sdlc-Landed` set on `summary`'s totals, as a count or
    462:record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    497:the next one in the same train is proposed. Its `Sdlc-Landed:` line still says who approved the
    2580:`Sdlc-Landed: by=`: `person`, `auto`, `autopilot`, `shipped` when its commit has no
    2581:`Sdlc-Landed`, or `unrecorded` when history holds no `Close` for it, never folded together, and
    2875:`Sdlc-Landed`, `auto` (the landing's WAIT approved itself), `person`, `autopilot` (the factory's
    2965:`runs/machine-use.jsonl`, `build/land-accept.md` and `conflicts.md`) and from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in
    3011:how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, a `land_remote`
    3027:the landings `Sdlc-Landed` says were the factory's (`auto`, `person` or `autopilot`), those whose
    3298:time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    3307:`Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to

### Call 42

Command:
    grep -n '"landed"' scripts/metrics.py | head; sed -n 3295,3315p docs/REFERENCE.md
Exit: 0
Output:
    change closed in order by close's
    fast-forward, so the base branch's first-parent line reads as it does for changes landed one at a
    time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    nobody gave is `auto=1` on `Sdlc-Totals`, never a stop, and its ship and close read `auto` on
    `Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
    (`/sdlc-factory:autopilot`, its `[autopilot]` table in `.sdlc/factory.toml`, read from the base
    branch and off until `enabled = true`) is `by=autopilot`, `autopilot=1` on `Sdlc-Totals` beside
    `auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
    an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A
    change landed with paths that changed after its
    last review round (a hand edit after the approver) says how many on the same line,
    `Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    compare, with the paths in the commit's body, never in a trailer. A change whose impact the
    person changed at the landing (`yes, with a change`) says so on the same line,
    `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    before any `unreviewed=`; a landing without them shipped the approver's impact. Its last field
    says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote`
    passed in its place, its attempt `Remote: land_remote`: `gate=` says what ran, never where),
    `reused` (its round gate

### Call 43

Command:
    grep -n "landed\b\|def _landed_fields\|def read_tip\|Sdlc-Landed\|LANDED" scripts/metrics.py scripts/run_records.py | grep -i "def \|re.compile" | head
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 44

Command:
    grep -rn '"Landed"\|Landed:\|"landed":' scripts/metrics.py scripts/sdlc.py scripts/closing.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/metrics.py:230:`Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    scripts/sdlc.py:6008:            said = {"landed": "landed", "ejected": "put back"}[c["state"]]
    scripts/sdlc.py:13314:        out[e["id"]] = {"cites": c, "baseline": base, "landed": hits, "by_name": by_name,
    scripts/sdlc.py:13442:            m = {"cites": cited_code(e), "baseline": None, "landed": [], "by_name": [],

### Call 45

Command:
    uv run --group dev pytest -q tests/test_train.py::test_read_ruling_reads_add_lines_in_every_shape 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_train.py:7627: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_read_ruling_reads_add_lines_in_every_shape
    1 failed in 1.22s

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    s = s.replace('''RULING_CHANGE_RE = re.compile(r"^\\d+(?:-[a-z0-9][a-z0-9-]*)?$")
    ''', '''RULING_CHANGE_RE = re.compile(r"^\\d+(?:-[a-z0-9][a-z0-9-]*)?$")
    # A change the marshal adds to the train (604 R1), beside whatever its ruling is.
    RULING_ADD_RE = re.compile(r"^ADD:\\s*(.*?)\\s*$", re.I)
    ''', 1)
    old = '''    whys = [w.group(1) for w in map(RULING_WHY_RE.match, lines) if w]
        evidence = [_unwrapped(e.group(1)) for e in map(RULING_EVIDENCE_RE.match, lines) if e]
        said = " ".join([kind, ", ".join(changes)]).strip()
        return {"kind": kind, "changes": changes, "said": said, "why": whys[-1] if whys else None,
                "evidence": [e for e in evidence if e]}  # fmt: skip
    '''
    new = '''    whys = [w.group(1) for w in map(RULING_WHY_RE.match, lines) if w]
        evidence = [_unwrapped(e.group(1)) for e in map(RULING_EVIDENCE_RE.match, lines) if e]
        said = " ".join([kind, ", ".join(changes)]).strip()
        adds: list = []
        for found in map(RULING_ADD_RE.match, lines):
            for added in _added(found.group(1)) if found else []:
                if added not in adds:
                    adds.append(added)
        return {"kind": kind, "changes": changes, "said": said, "why": whys[-1] if whys else None,
                "evidence": [e for e in evidence if e], "adds": adds}  # fmt: skip


    def _added(body: str) -> list:
        """What one `ADD:` line's `body` names (604 R1): each change number or folder name, split by
        commas or spaces; or, when any word is neither, the line as `{"unread": <its text>}`."""
        text = _unwrapped(body).rstrip(".").strip()
        names = [c.strip("`*.").lower() for c in re.split(r"[,\\s]+", text) if c.strip("`*.")]
        if names and all(RULING_CHANGE_RE.match(c) for c in names):
            return names
        return [{"unread": text}]
    '''
    assert old in s
    s = s.replace(old, new, 1)
    s = s.replace('''    trailing period, changes split by commas or spaces. None when no such line names an answer
        with the changes it takes: `PUT BACK` and `FAULT` one, `ORDER` one or more, the others none."""''',
    '''    trailing period, changes split by commas or spaces. None when no such line names an answer
        with the changes it takes: `PUT BACK` and `FAULT` one, `ORDER` one or more, the others none.
        `adds` (604 R1) is every change an `ADD:` line outside a fence names, in order and once each,
        read in the same shapes, a line naming anything else kept as `{"unread": <its text>}`."""''', 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_read_ruling_reads_add_lines_in_every_shape tests/test_train.py::test_a_ruling_reads_in_the_shapes_agents_write 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed in 4.98s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_train.py::test_read_ruling_reads_add_lines_in_every_shape 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
            assert got is not None and got["kind"] == "CONTINUE", got
    >       assert got["adds"] == [
    E       assert ['004', '005-...', '009', ...] == ['004', '005-...', '009', ...]
    1 failed in 0.26s

### Call 48

Command:
    git diff --stat; sed -n 393,410p plugins/factory/scripts/train.py; sed -n 1238,1265p plugins/factory/scripts/train.py; sed -n 320,340p plugins/factory/scripts/train.py
Exit: 0
Output:
        return digest.hexdigest()


    def _train_fail(root: Path, folder: Path, why: str) -> None:
        """A landing command's refusal, told to the train that names the change, with its worktree's
        print (`failed_print`, `_worktree_print()`) and whether a rebase was under way
        (`failed_in_rebase`), any earlier retry forgotten (400 R7): its next reading ejects the change
        unless that print has changed since, and the rest of the train goes on (R8)."""
        named = train_names(root, folder)
        if named is None:
            return
        state, mine = named
        mine.update(failed=why, failed_print=_worktree_print(root, folder),
                    failed_in_rebase=factory._rebasing(root), retried=None)  # fmt: skip
        write_train(root, state)


    def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
        """A stack that finished: the change sits on what it was stacking onto."""
        mine["on"], mine["stacking"] = mine["stacking"], None

### Call 49

Command:
    sed -n 3050,3075p tests/test_train.py; grep -n "def cmd_instruct" -A25 plugins/factory/scripts/factory.py | head -40; grep -n "def read_instructions" -A30 scripts/run_records.py | grep -n "names" 
Exit: 0
Stages: 0 0
Output:
    8621-    said, why = _instruction_from(root, words, clarified)
    8622-    if why:
    8623-        return emit({"refusals": [why]}, 1)
    8624-    named = [n.strip() for n in (names or "").split(",") if n.strip()]
    --
    8651:def cmd_instruct_set(root: Path, ident: str, rank: str | None, clear: tuple[str, ...] = ()) -> int:
    8652-    """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
    8653-    <n>` or `--rank none`, the how-to-check words from `INSTRUCTION_CHECK_FILE`, the short name
    8654-    from `INSTRUCTION_NAME_FILE` (494), each part `clear` names (`check`, `name`) as null (539), or
    8655-    any of them, then remove the files it read; the latest `set` row wins per field and nothing
    8656-    earlier is rewritten. Refused, writing nothing, in an agent's session, with nothing to set, a
    8657-    bad rank or a part both cleared and in its file, and, under the ledger's lock, for an id with
    8658-    no line or a closed one."""
    8659-    if why := _agent_refusal("instruct --set"):
    8660-        return emit({"refusals": [why]}, 1)
    8661-    ranked, why = _rank_refusal(rank, clear=True)
    8662-    if why:
    8663-        return emit({"refusals": [why]}, 1)
    4:529-    `words` isn't text or whose `names` or `points` isn't a list of text (442 R13), a `set` row
    25:550-                    for k in ("names", "points"))

### Call 50

Command:
    grep -n "^def _loop" -A10 tests/test_train.py
Exit: 0
Output:
    3032:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    3033-    """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
    3034-    capsys.readouterr()
    3035-    code = factory.train.cmd_train(root, run=True)
    3036-    said = capsys.readouterr()
    3037-    return code, json.loads(said.out), said.err
    3038-
    3039-
    3040-def _committed_step(root: Path, name: str) -> dict:
    3041-    """The `runs/land-step.md` a landed change's own commit holds."""
    3042-    own = _closes(root)[name]

### Call 51

Command:
    sed -n 3583,3680p plugins/factory/scripts/landing.py; sed -n 152,167p plugins/factory/scripts/landing.py
Exit: 0
Output:
        count = factory._git(tree, "rev-list", "--count", f"refs/heads/{base}..HEAD")
        return int(count) if count and count.isdigit() else 0


    def _land_refused(root: Path, folder: Path, out: dict, why: str, plain: str | None = None) -> int:
        """A refusal that stops a landing under way: recorded as its `stop`, then emitted. `plain`
        is what the board shows first when `why` is a tool's raw output: what failed and what to do;
        the raw words are recorded under it, and are the refusal in the output. A train that names
        the change is told (`_train_fail()`), and ejects it; unless git's lock was the cause
        (`GIT_LOCK_RE`), which is no fault of the change's: then `plain` names the lock, and the way
        on is a rerun (268)."""
        locked = bool(GIT_LOCK_RE.search(why))
        plain = LOCK_PLAIN if locked else plain
        factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
        if not locked:
            factory.train._train_fail(root, folder, plain or why)
        return factory.emit({**out, "state": "refused", "refusals": [why]}, 1)


    def forged_records(root: Path, folder: Path) -> list[str]:

### Call 52

Command:
    sed -n 8495,8530p tests/test_train.py; grep -n "^SAYS_FAIL\|^def _saying_more\|^def _keeping_all\|^SCRIPT\|^sdlc = \|^factory = \|^INBOX\|^REVIEWED" tests/test_train.py
Exit: 0
Output:
        other.mkdir()
        root, trees = _three(other, check="true")
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(trees[1].name)
        marshal = _ruling()
        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                               marshal=marshal)  # fmt: skip
        assert [r["why"] for r in marshal.seen] == ["plan"], "no call on a kept line"
        assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [
            (trees[1].name, "review")
        ]
        assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]
    47:sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
    48:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    51:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    79:INBOX = ".sdlc/work/inbox.md"
    3028:SCRIPT = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    6998:def _saying_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    7301:SAYS_FAIL = 'if test -f bad.txt; then echo "FAIL bad.txt"; exit 1; fi'
    7326:def _keeping_all(folder: Path, k: int, reviews: dict) -> None:

### Call 53

Command:
    tail -c 200 tests/test_train.py | od -c | tail -3; grep -n "RUN_STEPS = {" -A12 plugins/factory/scripts/train.py | head -14
Exit: 0
Stages: 0 0
Output:
    0000260    b   u   i   l   d   /   p   a   t   c   h   -   *   .   a   s
    0000300    k   .   m   d   "   )   ]  \n
    0000310
    2649:RUN_STEPS = {
    2650-    "commit": (("land", "{change}", "--by", "{by}"),),
    2651-    "stack": (("resolve", "{change}", "--onto", "{onto}"),),
    2652-    "resolve": (
    2653-        ("agent", "{change}", "--task", "train-resolve"), ("resolve", "{change}", "--continue"),
    2654-    ),
    2655-    "gate": (("gate", "{change}", "--land"),),
    2656-    "build": (("gate", "{change}", "--land", "--build"),),
    2657-    "eject": (("train", "--eject", "{change}"),),
    2658-    "accept": (("accept", "{change}"),),
    2659-    "checks": (("agent", "{change}", "--task", "land-checks"),),
    2660-    "review": (("agent", "{change}", "--task", "land-review", "--role", "{role}"),),
    2661-    "arbitrate": (("agent", "{change}", "--task", "land-arbitrate"),),

### Call 54

Command:
    cat >> tests/test_train.py <<'EOF'


    # ---------------------------------------------------------------- 604: the marshal adds a change


    def _adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
        """A marshal's reply that takes `ruling` and adds each of `idents`."""
        return ruling + "".join(f"ADD: {i}\n" for i in idents)


    def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
        """A train of two begun `by`, with the base branch's `config` appended to its own first,
        then a third change, 003, become ready since: the root, the three worktrees, their names."""
        root, trees = _three(tmp_path, check="true", n=2)
        if config:
            path = root / ".sdlc" / "config.toml"
            path.write_text(path.read_text(encoding="utf-8") + config, encoding="utf-8")
            _git(root, "commit", "-qam", "the base's config")
        _begin(root, capsys, by)
        trees.append(_ready(root, "cc", {"cc.txt": "cc\n"}))
        return root, trees, [t.name for t in trees]


    def _adds(readings: list[dict]) -> list[dict]:
        """Every addition the readings settled, as `{change, outcome}`."""
        return [a for r in readings for m in r.get("marshal") or [] for a in m.get("adds") or []]


    def _landed_line(root: Path, name: str) -> str:
        """The `Sdlc-Landed:` line of change `name`'s own commit on the base branch."""
        body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
        return next(ln for ln in body.splitlines() if ln.startswith("Sdlc-Landed:"))


    @needs_uv
    def test_the_marshal_adds_a_change_that_became_ready(tmp_path, capsys, monkeypatch) -> None:
        """604 R9, R11, R12: a person's train of two, a third change ready since it began, and the
        plan's `ADD: 003`: 003 joins on top, the next reading names its `commit` `by: auto`, 001 and
        002 never stack again, the tip is gated with 003 on it, all three land in order, 001's and
        002's commits say `by=person` and 003's `by=auto joined=mid-train`; the checked record, the
        reading's `adds` and the loop's exit JSON say it joined."""
        root, trees, names = _of_two(tmp_path, capsys)
        marshal = _ruling(plan=_adding("003"))
        readings = drive_train(factory, root, capsys, marshal=marshal,
                               until=lambda r: (r["next"], r["change"]) == ("commit", names[2]))  # fmt: skip
        settled = next(r for r in readings if r["marshal"])
        assert settled["marshal"][0]["adds"] == [{"change": names[2], "outcome": "joined"}], settled
        assert settled["order"] == names, settled
        commit = readings[-1]
        assert commit["by"] == "auto", commit
        groups, stopped = factory.train._run_plan(root, commit)
        assert stopped is None and groups == [[(["land", names[2], "--by", "auto"], trees[2])]]
        mine = factory.read_train(root)["changes"][names[2]]
        assert (mine["by"], mine["joined"]) == ("auto", {"call": 1, "on": names[0]}), mine
        assert "ADD: 003: joined\n" in _checked(root, names[0], 1)
        fake_claude(tmp_path, monkeypatch)
        code, out, err = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == names and out["joined"] == [names[2]] and out["next"] == [], out
        steps = [r["next"] + " " + (r["change"] or "") for r in readings] + [
            ln.removeprefix("train: ") for ln in err.splitlines() if ln.startswith("train: ")
        ]
        for name in names[:2]:
            assert steps.count(f"stack {name}") <= 1, (name, steps)
        assert f"gate {names[2]}" in steps, steps
        assert [_landed_line(root, n).split()[1] for n in names[:2]] == ["by=person", "by=person"]
        assert _landed_line(root, names[2]).startswith("Sdlc-Landed: by=auto joined=mid-train"), (
            _landed_line(root, names[2])
        )


    @needs_uv
    def test_an_addition_outside_the_newly_ready_is_refused(tmp_path, capsys, monkeypatch) -> None:
        """604 R2: an addition is refused, each with its own reason, when it names a change the
        person's batch left out at begin, one in the train already (ejected earlier), one committed to
        land outside the train, one an open instruction names, or one not ready; the train lands its
        batch unchanged."""
        root = _repo(tmp_path, "true")
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc", "dd")]
        _begin(root, capsys, "person", "001", "002", "003")
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"][trees[2].name]["ejected"] = "its gate is red"
        state["ejections"].append({"change": trees[2].name, "reason": "its gate is red",
                                   "cause": "gate", "first": False})  # fmt: skip
        path.write_text(json.dumps(state), encoding="utf-8")
        landed = _ready(root, "ee", {"ee.txt": "ee\n"})
        assert _run(capsys, factory.landing.cmd_land, landed, "005", "auto")[0] == 0
        held = _ready(root, "ff", {"ff.txt": "ff\n"})
        monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
        (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)
        (root / factory.INSTRUCTION_FILE).write_text("hold 006 until Monday\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_instruct, root, "006", None)
        assert code == 0, out
        assert sdlc.cmd_new(root, "gg", 1, None, worktree=True) == 0
        marshal = _ruling(plan=_adding("004, 003", "005", "006", "007"))
        readings = drive_train(factory, root, capsys, marshal=marshal)
        names = [t.name for t in trees]
        assert _adds(readings) == [
            {"change": names[3], "outcome": f"refused: {names[3]} was ready when the train began, "
                                            "and the person's yes left it out"},
            {"change": names[2], "outcome": f"refused: {names[2]} is in this train already (ejected)"},
            {"change": landed.name, "outcome": f"refused: {landed.name} was committed to land "
                                               "outside this train"},
            {"change": held.name, "outcome": f"refused: an open instruction names {held.name} "
                                             f"({out['id']})"},
            {"change": "007", "outcome": "refused: 007 isn't ready to land"},
        ]  # fmt: skip
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == names[:2], last
        assert all(r["order"] == names[:3] for r in readings), "the order never grew"


    @needs_uv
    def test_an_addition_with_a_signal_is_proposed_for_the_next_landing(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """604 R3, R12: a change that became ready and touches a sensitive path is never added: it is
        proposed for the next landing with its signal, in the call's checked record, the loop's
        progress line and its exit JSON's `next`, and nothing is written in its folder; the train
        lands its batch."""
        root, trees, names = _of_two(tmp_path, capsys, config='\n[review]\nsensitive = ["cc.txt"]\n')
        fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": _adding("003")}})
        code, out, err = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == names[:2] and out["joined"] == [], out
        why = "touches sensitive paths: cc.txt"
        assert out["next"] == [{"change": names[2], "why": why}], out
        said = f"proposed for the next landing: {why}"
        assert out["marshal"][0]["adds"] == [{"change": names[2], "outcome": said}], out
        assert f"train: ADD {names[2]}: {said}" in err, err
        assert f"ADD: 003: {said}\n" in _checked(root, names[0], 1)
        assert not (_folder(trees[2]) / "runs" / "land-step.md").exists()


    @needs_uv
    def test_with_land_auto_off_nothing_joins(tmp_path, capsys) -> None:
        """604 R4: with `[land] auto` off on the base branch, every addition is proposed for the next
        landing, its reason the `auto_off` signal, and the train's order never grows."""
        root, trees, names = _of_two(tmp_path, capsys)
        (root / ".sdlc" / "factory.toml").write_text("[land]\nauto = false\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "auto off")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
        assert _adds(readings) == [{
            "change": names[2],
            "outcome": "proposed for the next landing: land.auto is off on the base branch",
        }]  # fmt: skip
        assert all(names[2] not in r["order"] for r in readings), "the order never grew"
        assert readings[-1]["landed"] == names[:2], readings[-1]


    @needs_uv
    def test_an_addition_whose_dependency_is_still_open_is_refused(tmp_path, capsys) -> None:
        """604 R5: an addition whose `depends_on:` names a change neither in this train nor closed on
        the base branch is refused, naming it; one depending on a live change of the train joins."""
        root, trees, names = _of_two(tmp_path, capsys)
        assert sdlc.cmd_new(root, "dd", 1, None, worktree=True) == 0
        _depends(trees[2], "004")
        after = _ready(root, "ee", {"ee.txt": "ee\n"})
        _depends(after, "001")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003", "005")))
        assert _adds(readings) == [
            {"change": names[2], "outcome": f"refused: {names[2]} depends on 004, which is neither in "
                                            "this train nor closed on main"},
            {"change": after.name, "outcome": "joined"},
        ]  # fmt: skip
        assert readings[-1]["landed"] == [*names[:2], after.name], readings[-1]


    @needs_uv
    def test_an_addition_past_the_batch_limit_is_refused(tmp_path, capsys) -> None:
        """604 R6: with `[land] batch = 2` and a train of two, an addition is refused, past the
        limit."""
        root, trees, names = _of_two(tmp_path, capsys)
        (root / ".sdlc" / "factory.toml").write_text("[land]\nbatch = 2\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a batch of two")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
        assert _adds(readings) == [{"change": names[2], "outcome": "refused: past [land] batch = 2"}]
        assert readings[-1]["landed"] == names[:2], readings[-1]


    @needs_uv
    def test_autopilots_train_takes_no_addition(tmp_path, capsys, monkeypatch) -> None:
        """604 R7: a train begun `--by autopilot` refuses every addition, and lands its batch."""
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        root, trees, names = _of_two(tmp_path, capsys, by="autopilot")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
        assert _adds(readings) == [
            {"change": names[2], "outcome": "refused: autopilot's train takes no addition"}
        ]
        assert readings[-1]["landed"] == names[:2], readings[-1]


    @needs_uv
    def test_a_stop_takes_no_addition(tmp_path, capsys) -> None:
        """604 R8: a call that ends in a stop takes none of its additions: a `STOP` ruling the train
        acts on, and a reply the records ledger doesn't vouch for."""
        made: list[Path] = []

        def marshal(reading: dict) -> str:
            if reading["why"] == "round" and not made:
                made.append(_ready(Path(reading["worktree"]).parents[2], "dd", {"dd.txt": "dd\n"}))
            return _adding("004", ruling="RULING: STOP\nWHY: the person's call\n")

        root, trees, readings = _round_called(tmp_path, capsys, _ruling(round=marshal))
        at, after = _after_round_call(readings)
        assert after["next"] == "stop" and after["marshal"][0]["outcome"] == "acted", after
        assert "adds" not in after["marshal"][0] and made[0].name not in after["order"], after

        other = tmp_path / "unvouched"
        other.mkdir()
        root, trees, names = _of_two(other, capsys)
        reading = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")[-1]
        (_folder(trees[0]) / reading["reply"]).write_text(_adding("003"), encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert out["next"] == "stop" and "adds" not in out["marshal"][0], out
        assert names[2] not in factory.read_train(root)["order"]


    @needs_uv
    def test_an_addition_rides_on_a_fault_call(tmp_path, capsys) -> None:
        """604 R8, R9: at a red tip's `fault` call, a `FAULT 002` and an `ADD:` of a change that
        became ready while the train ran are both acted on: 002's patch round opens with no bisect,
        and the newcomer joins on top, committed `by=auto` and landed after the batch."""
        root, trees = _red_saying(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "person")
        made: list[Path] = []

        def fault(reading: dict) -> str:
            if not made:
                made.append(_ready(root, "dd", {"dd.txt": "dd\n"}))
            return _adding(made[0].name.split("-")[0], ruling=FAULT_BB)

        marshal = _ruling(fault=fault)
        readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal)
        at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
        said = readings[at + 1]["marshal"][0]
        assert said["outcome"] == "acted" and said["adds"] == [
            {"change": made[0].name, "outcome": "joined"}
        ], said
        assert (readings[at + 1]["next"], readings[at + 1]["change"]) == ("patch", names[1])
        assert not _bisect_gates(readings, at + 1), "no bisect"
        assert readings[-1]["landed"] == [*names, made[0].name], readings[-1]
        assert _landed_line(root, made[0].name).startswith("Sdlc-Landed: by=auto joined=mid-train")


    @needs_uv
    def test_a_joined_change_refused_at_its_commit_leaves_the_train(tmp_path, capsys) -> None:
        """604 R10: a change that joined clear, then touched a sensitive path before its commit, is
        refused by its `land --by auto` readiness check: the reading takes it out of the train, with
        nothing of it committed, records it as proposed for the next landing with the refusal as the
        reason, and the train lands its batch, never ejecting it."""
        root, trees, names = _of_two(tmp_path, capsys, config='\n[review]\nsensitive = ["dd.txt"]\n')
        head = _git(trees[2], "rev-parse", "HEAD")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")),
                               until=lambda r: bool(r["marshal"]))  # fmt: skip
        assert _adds(readings) == [{"change": names[2], "outcome": "joined"}]
        (trees[2] / "dd.txt").write_text("dd\n", encoding="utf-8")
        rest = drive_train(factory, root, capsys)
        assert not any(r["next"] == "eject" for r in rest), "never ejected"
        left = next(r for r in rest if names[2] not in r["order"])
        [proposed] = left["next_landing"]
        assert proposed["change"] == names[2], proposed
        assert proposed["why"].startswith("the gate is the person's: touches sensitive paths: dd.txt")
        assert rest[-1]["landed"] == names[:2] and rest[-1]["next"] == "done", rest[-1]
        assert _git(trees[2], "rev-parse", "HEAD") == head, "nothing of it committed"
    EOF
    uv run --group dev ruff check tests/test_train.py 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    8569 |     settled = next(r for r in readings if r["marshal"])
    8570 |     assert settled["marshal"][0]["adds"] == [{"change": names[2], "outcome": "joined"}], settled
         |

    Found 1 error.

### Call 55

Command:
    uv run --group dev ruff check tests/test_train.py 2>&1 | head -8
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (105 > 100)
        --> tests/test_train.py:8568:101
         |
    8566 |     marshal = _ruling(plan=_adding("003"))
    8567 |     readings = drive_train(factory, root, capsys, marshal=marshal,
    8568 |                            until=lambda r: (r["next"], r["change"]) == ("commit", names[2]))  # fmt: skip
         |                                                                                                     ^^^^^
    8569 |     settled = next(r for r in readings if r["marshal"])

### Call 56

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest -q -n 4 tests/test_train.py -k "addition or joined or adds_a_change or stop_takes or auto_off or rides_on" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    SDLC_CPUS=1
    FAILED tests/test_train.py::test_the_marshal_adds_a_change_that_became_ready
    FAILED tests/test_train.py::test_autopilots_train_takes_no_addition - assert ...
    FAILED tests/test_train.py::test_an_addition_whose_dependency_is_still_open_is_refused
    FAILED tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing
    FAILED tests/test_train.py::test_an_addition_outside_the_newly_ready_is_refused
    FAILED tests/test_train.py::test_an_addition_past_the_batch_limit_is_refused
    FAILED tests/test_train.py::test_a_stop_takes_no_addition - AttributeError: '...
    FAILED tests/test_train.py::test_with_land_auto_off_nothing_joins - Assertion...
    FAILED tests/test_train.py::test_a_joined_change_refused_at_its_commit_leaves_the_train
    FAILED tests/test_train.py::test_an_addition_rides_on_a_fault_call - Attribut...
    10 failed in 13.41s

### Call 57

Command:
    grep -n "if reading\[\"why\"\] == \"round\" and not made\|_ruling(round=marshal)\|    def fault(reading: dict) -> str:\|marshal = _ruling(fault=fault)" tests/test_train.py
Exit: 0
Output:
    8727:        if reading["why"] == "round" and not made:
    8731:    root, trees, readings = _round_called(tmp_path, capsys, _ruling(round=marshal))
    8756:    def fault(reading: dict) -> str:
    8761:    marshal = _ruling(fault=fault)

### Call 58

Command:
    grep -n "    def done(step: str" -A12 plugins/factory/scripts/train.py
Exit: 0
Output:
    855:    def done(step: str, name: str | None = None, **more) -> int:
    856-        tree = trees.get(name) if name else None
    857-        if name and step not in ("eject", "stop"):
    858-            _train_waits(state, trees, name)
    859-        out.update(next=step, change=name, worktree=str(tree) if tree else None, **more)
    860-        out["changes"] = {
    861-            n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
    862-            for n, c in state["changes"].items()
    863-        }
    864-        write_train(main, None if step == "done" else state)
    865-        return factory.emit(out)
    866-
    867-    def stopping(why: str) -> int:

### Call 59

Command:
    uv run --group dev pytest -q tests/test_train.py -k "addition or adds_a_change or stop_takes or auto_off or rides_on or refused_at_its_commit" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'joined'
    tests/test_train.py:8582: KeyError
    E       KeyError: 'joined'
    tests/test_train.py:8649: KeyError
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1573/test_a_stop_takes_no_addition0/unvouched/host/.claude/worktrees/001-aa/.sdlc/work/001-
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    E       AssertionError: assert ('commit', '004-dd') == ('patch', '002-bb')
    tests/test_train.py:8771: AssertionError
    FAILED tests/test_train.py::test_the_marshal_adds_a_change_that_became_ready
    FAILED tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing
    FAILED tests/test_train.py::test_a_stop_takes_no_addition - FileNotFoundError...
    FAILED tests/test_train.py::test_an_addition_rides_on_a_fault_call - Assertio...
    4 failed, 6 passed, 434 deselected in 52.63s

### Call 60

Command:
    grep -n '    """The loop.s exit JSON: the train as it now stands' -A6 plugins/factory/scripts/train.py; grep -n 'for said in reading.get("marshal") or \[\]:' -A5 plugins/factory/scripts/train.py
Exit: 0
Output:
    3126:    """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
    3127-    `register_moves`, `gates`,
    3128-    `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
    3129-    made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
    3130-    `deploys`, each close's deploy as it reported it (448 R13), `gates_reused`, each round gate a
    3131-    reading said a landing gate stood on (484 R6), `proposed`, each change waiting on its pull
    3132-    request with its `number` and `url` (555), `marshal`, each call to the marshal a reading of
    3249:        for said in reading.get("marshal") or []:
    3250-            ruled.append(said)
    3251-            print(f"train: marshal call {said['call']} ({said['why']}) on {said['change']}: "
    3252-                  f"{said['ruling'] or 'no ruling'}, {said['outcome']}", file=sys.stderr,
    3253-                  flush=True)  # fmt: skip
    3254-        if nxt == "done":

### Call 61

Command:
    uv run --group dev pytest -q tests/test_train.py -k "addition or adds_a_change or stop_takes or auto_off or rides_on or refused_at_its_commit" 2>&1 | grep -E "^E  |^(FAILED|ERROR)|passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Sdlc-Landed: by=auto gate=full
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x100602ab0>('Sdlc-Landed: by=auto joined=mid-train')
    E        +    where <built-in method startswith of str object at 0x100602ab0> = 'Sdlc-Landed: by=auto gate=full'.startswith
    E        +      where 'Sdlc-Landed: by=auto gate=full' = _landed_line(PosixPath('<tmp>/pytest-of-<user>/pytest-1581/test_the_marshal_adds_a_change0/host'), '003-cc')
    tests/test_train.py:8590: AssertionError
    E       AssertionError: patched with no bisect
    E       assert (7 < 12 and not [{'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr...78136t8cr0000gn/T/pytest-of-<term>/pytest-1581/test_an_addition_rides_on_a_fa0/host/.
    E        +  where [{'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr...78136t8cr0000gn/T/pytest-of-<term>/pytest-1581/test_an_addition_rides_on_a_fa0/host/.claude/worktr
    tests/test_train.py:8776: AssertionError
    FAILED tests/test_train.py::test_the_marshal_adds_a_change_that_became_ready
    FAILED tests/test_train.py::test_an_addition_rides_on_a_fault_call - Assertio...
    2 failed, 8 passed, 434 deselected in 52.99s

### Call 62

Command:
    grep -n "^def _train_gate" -A40 plugins/factory/scripts/train.py; grep -n "^def _named_gate" -A80 plugins/factory/scripts/train.py
Exit: 0
Output:
    1421-    if marshal_on(state) and m >= 2 and tip_red is not None:
    1422-        # 596 R24: before any bisect, the marshal may lay the red on a change, on quoted
    1423-        # evidence; once, and never again on a red still holding a line an accepted fault quoted.
    1424-        key = f"gate {_red_said(tip_red)}"
    1425-        call = _call_for(state, key)
    1426-        if _settled(call, "FAULT") and call["fault"] in live:
    1427-            fault = call["fault"]
    1428-            reason = (f"the gate failed at the tip (exit {tip_red['exit']}), in {tip_red['file']}, "
    1429-                      f"and the marshal laid it on {fault}: {call.get('reason')}")  # fmt: skip
    1430-            return {"next": "eject", "change": fault, "reason": reason,
    1431-                    "prefix": live.index(fault) + 1, "red": tip_red}  # fmt: skip
    1432-        if call is None and not _fault_said(state, trees, tip_red):
    1433-            red_at = {"file": tip_red["file"], "attempt": tip_red["attempt"]}
    1434-            return {"next": "marshal", "change": live[-1], "failure": key, "red": red_at}
    1435-    p = (green + red) // 2
    1436-    return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}
    1437-
    1438-
    1439-def build_due(tree: Path, base: str) -> bool:
    1440-    """Whether the change in `tree` calls for the base branch's `[commands] build` (185 R12), as

### Call 63

Command:
    grep -n "^def _tip_red" -A16 plugins/factory/scripts/train.py
Exit: 0
Output:
    1728:def _tip_red(state: dict) -> dict | None:
    1729-    """The train tip's red (564 R7): the newest gate entry on the tip change's stacked commit that
    1730-    isn't a bisect, when it is a FAIL; else None."""
    1731-    live = train_live(state)
    1732-    if not live:
    1733-        return None
    1734-    tip = live[-1]
    1735-    stacked = state["changes"][tip].get("stacked")
    1736-    mine = [
    1737-        g
    1738-        for g in state["gates"]
    1739-        if g["change"] == tip and g["commit"] == stacked and g.get("scope") != "bisect"
    1740-    ]
    1741-    return mine[-1] if stacked and mine and mine[-1]["verdict"] != "PASS" else None
    1742-
    1743-
    1744-def _red_said(red: dict) -> str:

### Call 64

Command:
    grep -n "^def bisect_for" -A25 plugins/factory/scripts/train.py; grep -n "_tip_red(" plugins/factory/scripts/*.py
Exit: 0
Output:
    1761-    if red is None or not where:
    1762-        return None
    1763-    tip = Path(where)
    1764-    record = (tip / factory.work_rel(tip) / red["file"]).absolute()
    1765-    if not record.is_file():
    1766-        return None
    1767-    command = factory._base_command(tree, state["base"], "bisect_check")
    1768-    if command is None:
    1769-        return None
    1770-    told = (str(record), str(red["attempt"]))
    1771-    return command, dict(zip(factory.BISECT_ENV, told, strict=True)), _red_said(red)
    1772-
    1773-
    1774-def leak_lines(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/train.py:1076:            failure = f"gate {_red_said(_tip_red(state) or gate['red'])}"
    plugins/factory/scripts/train.py:1367:    its `bisects` names the tip's red as it is now (`_tip_red()`): it never settles a tip, and a
    plugins/factory/scripts/train.py:1379:    tip_red = _tip_red(state)
    plugins/factory/scripts/train.py:1728:def _tip_red(state: dict) -> dict | None:
    plugins/factory/scripts/train.py:1755:    red (`_tip_red()`), and its record is still there; None otherwise, which runs `check`."""
    plugins/factory/scripts/train.py:1759:    red = _tip_red(state)

### Call 65

Command:
    uv run --group dev pytest -q tests/test_train.py -k "addition or adds_a_change or stop_takes or auto_off or rides_on or refused_at_its_commit" 2>&1 | grep -E "^E  |^(FAILED|ERROR)|passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    10 passed, 434 deselected in 52.01s

### Call 66

Command:
    sed -n 1455,1470p tests/test_land.py; grep -n "def _entry\|^ONE_ASKED\|^ONE_SHORT" tests/test_land.py
Exit: 0
Output:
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
    1444:def _entry(name: str, **parts) -> dict:
    1449:ONE_ASKED = (
    1462:ONE_SHORT = (

### Call 67

Command:
    uv run --group dev pytest -q tests/test_land.py -k "names_the_marshal or joined_mid_train" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E           TypeError: land_question() got an unexpected keyword argument 'joins'
    1 failed, 1 passed, 342 deselected in 0.85s

### Call 68

Command:
    uv run --group dev pytest -q tests/test_land.py -k "names_the_marshal or joined_mid_train" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 342 deselected in 0.12s

### Call 69

Command:
    sed -i '' 's/^from train_driver import _run, drive_train$/from train_driver import _run, drive_train, file_ruling/' tests/test_train_lifecycle.py 2>/dev/null; grep -n "^from train_driver" tests/test_train_lifecycle.py
Exit: 0
Output:
    34:from train_driver import _run, drive_train, file_ruling
    [This command modified 1 file you've previously read: tests/test_train_lifecycle.py. Call Read before editing.]

### Call 70

Command:
    git status --short | grep -v "^ M" ; uv run --group dev pytest -q tests/test_train_lifecycle.py -k "a_changes_declared_moves" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    ?? .sdlc/work/604-marshal-adds-ready-changes/
    E       AssertionError: ["train moves None to live, which the table doesn't declare", "train moves live to None, which the table doesn't declare"]
    E       assert not ["train moves None to live, which the table doesn't declare", "train moves live to None, which the table doesn't declare"]
    1 failed, 42 deselected in 7.23s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['landing._land_commit reads the state: list it', 'train._gating reads the state: list it', 'train._join_refusal reads...te: list it', 'train._named_gate is listed and reads it no more', 'train._tip_red is listed and
    E       assert not ['landing._land_commit reads the state: list it', 'train._gating reads the state: list it', 'train._join_refusal reads...te: list it', 'train._named_gate is listed and reads it no more', 'train._tip_red is listed and read
    1 failed, 42 passed in 21.30s

### Call 72

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k no_reader_of_either 2>&1 | grep -E "^E  " | head -3 | cut -c1-2000; sed -n 835,960p tests/test_train_lifecycle.py | grep -n "READERS\|_named_gate\|_tip_red\|def \|train_live" | head -40
Exit: 0
Stages: 0 0 0
Output:
    E       AssertionError: ['landing._land_commit reads the state: list it', 'train._gating reads the state: list it', 'train._join_refusal reads...te: list it', 'train._named_gate is listed and reads it no more', 'train._tip_red is listed and
    E       assert not ['landing._land_commit reads the state: list it', 'train._gating reads the state: list it', 'train._join_refusal reads...te: list it', 'train._named_gate is listed and reads it no more', 'train._tip_red is listed and read
    5:    "read_train", "train_live", "train_names", "train_running", "train_run_held", "_train_order",
    11:def _reads(module: str, fn: ast.AST) -> bool:
    23:    [(TRAIN, TRAIN_READERS), (MEMBER, MEMBER_READERS)],
    26:def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
    32:def _asking(stood: Path, where: Path, capsys, state: str | None, stand: Callable) -> Callable:
    35:    def answer(ask):
    45:def test_every_reader_of_a_changes_state_says_what_its_cell_does(
    50:    wrong = lifecycles.wrong_cells(MEMBER_READERS, state, answer)
    55:def test_every_reader_of_the_trains_state_says_what_its_cell_does(
    61:    wrong = lifecycles.wrong_cells(TRAIN_READERS, state, answer)
    66:def test_no_reader_of_either_state_is_left_out() -> None:
    70:        "def asked(root):\n    return factory.read_train(root)\n"
    71:        "def carded(card):\n    return card.get('loop_idle')\n"
    72:        "def taken(state):\n    return state['ejected']\n"
    73:        "def other(state):\n    return state['order']\n"
    80:        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES

### Call 73

Command:
    sed -n 830,935p tests/test_train_lifecycle.py; grep -n "^PASSES_ON\|^SCHEDULES\|_tip_red\|_named_gate\|bisect_for" tests/test_train_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\n    return factory.read_train(root)\n"
            "def carded(card):\n    return card.get('loop_idle')\n"
            "def taken(state):\n    return state['ejected']\n"
            "def other(state):\n    return state['order']\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left
    792:PASSES_ON = {
    810:SCHEDULES = {
    813:    "train._named_gate": "the prefix of live changes to gate, and the one at fault",
    814:    "train._tip_red": "the live tip's newest red that isn't a bisect, which a bisect is told",
    815:    "train.bisect_for": "what a live prefix below a red tip runs in `check`'s place",

### Call 74

Command:
    uv run --group dev python - <<'EOF' 2>&1 | tail -20
    import sys; sys.path.insert(0, "tests")
    import test_train_lifecycle as t, lifecycles
    left = lifecycles.unlisted(lifecycles.found_in_scripts(t._reads), t.TRAIN_READERS, t.MEMBER_READERS, t.PASSES_ON, t.SCHEDULES)
    print("\n".join(left))
    EOF
    sed -n 788,830p tests/test_train_lifecycle.py
Exit: 0
Output:
        "train._train_reading": "names the next step, over the live changes in order",
        "train._train_gate": "whether the tip's gate is reused, or named",
        "train._named_gate": "the prefix of live changes to gate, and the one at fault",
        "train._tip_red": "the live tip's newest red that isn't a bisect, which a bisect is told",
        "train.bisect_for": "what a live prefix below a red tip runs in `check`'s place",
        "train._train_build": "whether the live changes' tip is built",
        "train._reusable_build": "the earlier build the live changes' tip may stand on",
        "train.reusable_gate": "the round gate the tip may stand on, no live change calling a build",
        "train._read_gates": "copies the live changes' gate records into the train",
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

### Call 75

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    43 passed in 20.20s

### Call 76

Command:
    uv run --group dev pytest -q tests/test_status.py::test_status_names_a_joined_change_and_the_next_landing tests/test_train_lifecycle.py::test_train_members_never_raises_on_a_garbled_entry 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['■ Train: 2', '    1. 008-reopen-drafts  at gate', '    2. 004-dd  at wait: stack on 008-reopen-drafts', '    no loop runs it: /sdlc-factory:land 008']
    E       assert '2. 004-dd  a...reopen-drafts' == '2. 004-dd  a...ed mid-train)'
    E
    E         Skipping 35 identical leading characters in diff, use -v to show
    E         - open-drafts (joined mid-train)
    E         + open-drafts
            # 604 R13: the train's `next` read the same way, an entry that doesn't read passed over.
    E       AttributeError: module 'factory_run_records' has no attribute 'train_next'. Did you mean: 'train_state'?
    2 failed in 0.35s

### Call 77

Command:
    uv run --group dev pytest -q tests/test_status.py tests/test_train_lifecycle.py::test_train_members_never_raises_on_a_garbled_entry tests/test_train_lifecycle.py::test_train_members_reads_as_read_train 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    30 passed in 5.23s

### Call 78

Command:
    cat >> tests/test_train.py <<'EOF'


    @needs_uv
    def test_the_marshal_prompt_lists_the_changes_that_may_join(tmp_path, capsys) -> None:
        """604 R15: the marshal's prompt lists, as a live change's line, each change that became ready
        since the train began and may join (here 004: not 003, which the person left out at begin),
        and its plan part says an `ADD:` line may follow the ruling; with none it says `none` and why,
        a train autopilot began or one begun before 604 saying so."""
        root = _repo(tmp_path, "true")
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc")]
        _begin(root, capsys, "person", "001", "002")
        folder = _folder(trees[0])
        reading = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")[-1]
        assert reading["why"] == "plan", reading
        prompt, _ = factory.train.marshal_prompt(root, folder)
        assert "ADD: <change>" in prompt, prompt
        assert "may join: none: no change has become ready since the train began." in prompt, prompt
        later = _ready(root, "dd", {"dd.txt": "dd\n", "aa.txt": "dd's aa\n"})
        _depends(later, "001")
        prompt, _ = factory.train.marshal_prompt(root, folder)
        title = next(ln[2:] for ln in (_folder(later) / "intent.md").read_text("utf-8").splitlines()
                     if ln.startswith("# "))  # fmt: skip
        assert (
            f"- {later.name}: {title}. Paths: aa.txt, dd.txt. Overlaps: {trees[0].name}. "
            f"Depends on: 001. Sensitive: none." in prompt
        ), prompt
        assert f"- {trees[2].name}:" not in prompt, "left out at begin: never offered"
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state.pop("ready_at_begin")
        path.write_text(json.dumps(state), encoding="utf-8")
        prompt, _ = factory.train.marshal_prompt(root, folder)
        assert f"may join: none: {factory.train.NO_ADDITION_BEFORE}." in prompt, prompt
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_prompt_lists_the_changes_that_may_join 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Change folder: .claude/worktrees/001-aa/.sdlc/work/001-aa. Worktree: <tmp>/pytest-of-<user>/pytest-1616/test_the_marshal_prompt_lists_0/host. A landing train of 2
    E
    E         The train's order, each change's place in it: 001-aa (live), 002-bb (live).
    E
    E         Each live change, its own size and paths (since what it stacked on, or its merge base before it stacks, outside the change folders), its overlaps, its dependencies among the live changes and its paths on the base branch's sensitiv

### Call 79

Command:
    grep -n 'may join: none' tests/test_train.py
Exit: 0
Output:
    8817:    assert "may join: none: no change has become ready since the train began." in prompt, prompt
    8833:    assert f"may join: none: {factory.train.NO_ADDITION_BEFORE}." in prompt, prompt

### Call 80

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_prompt_lists_the_changes_that_may_join 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           ValueError: prompts/marshal.md, part records: names ${candidates}, which the script doesn't fill
    1 failed in 1.44s

### Call 81

Command:
    grep -n "doesn't fill" plugins/factory/scripts/factory.py | head -3; grep -n '"instructions"' plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    9192:    `$`, or a placeholder the script doesn't fill or a fill the part doesn't name
    9224:            return f"{shown}, part {key}: names {shown_names}, which the script doesn't fill"
    2716:    out["instructions"] = []
    2740:    out["instructions"] = instructions_naming(lines, folder.name)
    8764:    return emit({"instructions": lines, "problems": problems})
    14114:    out["instructions"] = instructions_naming(lines, None, [seed])

### Call 82

Command:
    sed -n 9185,9230p plugins/factory/scripts/factory.py; grep -n '"failures", "instructions"\|instructions",' plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 1 0
Output:
                found[key].append(line)
        for key in sorted(found.keys() - declared.keys()):
            return f"{shown}, part {key}: a part the script never sends"
        for key in sorted(declared.keys() - found.keys()):
            return f"{shown}, part {key}: missing, and the script sends it"
        parts = {}
        for key, lines in found.items():
            body = "\n".join(lines).strip("\n")
            template = Template(body)
            if not template.is_valid():
                return f"{shown}, part {key}: a $ that names no placeholder (write $$ for a $)"
            named = set(template.get_identifiers())
            if extra := sorted(named - declared[key]):
                shown_names = ", ".join(f"${{{n}}}" for n in extra)
                return f"{shown}, part {key}: names {shown_names}, which the script doesn't fill"
            if unnamed := sorted(declared[key] - named):
                shown_names = ", ".join(f"${{{n}}}" for n in unnamed)
                return f"{shown}, part {key}: never names {shown_names}, which the script fills"
            parts[key] = body
        return parts

### Call 83

Command:
    grep -n '"marshal": {' -A6 plugins/factory/scripts/factory.py | head -10
Exit: 0
Stages: 0 0
Output:
    9151:        "marshal": {"plan": "count call change", "ruling": "why change failure call red",
    9152-                    "records": "order changes calls failures instructions"},
    9153-        "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
    9154-                  "direction": "id words", "fix": "round rel", "train": "round rel",
    9155-                  "gate": "file", "decide": ""},
    9156-        "patch-review": {"main": "round base paths", "train": "round base paths kept"},
    9157-        "autopilot": {"wave": "brief", "intent": "brief seed template"},

### Call 84

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_prompt_lists_the_changes_that_may_join tests/test_prompts.py -k "marshal" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'by'
    E       KeyError: 'by'
    2 failed, 1 passed, 110 deselected in 1.47s

### Call 85

Command:
    grep -n "SDLC_RECORD_PROMPTS" tests/test_prompts.py | head -3; SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k marshal 2>&1 | tail -2; git diff tests/prompts/
Exit: 0
Output:
    6:The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    733:    record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[marshal-plan]
    2 failed, 110 deselected in 0.65s

### Call 86

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k marshal 2>&1 | grep -E "^E  " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('rev-parse', 'refs/heads/010-sort-tabs')
    E       AssertionError: ('rev-parse', 'refs/heads/010-sort-tabs')

### Call 87

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k marshal 2>&1 | grep -E "^E  |passed|failed" | head -5; uv run --group dev pytest -q tests/test_prompts.py -k marshal 2>&1 | tail -1; git diff tests/prompts/
Exit: 0
Output:
    E       KeyError: 'names'
    E       KeyError: 'names'
    2 failed, 110 deselected in 0.57s
    2 failed, 110 deselected in 0.55s

### Call 88

Command:
    grep -n 'lines = \[{"id": "I1", "words": "land 007 before the others"}\]' tests/test_prompts.py
Exit: 0
Output:
    460:    lines = [{"id": "I1", "words": "land 007 before the others"}]

### Call 89

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k marshal 2>&1 | grep -E "^E  |passed|failed" | head -5; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -1; git diff tests/prompts/
Exit: 0
Output:
    index bf2100c8..fc054ad4 100644
    --- a/tests/prompts/marshal-plan.txt
    +++ b/tests/prompts/marshal-plan.txt
    @@ -1,4 +1,4 @@
    -Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. A landing train of 3 live changes is about to stack them, and you plan its order, before anything is stacked or gated (call 1, filed on 008-reopen-drafts). Put first the change
    +Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. A landing train of 3 live changes is about to stack them, and you plan its order, before anything is stacked or gated (call 1, filed on 008-reopen-drafts). Put first the change

     The train's order, each change's place in it: 006-landed (landed), 007-keep-tabs (live), 008-reopen-drafts (live), 009-trim-logs (live).

    @@ -13,4 +13,7 @@ Every failure the train recorded, with who broke whom (`after` is the change who

     The person's open instructions: I1: land 007 before the others.

    -Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line.
    \ No newline at end of file
    +The changes that became ready since the train began and may join, each its paths since its merge base, its overlaps with the live changes, its dependencies and its sensitive paths:
    +- 010-sort-tabs: 010 — sort-tabs. Paths: README.md, src/tabs.py. Overlaps: 007-keep-tabs, 008-reopen-drafts, 009-trim-logs. Depends on: 007. Sensitive: none.
    +
    +Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line, then any `ADD:` lines.
    \ No newline at end of file

### Call 90

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_train_from_before_the_marshal_lands_as_before 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 10.07s

### Call 91

Command:
    grep -n "marshal" plugins/factory/README.md | head -30; grep -n -i "marshal" plugins/factory/skills/land/resume.md
Exit: 0
Output:
    222:  branch. With two or more changes live, the `marshal`, a read-only agent, rules where a fixed
    228:  `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with whole
    401:sonnet, its runs recorded under its own role, apart from the builder's; the marshal runs on opus,
    1245:| `marshal` | rules on a landing train's order, its repeated failures and a red tip's fault, for the script to check and act on | no |
    1445:                                stop, patch or marshal) and which train (train, when it began), so the
    1449:  runs/marshal-<k>.md           the marshal's reply to a train's call k, filed vouched by agent
    1450:                                --task marshal: its RULING:, WHY: and EVIDENCE: lines
    1451:  runs/marshal-<k>.checked.md   the script's reading of that reply, vouched: CALL:, FAILURE:,
    1911:loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
    1912:`agent --task marshal`, the loop's step `marshal`), each change's landing (`land`,
    9:`cause` the loop doesn't take itself, as it takes `gate` in autopilot's train and `marshal` (`review`: a reply still unreadable after its one mend, acceptance checks failing or
    42:**The marshal.** With two or more changes live, the train calls the marshal (step `marshal`,
    43:`agent <NNN> --task marshal`, a fresh session on opus) to plan the order before anything stacks,
    46:checks its ruling, records it in `runs/marshal-<k>.checked.md` beside the reply, and acts on it:
    48:`cause` `marshal`, which the loop makes itself, the change's reason naming `/sdlc-factory:build
    49:<NNN>`, then `/sdlc-factory:land <NNN>`; a `STOP` is a train `stop`, its reason the marshal's
    52:the file, as a forged gate record does. Report each call from the exit JSON's `marshal`: its why,
    61:- `eject`, any `cause` but `gate` or `marshal`: the person chose to leave the change out and go on:

### Call 92

Command:
    sed -n 218,236p plugins/factory/README.md; sed -n 1445,1456p plugins/factory/README.md; sed -n 40,56p plugins/factory/skills/land/resume.md; grep -n "What sdlc reads and writes of the factory's" -A40 plugins/factory/README.md | grep -n -i "train" | head
Exit: 0
Stages: 0 0 0
Output:
                                    decisions.md, written vouched; the next build offers it as a
                                    patch round's direction, and the landing's unbuilt signal
    unmerged is a stop like any other, with close's two ways on, and nothing is put back.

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

    ## Resuming

    41:2059-- **The train's run lock**, for the board and `status` (`train_run_held()`); the train state

### Call 93

Command:
    sed -n 2052,2068p plugins/factory/README.md
Exit: 0
Output:
    - **The owed record each factory command leaves as it ends** (`runs/owed.md`) and the busy locks
      each `agent`, `gate`, `check` and `precheck` holds there for its life (`BUSY_GLOB`, tried
      read-only), for `status`'s and the board's Stalled (`stalled_of()`, `busy_held()`, 435), never
      removing one but the hand gate's own. A missing owed record at `stage: build`, a run that ended
      before its first, reads `runs/step.md` for the step it was at (`_stall_reading()`, 524).
    - **A run's open defaults in `decisions.md`**, which, at ship's yes alone, it ticks in the
      landing's own form (`cmd_ship()`'s `--confirmed`, 254).
    - **The train's run lock**, for the board and `status` (`train_run_held()`); the train state
      (`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
      (`deploys_of()`, 463), and for `status`'s Train section, each change's state in it
      (`run_records.train_members()`), a live one's step read from its `runs/land-step.md`
      (`train_of()`, 524); and the train log in the git common dir (`TRAIN_LOG`), for close's split
      of `ready_wait` by cause (`_ready_split()`, 308).
    - **The supervisor ledger in the git common dir** (`SUPERVISOR_LEDGER`), for `status`'s and the
      board's *Your instructions* (`instructions()`, 434).
    - **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
      `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,

### Call 94

Command:
    sed -n 1,6p plugins/factory/agents/marshal.md; grep -n "has three values" -B2 -A8 scripts/metrics.py | head -14
Exit: 0
Stages: 0 0
Output:
    ---
    name: marshal
    description: Rules on one step of a factory landing train from its records alone — the order it stacks in, another patch round, a loop between two changes' patches, a second resolution of a conflict, or which change a red tip is at fault fo
    model: opus
    tools: Read, Grep, Glob
    ---
    228-`closing.py`, not a function here, and read back as the dict `landedvia`.
    229-
    230:`Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    231-passed the batch's gate; `auto`, a batch with no risk signal that passed itself; and `autopilot`
    232-(216), a change the factory's autopilot landed while the person was away, signals and all. A
    233-reader that branches on the value names all three. An `autopilot` landing is counted as
    234-`autopilot=1` in `Sdlc-Totals`, beside `auto=`, and its ship and close read `autopilot` in
    235-`Sdlc-Happy`, which no first-time rate counts: neither is ever the person's.
    236-
    237-What each kind of heavy factory step used of the machine, on lines of their own (360):
    238-

### Call 95

Command:
    grep -n "before any \`unreviewed=\`; a landing without them shipped" docs/REFERENCE.md
Exit: 0
Output:
    3311:before any `unreviewed=`; a landing without them shipped the approver's impact. Its last field

### Call 96

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py accept 604 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "9de967e17370926796fef8ee6d228614e14ed735",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name joining mid-train: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
      ],
      "verdict": "PASS",
      "attempt": 1,
      "to": ".sdlc/work/604-marshal-adds-ready-changes/build/land-accept.md"
    }

### Call 97

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py accept 604 2>&1 | grep -E '"verdict"|warnings|greps' ; git status --short
Exit: 0
Output:
      "verdict": "PASS",
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/marshal.md
     M plugins/factory/prompts/marshal.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/resume.md
     M scripts/metrics.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/prompts/marshal-fault.txt
     M tests/prompts/marshal-plan.txt
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_status.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/604-marshal-adds-ready-changes/

### Call 98

Command:
    uv run --group dev ruff format plugins/factory/scripts/train.py plugins/factory/scripts/landing.py scripts/run_records.py scripts/sdlc.py tests/test_train.py tests/test_land.py tests/test_status.py tests/test_train_lifecycle.py tests/test_prompts.py && uv run --group dev ruff check . 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    4 files reformatted, 5 files left unchanged
    All checks passed!
    [This command modified 4 files you've previously read: scripts/run_records.py, plugins/factory/scripts/train.py, tests/test_prompts.py, tests/test_train.py. Call Read before editing.]

### Call 99

Command:
    git diff --stat && uv run --group dev pytest -q tests/test_land.py tests/test_status.py tests/test_train_lifecycle.py tests/test_prompts.py tests/test_modules.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
     plugins/factory/agents/marshal.md     |  27 ++-
     plugins/factory/prompts/marshal.md    |   8 +-
     plugins/factory/scripts/factory.py    |   2 +-
     plugins/factory/scripts/landing.py    | 146 ++++++++------
     plugins/factory/scripts/train.py      | 317 +++++++++++++++++++++++++-----
     plugins/factory/skills/land/resume.md |   5 +-
     scripts/metrics.py                    |   5 +-
     scripts/run_records.py                |  48 ++++-
     scripts/sdlc.py                       |  20 +-
     tests/prompts/marshal-fault.txt       |   7 +-
     tests/prompts/marshal-plan.txt        |   7 +-
     tests/test_land.py                    |  39 ++++
     tests/test_prompts.py                 |  21 +-
     tests/test_status.py                  |  25 +++
     tests/test_train.py                   | 357 ++++++++++++++++++++++++++++++++++
     tests/test_train_lifecycle.py         |  45 ++++-
     18 files changed, 974 insertions(+), 132 deletions(-)
    ........................................................................ [ 90%]
    ........................................................................ [100%]
    720 passed in 246.34s (0:04:06)

### Call 100

Command:
    grep -n 'landed += " joined=mid-train"\|MARSHAL_JOINS_SAID if joins else MARSHAL_SAID\|joined = " (joined mid-train)" if c.get("joined") else ""\|if _join_refusal(state, ready, lines, r\["change"\])\[1\]:' plugins/factory/scripts/landing.py scripts/sdlc.py plugins/factory/scripts/train.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1934:    marshal = f"{MARSHAL_JOINS_SAID if joins else MARSHAL_SAID}, " if n >= 2 else ""
    plugins/factory/scripts/landing.py:2660:        landed += " joined=mid-train"
    scripts/sdlc.py:6020:        joined = " (joined mid-train)" if c.get("joined") else ""
    plugins/factory/scripts/train.py:2731:        if _join_refusal(state, ready, lines, r["change"])[1]:

### Call 101

Command:
    uv run --group dev pytest -q tests/test_land.py::test_land_message_says_a_change_joined_mid_train tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more tests/test_status.py::test_status_names_a_joined_change_and_the_next_landing tests/test_train.py::test_the_marshal_prompt_lists_the_changes_that_may_join 2>&1 | grep -E "^E   +(assert|AssertionError)|^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'Sdlc-Landed:... unreviewed=1' == 'Sdlc-Landed:... unreviewed=1'
    E           AssertionError: ({}, "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you giv...ted or reviewed again), and closed in order, pushed as git.push says? (yes / yes, with a ch
    E           assert "), a marshal agent able to change this order (each change kept after what it depends on), put back a change that can'...hange that became ready since, only one with no signal, which lands by=auto, brought up to date as o
    E       AssertionError: ['■ Train: 2', '    1. 008-reopen-drafts  at gate', '    2. 004-dd  at wait: stack on 008-reopen-drafts', '    proposed for the next landing: 009-ee (touches sensitive paths: a.py)', '    no loop runs it: /sdlc-facto
    E       assert '2. 004-dd  a...reopen-drafts' == '2. 004-dd  a...ed mid-train)'
    E       AssertionError: Change folder: .claude/worktrees/001-aa/.sdlc/work/001-aa. Worktree: <tmp>/pytest-of-<user>/pytest-1628/test_the_marshal_prompt_lists_0/host. A landing train of 2
    E       assert '- 004-dd: 004 — dd. Paths: aa.txt, dd.txt. Overlaps: 001-aa. Depends on: 001. Sensitive: none.' in 'Change folder: .claude/worktrees/001-aa/.sdlc/work/001-aa. Worktree: /private/var/folders/77/7hp7dyv131s3j_278136t8cr...ords
    FAILED tests/test_land.py::test_land_message_says_a_change_joined_mid_train
    FAILED tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more
    FAILED tests/test_status.py::test_status_names_a_joined_change_and_the_next_landing
    FAILED tests/test_train.py::test_the_marshal_prompt_lists_the_changes_that_may_join
    4 failed in 1.59s

### Call 102

Command:
    grep -n 'if name in state.get("ready_at_begin") or \[\]:\|            return r, ("refused", why)\|    if state.get("by") == "autopilot":\|    taken = ruling and not halt and ruling\["kind"\] != "STOP"' plugins/factory/scripts/train.py
Exit: 0
Output:
    2479:    taken = ruling and not halt and ruling["kind"] != "STOP"
    2540:    if state.get("by") == "autopilot":
    2562:    if name in state.get("ready_at_begin") or []:
    2597:            return r, ("refused", why)

### Call 103

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_addition_outside_the_newly_ready_is_refused tests/test_train.py::test_an_addition_whose_dependency_is_still_open_is_refused tests/test_train.py::test_autopilots_train_takes_no_addition tests/test_train.py::test_a_stop_takes_no_addition 2>&1 | grep -E "^E   +(assert|AssertionError)|^FAILED|passed|failed" | cut -c1-260 | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert [{'change': '...ady to land'}] == [{'change': '...ady to land'}]
    E       AssertionError: assert [{'change': '...e': 'joined'}] == [{'change': '...e': 'joined'}]
    E       assert [{'change': '...e': 'joined'}] == [{'change': '...no addition'}]
    E       AssertionError: {'under_way': True, 'next': 'stop', 'change': None, 'worktree': None, ...}
    E       assert ([{'change': '...e': 'joined'}] == []
    FAILED tests/test_train.py::test_an_addition_outside_the_newly_ready_is_refused
    FAILED tests/test_train.py::test_an_addition_whose_dependency_is_still_open_is_refused
    FAILED tests/test_train.py::test_autopilots_train_takes_no_addition - assert ...
    FAILED tests/test_train.py::test_a_stop_takes_no_addition - AssertionError: {...
    4 failed in 24.98s

### Call 104

Command:
    grep -n '    if said := \[\*entry\["excluded"\], \*entry\["signals"\]\]:\|    if len(kept) >= limit:\|            if ready_\["refusal"\] and mine.get("joined"):' plugins/factory/scripts/train.py
Exit: 0
Output:
    1007:            if ready_["refusal"] and mine.get("joined"):
    2599:    if len(kept) >= limit:
    2602:    if said := [*entry["excluded"], *entry["signals"]]:

### Call 105

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing tests/test_train.py::test_with_land_auto_off_nothing_joins tests/test_train.py::test_an_addition_past_the_batch_limit_is_refused tests/test_train.py::test_a_joined_change_refused_at_its_commit_leaves_the_train 2>&1 | grep -E "^E   +(assert|AssertionError)|^FAILED|passed|failed" | cut -c1-260 | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb', '003-cc'], 'moves': 0, ...}
    E       assert (1, None) == (0, True)
    E       AssertionError: assert [{'change': '...e': 'joined'}] == [{'change': '...base branch'}]
    E       AssertionError: assert [{'change': '...e': 'joined'}] == [{'change': '...] batch = 2'}]
    E       AssertionError: never ejected
    E       assert not True
    FAILED tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing
    FAILED tests/test_train.py::test_with_land_auto_off_nothing_joins - Assertion...
    FAILED tests/test_train.py::test_an_addition_past_the_batch_limit_is_refused
    FAILED tests/test_train.py::test_a_joined_change_refused_at_its_commit_leaves_the_train
    4 failed in 18.37s

### Call 106

Command:
    grep -n '            "next": list(state.get("next") or \[\]),\|    return live\[:cut\] if cut < len(live) and _red_on(state, live\[cut - 1\]) else live' plugins/factory/scripts/train.py
Exit: 0
Output:
    1753:    return live[:cut] if cut < len(live) and _red_on(state, live[cut - 1]) else live
    3212:            "next": list(state.get("next") or []),

### Call 107

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_marshal_adds_a_change_that_became_ready tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing tests/test_train.py::test_an_addition_rides_on_a_fault_call 2>&1 | grep -E "^E   +(assert|AssertionError)|^FAILED|passed|failed" | cut -c1-260 | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '003-cc', 'worktree': '<tmp>/pytest-of-<user>/pytest-1633/test_the_marshal_adds_a_change0/host/.claude/worktrees/0
    E       assert 'person' == 'auto'
    E       AssertionError: patched with no bisect
    E       assert (7 < 12 and not [{'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr...78136t8cr0000gn/T/pytest-of-<term>/pytest-1633/test_an_addition_rides_on_a_fa0/host/.
    FAILED tests/test_train.py::test_the_marshal_adds_a_change_that_became_ready
    FAILED tests/test_train.py::test_an_addition_rides_on_a_fault_call - Assertio...
    2 failed, 1 passed in 16.50s

### Call 108

Command:
    grep -n 'summary |= {"joined"' -A3 plugins/factory/scripts/train.py; grep -n 'out = {\*\*summary, "undos": undos' -A2 plugins/factory/scripts/train.py
Exit: 0
Output:
    3219:    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or [],
    3220-           "gates_reused": gates_reused or [], "marshal": marshal or []}  # fmt: skip
    3221-    if stopped is None:

### Call 109

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing 2>&1 | grep -E "^E   +(assert|AssertionError)|^FAILED|passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'landed': ['001-aa', '002-bb'], 'live': [], 'moves': 0, 'register_moves': 0, ...}
    E       assert [] == [{'change': '...ths: cc.txt'}]
    FAILED tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing
    1 failed in 4.81s

### Call 110

Command:
    git grep -n "EVIDENCE: and OUTCOME\|RULING:, WHY: and EVIDENCE\|by=person|auto|autopilot\|train_members()" -- docs README.md plugins/factory/README.md scripts plugins/factory/scripts | grep -v "^scripts/run_records.py:.*def " | head -20
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:3298:time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    plugins/factory/README.md:2071:  (`run_records.train_members()`), whether the marshal added it mid-train (`joined`), a live
    scripts/board.py:345:    as `status` reads it (`train_members()`), read once and only when a train card exists: its
    scripts/sdlc.py:5970:    read: `changes`, in the train's order, each `change` and `state` (`train_members()`, one the

### Call 111

Command:
    git grep -n -i "marshal" -- docs README.md | head -20
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:2997:cause (`gate`, `review`, `refusal`, `stop`, `patch`, `marshal`), with a `total` and the changes
    docs/REFERENCE.md:3312:marshal added to a train under way, one that became ready after the yes and had no signal, says

### Call 112

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check . && uv run --group dev pytest -q tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length tests/test_train.py::test_read_ruling_reads_add_lines_in_every_shape 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    518 files already formatted
    All checks passed!
    2 passed in 0.17s

### Call 113

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 604 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 82.344 tests/test_modules.py
    remote-gate-time 5.635 tests/test_prompt_paths.py
    remote-gate-time 30.591 tests/test_record_lifecycle.py
    remote-gate-time 108.498 tests/test_record_pull_request.py
    remote-gate-time 5.718 tests/test_registry.py
    remote-gate-time 7.345 tests/test_resolve.py
    remote-gate-time 0.272 tests/test_risk.py
    remote-gate-time 4.743 tests/test_setup_lifecycle.py
    remote-gate-time 0.705 tests/test_ship_ledger.py
    remote-gate-time 3.214 tests/test_ship_marker.py
    remote-gate-time 25.383 tests/test_stage_lifecycle.py
    remote-gate-time 34.234 tests/test_windows.py
    remote-gate-time 2.487 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_a_fourth_round_stops_the_train - AssertionError: {'under_way': True, 'next': 'eject', 'change': '002-bb', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_a_fourth_round_stops_the_0/host/.claude/wo
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[MEMBER_LIFECYCLE] - AssertionError: docs/PROCESS.md's diagram of MEMBER_LIFECYCLE should be:
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: train._join_refusal reads the state: list it
    Remote gate red (red at gate (1): pytest, gate (4): pytest): run 52041869494
    604-marshal-adds-ready-changes: the remote gate warns: the gate mirror's Actions budget runs out in about 1.1 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

### Call 114

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_fourth_round_stops_the_train tests/test_lifecycles.py tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out 2>&1 | grep -E "^E  |FAILED|passed|failed" | cut -c1-400 | head -40
Exit: 0
Stages: 1 0 0 0
Output:
    E             live --> ejected: train --eject
    E             any_2 --> [*]: train --stop
    E         ```
    E
    E       assert '```mermaid\n... train\n```\n' == '```mermaid\n...--stop\n```\n'
    E
    E         Skipping 79 identical leading characters in diff, use -v to show
    E         - te "live, landed or ejected" as any_1
    E         -     state "live, proposed, landed or ejected" as any_2
    E         ? -------                                              ^
    E         + te "live, proposed, landed or ejected" as any_1
    E         ?                                               ^...
    E
    E         ...Full output truncated (16 lines hidden), use '-vv' to show
    E       AssertionError: train._join_refusal reads the state: list it
    E       assert not ['train._join_refusal reads the state: list it']
    FAILED tests/test_train.py::test_a_fourth_round_stops_the_train - AssertionEr...
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[MEMBER_LIFECYCLE]
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
    3 failed, 34 passed in 6.25s

### Call 115

Command:
    grep -n "def test_a_fourth_round_stops_the_train" -A60 tests/test_train.py
Exit: 0
Output:
    7317-
    7318-def _asking_again(folder: Path, k: int, role: str) -> None:
    7319-    """A patch round's reviewers: behaviour asks again for what the landing round kept."""
    7320-    asks = role == "behaviour"
    7321-    text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
    7322-    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    7323-    reply.write_text(text or verdict(factory, role), encoding="utf-8")
    7324-
    7325-
    7326-def _keeping_all(folder: Path, k: int, reviews: dict) -> None:
    7327-    """A patch round's arbiter that keeps every change asked."""
    7328-    lines = [f"- KEPT: {role}: {c}" for role, r in reviews.items() for c in r["changes"]
    7329-             if r["verdict"] == "CHANGES"]  # fmt: skip
    7330-    where = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
    7331-    where.write_text("\n".join(lines) + "\n", encoding="utf-8")
    7332-
    7333-
    7334-@needs_uv
    7335-def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
    7336-    """581 R12: each loop the records show halts the train, `eject` `cause` `patch`, before

### Call 116

Command:
    git stash list | head -1; git diff HEAD --stat; git log -1 --format=%H; git status --short | head -30
Exit: 0
Stages: 0 0
Output:
    9de967e17370926796fef8ee6d228614e14ed735
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/marshal.md
     M plugins/factory/prompts/marshal.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/resume.md
     M scripts/metrics.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/prompts/marshal-fault.txt
     M tests/prompts/marshal-plan.txt
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_status.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/604-marshal-adds-ready-changes/

### Call 117

Command:
    grep -n "^def _adding\|^def _of_two\|^def _adds\|^def _landed_line" tests/test_train.py; git show HEAD:tests/test_train.py | grep -n "^def _adding\|^def _of_two\|^def _adds\|^def _landed_line"
Exit: 0
Stages: 0 0
Output:
    7269:def _adding(tree: Path, folder: Path, k: int, reading: dict) -> str:
    8549:def _adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
    8554:def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
    8567:def _adds(readings: list[dict]) -> list[dict]:
    8572:def _landed_line(root: Path, name: str) -> str:
    7269:def _adding(tree: Path, folder: Path, k: int, reading: dict) -> str:

### Call 118

Command:
    awk 'NR>=8540' tests/test_train.py | grep -n "_adding" | head -40
Exit: 0
Stages: 0 0 0
Output:
    10:def _adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
    47:    marshal = _ruling(plan=_adding("003"))
    100:    marshal = _ruling(plan=_adding("004, 003", "005", "006", "007"))
    127:    fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": _adding("003")}})
    148:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
    166:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003", "005")))
    183:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
    194:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
    212:        return _adding(made[0].name, ruling="RULING: STOP\nWHY: the person's call\n")
    225:    reply.write_text(_adding("003"), encoding="utf-8")
    246:        return _adding(made[0].name.split("-")[0], ruling=FAULT_BB)
    270:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")),

### Call 119

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    lines = p.read_text().split("\n")
    for i in range(8540, len(lines)):
        lines[i] = lines[i].replace("_adding(", "_ruling_adding(")
    p.write_text("\n".join(lines))
    EOF
    grep -n "_ruling_adding\|_adding(" tests/test_train.py | awk -F: '$1>7200' | head -20
Exit: 0
Stages: 0 0 0
Output:
    7269:def _adding(tree: Path, folder: Path, k: int, reading: dict) -> str:
    7813:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
    8549:def _ruling_adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
    8586:    marshal = _ruling(plan=_ruling_adding("003"))
    8639:    marshal = _ruling(plan=_ruling_adding("004, 003", "005", "006", "007"))
    8666:    fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": _ruling_adding("003")}})
    8687:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    8705:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003", "005")))
    8722:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    8733:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    8751:        return _ruling_adding(made[0].name, ruling="RULING: STOP\nWHY: the person's call\n")
    8764:    reply.write_text(_ruling_adding("003"), encoding="utf-8")
    8785:        return _ruling_adding(made[0].name.split("-")[0], ruling=FAULT_BB)
    8809:    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")),

### Call 120

Command:
    sed -n 7805,7815p tests/test_train.py
Exit: 0
Output:
        # 604 R7: a state from 596 on, but begun before 604 (no `ready_at_begin`), takes no addition.
        other = tmp_path / "before-604"
        other.mkdir()
        root, trees, names = _of_two(other, capsys)
        path = _state_file(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state.pop("ready_at_begin")
        path.write_text(json.dumps(state), encoding="utf-8")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_adding("003")))
        assert _adds(readings) == [
            {"change": names[2], "outcome": f"refused: {factory.train.NO_ADDITION_BEFORE}"}

### Call 121

Command:
    grep -n "train\.\|def test_no_function_that_decides_by_a_stage_is_left_out" tests/test_stage_lifecycle.py | head -30
Exit: 0
Stages: 0 0
Output:
    929:def test_no_function_that_decides_by_a_stage_is_left_out() -> None:

### Call 122

Command:
    sed -n 840,990p tests/test_stage_lifecycle.py
Exit: 0
Output:
        )
        shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
        found = {n: _named("board", fn, shared) for n, fn in
                 lifecycles.functions("board", sample).items()}  # fmt: skip
        assert found == {"board.direct": ("test", "ship"), "board.through": (
            "plan", "shipped", "dropped")}  # fmt: skip
        functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
        for (says, leaves), group in NAMES.items():
            if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
                wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
            entries = dict.fromkeys(group.split(), tuple(says.split()))
            for name, named in entries.items():
                module = name.split(".")[0]
                got = _named(module, functions[name], scripts[module])
                wrong += [f"{name} names {got}, its entry {named}"] if set(got) != set(named) else []
        for name in PASSES_ON:
            module = name.split(".")[0]
            if got := _named(module, functions[name], scripts[module]):
                wrong.append(f"{name} names {got}: it decides by the stage")
        assert not wrong, "\n".join(wrong)

### Call 123

Command:
    grep -n "^NAMES\|^READERS\|^RUN_IN_EVERY_STAGE\|^PASSES_ON" tests/test_stage_lifecycle.py; grep -n '"test"' tests/test_stage_lifecycle.py | head -20; grep -n "def _join_refusal" -A30 plugins/factory/scripts/train.py | grep -n stage
Exit: 0
Stages: 0 0
Output:
    170:    declared = ["plan", "spike", "design", "build", "test", "ship", "shipped", "dropped"]
    172:    assert factory.STAGES == ("plan", "design", "build", "test")
    384:    late = {"build", "test", "ship", "shipped"}
    389:        "patches": ({"test", "shipped"},) * 2, "prechecks": ({"build"},) * 2,
    391:        "lands": ({"test", "shipped"},) * 2, "closes": ({"shipped", "dropped"},) * 2,
    392:        "restart": ({"test"},) * 2, "upgrade": ({"plan", "build"},) * 2,
    666:    ((True, True), "test"), ((False, True), "shipped"),
    676:        (("Needs you", "Landing"), "test"), (("Landing", "Landing"), "shipped dropped"),
    681:        (("needs-you", "landing"), "test"), (("landing", "landing"), "shipped dropped"),
    689:        (("needs-you", "building", "ready"), "test"), (("landing",) * 3, "shipped dropped"),
    694:        (["landing stopped at gate", "decide D1", "read the escalation"], "test"),
    706:        ("/sdlc-factory:decide 008", "test"),
    711:        (True, "test"), (False, "- plan spike design build ship shipped dropped"),
    742:        ("Answers not built · build it first", "test"),
    747:        ("Escalated · answer D1", "test"),
    821:    ("test", "plan spike design build ship shipped dropped"): (
    962:    assert found == {"board.direct": ("test", "ship"), "board.through": (
    6:2555-    branch's tip is a landing commit, or its intent isn't at `stage: test`; or an open
    21:2570-    if factory.run_records.frontmatter(intent.read_text(encoding="utf-8")).get("stage") != "test":
    22:2571-        return None, f"{name}'s intent isn't at stage: test"

### Call 124

Command:
    sed -n 800,835p tests/test_stage_lifecycle.py
Exit: 0
Output:
        ),
        ("shipped", "plan spike design build test ship dropped"): (
            "board.state factory._commit_failed run_records.landed_tip sdlc._shipped"
        ),
        ("ship shipped dropped", "plan spike design build test"): "sdlc.cmd_intake",
        ("test", "plan spike design build ship shipped dropped"): (
            "factory._before_commit factory.cmd_ask sdlc.cmd_gate"
        ),
        ("test shipped", "plan spike design build ship dropped"): (
            "landing._land_step landing._unreviewed_at_test"
        ),
        ("build", "plan spike design test ship shipped dropped"): (
            "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
            "factory.fable_refusals run_state.loop_state"
        ),
        ("build test shipped", "plan spike design ship dropped"): "factory.accept_build",
        ("plan", "spike design build test ship shipped dropped"): "factory.cmd_write_spec",
    }
    # The functions that hand the stage on, or take the word for something else, each why.
    PASSES_ON = {

### Call 125

Command:
    grep -n "MEMBER_LIFECYCLE" -A30 docs/PROCESS.md | sed -n 1,45p
Exit: 0
Stages: 0 0
Output:
    219-    ejected
    220-    state "live, proposed, landed or ejected" as any_1
    221-    [*] --> live: train --begin
    222-    [*] --> ejected: train --begin
    223-    live --> landed: land --close
    224-    proposed --> landed: land --close
    225-    live --> proposed: land --close
    226-    live --> ejected: train --eject
    227-    any_1 --> [*]: train --stop
    228-    landed --> [*]: train
    229-    ejected --> [*]: train
    230-```
    231-
    232-### A landed change's deploy: `DEPLOY_LIFECYCLE`
    233-
    234-The change's entry in the deploy record, and its close's deploy lock. Both `running` and
    235-`deploying` are an entry the close wrote as it began: it is `running` while the lock is held, and
    236-`deploying` once that close ended before its deploy did, which running close again takes up.
    237-`stopped` is a deploy that failed, and `waiting` one handed to a person. While a deploy is in any of
    238-them, no other change closes.

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/PROCESS.md")
    t = p.read_text()
    old = """    state "live, proposed, landed or ejected" as any_1
        [*] --> live: train --begin
        [*] --> ejected: train --begin
        live --> landed: land --close
        proposed --> landed: land --close
        live --> proposed: land --close
        live --> ejected: train --eject
        any_1 --> [*]: train --stop
        landed --> [*]: train
        ejected --> [*]: train
    ```"""
    new = """    state "live, landed or ejected" as any_1
        state "live, proposed, landed or ejected" as any_2
        [*] --> live: train --begin, train
        [*] --> ejected: train --begin
        any_1 --> [*]: train
        live --> landed: land --close
        proposed --> landed: land --close
        live --> proposed: land --close
        live --> ejected: train --eject
        any_2 --> [*]: train --stop
    ```"""
    assert t.count(old) == 1
    t = t.replace(old, new)
    old2 = "the base branch, and `ejected` once it was taken out. No build starts on a live or proposed one."
    new2 = ("the base branch, and `ejected` once it was taken out. A change the marshal adds mid-train\n"
            "comes in `live`, and leaves the train again if it is refused before its commit (604). No build\n"
            "starts on a live or proposed one.")
    assert t.count(old2) == 1
    t = t.replace(old2, new2)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_a_fourth_round_stops_the_train tests/test_lifecycles.py tests/test_stage_lifecycle.py tests/test_feature_map.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 36.31s

### Call 127

Command:
    uv run --group dev pytest -q tests/test_train.py -k "addition or adds or joins or joined or join or before_the_marshal or fourth_round or marshal_prompt or read_ruling" 2>&1 | tail -2; uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 1
Output:
    ................                                                         [100%]
    16 passed, 429 deselected in 89.28s (0:01:29)
    unformatted: File would be reformatted
        --> tests/test_train.py:8705:28
         |
    8704 |     _depends(after, "001")
         -     readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003", "005")))
    8705 +     readings = drive_train(
    8706 +         factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003", "005"))
    8707 +     )
    8708 |     assert _adds(readings) == [
         |

    1 file would be reformatted, 518 files already formatted

### Call 128

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check . && uv run --group dev pytest -q tests/test_train.py::test_an_addition_whose_dependency_is_still_open_is_refused 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    519 files already formatted
    All checks passed!
    1 passed in 10.92s

### Call 129

Command:
    ls .sdlc/work/604-marshal-adds-ready-changes/ && sed -n '/## Files to change/,/^## [^F]/p' .sdlc/work/604-marshal-adds-ready-changes/plan.md
Exit: 0
Output:
    ## Files to change

    - `scripts/run_records.py`: `read_ruling()` reads `ADD:` lines (R1); `MEMBER_LIFECYCLE`'s two new
      moves (R14); `train_members()`'s `joined` and the new `train_next()` (R13).
    - `plugins/factory/scripts/landing.py`: `change_entry()`, `land-check`'s per-change reading moved
      out of `cmd_land_check()` (R3); `land_message()`'s `joined=mid-train` and
      `_relanded_by_person()`'s guard (R11); the question's `joins` words (R16).
    - `plugins/factory/scripts/train.py`: `_member_entry()` and `ready_at_begin` at begin; the checks
      and the join (`addition_refusal()`, `_take_adds()`, `_join()`, `_unjoin()`); step 1's `by` and
      leaving; `_gating()` for a change added above a red tip; the checked record's `ADD:` lines, the
      loop's line and exit JSON (R2–R12); the prompt's candidates (R15).
    - `plugins/factory/scripts/factory.py`: the marshal prompt's `candidates` fill.
    - `plugins/factory/prompts/marshal.md`, `plugins/factory/agents/marshal.md`.
    - `scripts/sdlc.py`: `train_of()` and `_train_lines()` (R13).
    - Docs: `plugins/factory/README.md`, `plugins/factory/skills/land/resume.md`,
      `docs/REFERENCE.md`, `scripts/metrics.py`'s docstring (R17); `checks.md`.
    - Tests: `tests/test_train.py`, `tests/test_land.py`, `tests/test_status.py`,
      `tests/test_train_lifecycle.py`, `tests/test_prompts.py` and its two marshal snapshots.

    ## Work order

### Call 130

Command:
    git grep -n "MEMBER_LIFECYCLE" -- docs README.md plugins/factory/README.md | head; git diff --stat HEAD -- docs/PROCESS.md tests/test_stage_lifecycle.py
Exit: 0
Output:
    docs/CONTRIBUTING.md:343:| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    docs/PROCESS.md:208:### A change in the train: `MEMBER_LIFECYCLE`
    plugins/factory/README.md:2000:`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
     docs/PROCESS.md               | 14 ++++++++------
     tests/test_stage_lifecycle.py |  2 +-
     2 files changed, 9 insertions(+), 7 deletions(-)

### Call 131

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 604 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/604-marshal-adds-ready-changes/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    604-marshal-adds-ready-changes: the remote gate warns: the gate mirror's Actions budget runs out in about 1.1 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $55 would carry it there

### Call 132

Command:
    ls -t .sdlc/work/604-marshal-adds-ready-changes/build/ | head; git status --short | head -30
Exit: 0
Stages: 0 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/marshal.md
     M plugins/factory/prompts/marshal.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/resume.md
     M scripts/metrics.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/prompts/marshal-fault.txt
     M tests/prompts/marshal-plan.txt
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_stage_lifecycle.py
     M tests/test_status.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/604-marshal-adds-ready-changes/

## Run 2

Session: a2b4a5be-2f73-4972-842d-47ab591181a0
Task: mend
Replaced: ade964ced22b566c

### Call 1

Command:
    uv run --group dev pytest -q tests/test_train.py -k "addition or adds or joins or joined or join or before_the_marshal or fourth_round or marshal_prompt or read_ruling"
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 429 deselected in 69.74s (0:01:09)

### Call 2

Command:
    git grep -n "MEMBER_LIFECYCLE" -- docs README.md plugins/factory/README.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 3

Command:
    git grep -n "MEMBER_LIFECYCLE" -- docs README.md plugins/factory/README.md
Exit: 0
Output:
    docs/CONTRIBUTING.md:343:| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    docs/PROCESS.md:208:### A change in the train: `MEMBER_LIFECYCLE`
    plugins/factory/README.md:2000:`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and

