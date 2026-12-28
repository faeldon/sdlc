# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cfb9d113-c2c1-4448-b85c-422586f9285a
Task: build

### Call 1

Command:
    ls .sdlc/work/660-reports-reads-and-fixed-nits/ && cat .sdlc/work/660-reports-reads-and-fixed-nits/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Change `holds()` to require `- BUILT:` lines.** `holds()` picks a reply; it must not judge one. The check belongs with `patch-verdicts`, which reads records.
    - **The subtraction: loosen the acceptance checks' list to take outside paths.** An acceptance check runs unattended at the landing, where a path outside the checkout is a real reach. The slot rule needs nothing from it.
    - **Bound a read's size outside the checkout.** A read inside the checkout is unbounded today. A bound would treat the same `cat` two ways for no measured cost, and the pool grants nothing anyway.
    - **Expand `~` in a word.** The shell's expansion depends on its environment, which the script would have to guess.
    - **Read a nit as fixed because its role's patch review didn't raise it.** A patch review reads only the round's diff and is never sent the earlier nits (`earlier_nits()` is for build rounds). It often doesn't run at all (`patch_review_due(
    - **Read a nit as fixed from a builder's `- BUILT:` or `- FIXED:` line.** That is a model's word, which the intent's constraint rules out. `BUILT` lines name ledger ids, not findings.
    - **Drop the approver's `- SHOWN:` note about the nit.** That needs matching the approver's free text to a finding. The note asks nothing and files nothing. Left for the person (see the questions).
    - **A new mend cause for a missing BUILT line.** It would change `MEND_CAUSE_NAMES`, which the retrospective reads. `other` says enough for one case.

    ## Verification

    - `uv run --group dev pytest -q -n auto --dist worksteal tests/test_factory_agent.py tests/test_patch_round.py tests/test_machine.py tests/test_factory_loop.py tests/test_factory_ui.py tests/test_land.py`: every test passes, the new ones na
    - `./check.sh`: green, with ruff, the format check, `--static`, the suite and `claude plugin validate --strict` all passing.
    - The change's `checks.md` sections `## The patch answers part asks for BUILT lines` and `## The docs say a read outside the checkout is slot-free` exit 0, under `/sdlc:ship` or the landing's `factory.py accept`.
    - The person's, when it next happens on a host: a patch round whose builder writes its own report files it with its `- BUILT:` lines. `/sdlc:status` then shows no `build answers` for that change, and a landing after a patch round that fixed

    ?? .sdlc/work/660-reports-reads-and-fixed-nits/
    10b21abf Refresh the sdlc setup for 2.3.0
    023abb11 Release 2.3.0
    2ede8b5f File 2026-12-28-29

### Call 2

Command:
    ls -R .sdlc/work/660-reports-reads-and-fixed-nits/build .sdlc/work/660-reports-reads-and-fixed-nits/runs | head; echo $SDLC_CPUS; wc -l plugins/factory/scripts/*.py
Exit: 0
Output:
    .sdlc/work/660-reports-reads-and-fixed-nits/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    1
        2414 plugins/factory/scripts/autopilot.py
         870 plugins/factory/scripts/evidence.py
       16881 plugins/factory/scripts/factory.py
         952 plugins/factory/scripts/holding.py
        4578 plugins/factory/scripts/landing.py
        1206 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
        1089 plugins/factory/scripts/patch_round.py
         809 plugins/factory/scripts/run_state.py
        4506 plugins/factory/scripts/train.py
         463 plugins/factory/scripts/tuning.py
       34185 total

### Call 3

Command:
    grep -n "def cmd_agent\|def holds\|EDITS_ROLES\s*=\|def _own_folder\|def _placeholders\|def _host_redacted\|replies\[-1\]" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5982:EDITS_ROLES = ("builder", "resolver")
    6834:def _placeholders(text: str, root: Path) -> str:
    6889:def _host_redacted(text: str, root: Path) -> str:
    6981:def _own_folder(text: str, name: str) -> str:
    10098:            if replies and text == replies[-1]:
    11239:def holds(role: str, reply: str, task: str | None = None) -> bool:
    12153:def cmd_agent(
    12530:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    12532:    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    12741:    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    14628:    reply = next((r for r in reversed(replies) if holds(role, r)), replies[-1])

### Call 4

Command:
    sed -n 11230,11275p plugins/factory/scripts/factory.py; sed -n 12153,12640p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return any(
                map(CHECKS_RE.match if task == "land-checks" else run_records.DECISION_RE.match, lines)
            )
        if role == "arbiter":
            return any(
                run_records.KEPT_RE.match(line) or run_records.DROPPED_RE.match(line) for line in lines
            )
        if role in ("spec-writer", "intent-writer"):
            return any(line.rstrip("\r\n") == "---" for line in lines)
        if role == "autopilot-planner":
            return any(re.match(r"^\s*(- WAVE:|NONE\s*$)", line) for line in lines)
        if role == "marshal":
            return run_records.read_ruling(reply) is not None
        return evidence.EVIDENCE in [line.strip() for line in lines]


    # A reviewer's first line saying what couldn't run for the machine's room (419 R15): no verdict,
    # and believed only beside a refusal its session's stream shows (`unrun_reply()`).
    ...
    </persisted-output>

### Call 5

Command:
    sed -n 12640,12780p plugins/factory/scripts/factory.py
Exit: 0
Output:
        where = _slot_dir(root)
        if where is None:
            return None
        return any(_ticket_alive(p) for p in where.glob(run_records.BUSY_GLOB.format(change)))


    # How long sweep waits on `claude agents --json`, its one listing of the machine's sessions.
    SESSIONS_TIMEOUT = 15


    def live_sessions() -> tuple[dict[str, str | None] | None, str | None]:
        """The sessions `claude agents --json` lists now, each `sessionId` to its `status` (None in a
        row without one, as a background session's), and None; or None and why it couldn't be read:
        no `claude`, a failed call, or output that isn't a JSON array of rows each with a string
        `sessionId` (627). Read-only, run once a sweep; nothing but `sessionId` and `status` is read,
        so no row's `cwd` or `name` leaves here."""
        try:
            done = subprocess.run(
                ["claude", "agents", "--json"], capture_output=True, encoding="utf-8",
                errors="replace", stdin=subprocess.DEVNULL, timeout=SESSIONS_TIMEOUT, env=child_env(),

### Call 6

Command:
    sed -n 12153,12200p plugins/factory/scripts/factory.py; echo ----; grep -n "target\b\|append\|before\b\|_claude(" plugins/factory/scripts/factory.py | awk -F: '$1>12153 && $1<12640'
Exit: 0
Stages: 0 0
Output:
    12495:        session_edits(root, folder, role, task, session, watched, rows_before) if watched else None
    12509:    out.update(to=target.relative_to(root).as_posix() if target else None, exit=code)
    12518:            _unrecord_mend(folder, step_before)
    12523:        # built afresh, as before.
    12528:    target.parent.mkdir(parents=True, exist_ok=True)
    12530:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    12543:    before = target.read_text(encoding="utf-8") if append else None
    12544:    if before is not None:
    12545:        text = before + ("" if before.endswith("\n") else "\n") + "\n" + text
    12547:        # Vouched before it is written (596 R3): the train acts only on a reply the script filed.
    12549:            _vouch(root, folder, target, text)
    12552:    target.write_text(text, encoding="utf-8", newline="\n")
    12555:        record_panel(root, folder, target)
    12557:    if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
    12561:        out["answered"] = record_answer(root, folder, target, decided, before)
    12565:    m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
    12575:    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
    12576:        out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
    12581:        _note_unrun(root, folder, target, why)
    12634:        # A seed has no change yet: only its spec-writer runs before the yes (261 R3).

### Call 7

Command:
    sed -n 12236,12260p plugins/factory/scripts/factory.py; echo ...; sed -n 12415,12600p plugins/factory/scripts/factory.py
Exit: 0
Output:
            _note_unrun(root, folder, target, why)
            if why:
                out["unrun"] = why
        # A patch round's fix, counted so its next red gate goes back to the builder at most twice.
        if task == "patch-fix":
            with patch_path(folder, patching, "fixes").open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"fix-{patch_round.patch_fixes(folder, patching) + 1}\n")
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            rnd = f"patch-{patching}" if patching is not None else rnd
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / run_records.MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            with (folder / run_records.MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in

### Call 8

Command:
    wc -l tests/test_factory_agent.py tests/test_patch_round.py tests/test_machine.py tests/test_land.py tests/test_factory_loop.py tests/test_factory_ui.py; grep -n "patch-1.md\|\"patch\"\|'patch'\|patch-fix" tests/test_factory_agent.py | head -30
Exit: 0
Stages: 1 0
Output:
        2680 tests/test_factory_agent.py
        1278 tests/test_patch_round.py
        5830 tests/test_machine.py
        9057 tests/test_land.py
        3551 tests/test_factory_loop.py
         795 tests/test_factory_ui.py
       23191 total

### Call 9

Command:
    grep -rn "patch-1.md" tests/*.py | head -20; grep -n "^def \|^from\|^import\|^[A-Z_]* = " tests/test_factory_agent.py | head -60
Exit: 0
Stages: 0 0
Output:
    594:def test_a_run_reporting_no_cost_or_failing_still_counts(tmp_path, capsys, claude, monkeypatch):
    624:def _stream(monkeypatch, stdout: str, returncode: int = 0) -> None:
    628:def _event(kind: str, text: str | None = None, **fields) -> str:
    636:def test_claude_returns_every_reply_in_order(tmp_path, monkeypatch) -> None:
    658:def test_a_recorded_stream_with_two_replies_reads_both(tmp_path, monkeypatch) -> None:
    674:def test_a_stream_without_a_result_or_with_an_error_fails(tmp_path, monkeypatch) -> None:
    700:def test_figures_sum_a_session_s_turns_and_take_its_last_cost() -> None:
    715:def test_a_second_reply_never_replaces_the_verdict(tmp_path, capsys, claude, monkeypatch):
    755:def test_holds_picks_each_role_s_answer() -> None:
    770:def test_no_reviewer_runs_the_gate_or_waits_in_the_background() -> None:
    786:OPENING_CASES = json.loads(
    793:def test_opening_reads_the_answer_line(case) -> None:
    806:def test_a_verdict_after_prose_is_read(tmp_path, capsys) -> None:
    834:def test_a_cost_line_written_mid_rebase_goes_into_the_resolved_commit(tmp_path, capsys) -> None:
    856:def test_the_hand_back_says_what_the_run_cost(tmp_path, capsys) -> None:
    875:def test_an_agent_runs_as_its_own_session_in_the_worktree_and_files_its_reply(
    904:DISAGREEING = "Both kept changes are in the code.\n\nVERDICT: CHANGES\n\nVERDICT: PASS\n"
    907:def test_a_reviewer_s_disagreeing_verdicts_are_mended_by_the_same_reviewer(
    947:def test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver(
    979:def _ladder(root: Path, capsys, claude, monkeypatch, role: str, reply: Path, again: str) -> None:

### Call 10

Command:
    sed -n 20,50p tests/test_factory_agent.py; sed -n 715,770p tests/test_factory_agent.py; grep -n "def claude\b\|def claude(" -A40 tests/conftest.py tests/factory_helpers.py | head -80
Exit: 0
Stages: 0 0
Output:
        assert factory.holds("spec-writer", "---\nid: 008\n---\n# 008")
        assert not factory.holds("spec-writer", "Here is my thinking.")


    @pytest.mark.portable
    def test_no_reviewer_runs_the_gate_or_waits_in_the_background() -> None:
    tests/conftest.py:948:def claude(tmp_path: Path, monkeypatch):
    tests/conftest.py-949-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    tests/conftest.py-950-    bin_dir = tmp_path / "claude-bin"
    tests/conftest.py-951-    bin_dir.mkdir()
    tests/conftest.py-952-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    tests/conftest.py-953-    (bin_dir / "claude").chmod(0o755)
    tests/conftest.py-954-    log = tmp_path / "claude.jsonl"
    tests/conftest.py-955-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py-956-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    tests/conftest.py-957-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    tests/conftest.py-958-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    tests/conftest.py-959-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    tests/conftest.py-960-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    tests/conftest.py-961-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 11

Command:
    sed -n 1,140p tests/test_patch_round.py
Exit: 0
Output:
        assert code == 0 and out["patch"]["answers"] and "restart" not in out, out

        intent = _folder(root) / "intent.md"
        intent.write_text(re.sub(r"(?m)^stage: test$", "stage: shipped", intent.read_text()), "utf-8")
        monkeypatch.setattr(factory.patch_round, "_unlanded_shipped", lambda root, folder: True)
        code, out = _start(root, capsys)
        assert code == 0 and out["patch"] is not None, out
        monkeypatch.setattr(factory.patch_round, "_unlanded_shipped", lambda root, folder: False)
        code, out = _start(root, capsys)
        assert code == 1 and any("nothing to patch" in r for r in out["refusals"]), out


    def test_fresh_holds_a_change_a_patch_round_takes(tmp_path, capsys, monkeypatch) -> None:
        """R9, R24: the build skill runs `fresh` after `start`, so a change `start` offers a patch round
        is `held` there, its branch left where it was, as a run stopped part way is; a READY with no
        offer (a change a train put back that has landed) is still refused."""
        root = _ready(tmp_path)
        head = _git(root, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.cmd_fresh, root, "008")
        assert code == 0 and out["state"] == "held" and "patch round" in out["reason"], out

### Call 12

Command:
    grep -n "cmd_agent, root, \"008\", \"patch\|\"patch-fix\"\|def _patch_agent\|def _agent" tests/test_patch_round.py | head; grep -n "def test_.*evidence\|mend" tests/test_patch_round.py | head -40
Exit: 0
Stages: 0 0
Output:
    442:            assert (out["next"], out["mend"]) == ("mend", ["code"]), out
    630:    assert (out["next"], out["mend"], out["problems"]) == ("gate", [], []), out
    633:def test_a_patch_report_whose_session_ran_nothing_is_mended(tmp_path, capsys) -> None:
    635:    exit is a `mend` for the builder, naming `RAN_NOTHING` and the record, its cause
    643:    assert (out["next"], out["mend"]) == ("mend", ["builder"]), out
    649:    assert factory.mend_causes("builder", out["problems"]) == ["no-evidence"]
    688:def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
    721:def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:
    839:def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
    869:def test_a_train_rounds_unreadable_arbiter_reply_is_mended_once(
    872:    """614 R12: a train round whose `verified.md` won't read names `mend` of the arbiter, its
    873:    problems the file's, and `patch-mend --role arbiter` prompts it with them, aimed at the file;
    874:    a reply that reads after its mend ends the round `done`, and one still unread stops it,
    885:        assert (v["next"], v["mend"]) == ("mend", ["arbiter"]), v
    888:        prompt, target, _ = factory.patch_round._patch_task(root, folder, "patch-mend", "arbiter")
    972:def test_agent_records_a_train_round_s_mend_and_verdict(
    976:    reviewer's mended reply, so the round goes on to its arbiter rather than asking the reviewer
    987:    assert (v["next"], v["mend"]) == ("mend", ["code"]), v
    993:    code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
    1010:    nothing is amended; with nothing changed it ends `done`."""

### Call 13

Command:
    sed -n 236,330p tests/test_patch_round.py; sed -n 600,690p tests/test_patch_round.py
Exit: 0
Output:
        core = _core()
        ledger_path = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
        assert [u["id"] for u in core.unbuilt(folder, ledger_path)] == ["D2"]
        assert core.patch_reading(folder, ledger_path)["state"] == "done"


    def _core():
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            "run_records_patch_round", ROOT / "scripts" / "run_records.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module


    def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
        """R16: a whole patch round, to `done` and to a stop, leaves `decision.md`, `spec.md`, the
        intent's `stage:` and an archived `decision-<n>.md` byte for byte as they were, and starts no

### Call 14

Command:
    grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    624:def _reply_current(root: Path, folder: Path, where: Path, name: str, built: str) -> bool:
    640:def review_build(root: Path, folder: Path) -> tuple[int, str] | None:
    653:def record_review_build(root: Path, folder: Path, reply: Path, read: tuple[int, str]) -> str | None:
    675:def train_round_reviewers(raised: list[str], docs_joins: bool) -> list[str]:
    685:def train_rounds(root: Path, folder: Path, began: str | None) -> dict[int, dict]:
    694:def done_record(root: Path, folder: Path, k: int) -> dict | None:
    712:def same_line(text: str) -> str:
    717:def kept_before(
    731:def fixed_lines(text: str) -> list[str]:
    748:def round_lines(root: Path, base: str, now: str) -> dict[str, tuple[set, set]] | None:
    776:def loop_stop(
    804:def terms_reading(root: Path, folder: Path) -> tuple[dict[str, set[str]] | None, str | None]:
    825:def terms_stop(root: Path, folder: Path, k: int, ask: dict) -> str | None:
    844:def open_train_round(
    898:def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
    911:def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    948:def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    968:def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    1070:def patch_unamended(root: Path, folder: Path) -> list[int]:
    1082:def patch_amended(root: Path, folder: Path) -> list[int]:

### Call 15

Command:
    sed -n 1,56p plugins/factory/scripts/patch_round.py; sed -n 174,182p plugins/factory/scripts/patch_round.py; sed -n 374,540p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
                    unread.append(role)
                    problems += said
            if again := [r for r in unread if r in mended_]:
                return stop(f"the {', '.join(again)} reply still won't read after its mend", problems)
            if unread:
                return {**out, "next": "mend", "mend": unread, "problems": problems}
            reviews = patch_reviews(folder, k, roles)
            asked = sum(len(r["changes"]) for r in reviews.values() if r["verdict"] == "CHANGES")
            if asked:
                num = folder.name.split("-")[0]
                return stop(f"the review asked for {asked} change(s): /sdlc-factory:build {num} "
                            "offers them in the next patch round")  # fmt: skip
        return {**out, "next": "done"}


    def _train_verdicts(
        root: Path, folder: Path, cfg: dict, out: dict, ask: dict, attempts: list[dict],
        built: str | None, mended_: set[str], stop,
    ) -> dict:  # fmt: skip
        """`patch_verdicts()` for a round a landing train opened (581 R6–R8, R12, R13), once its

### Call 16

Command:
    grep -n "^BUILT_RE\|^def unfenced_lines\|^def built_lines" -A14 scripts/run_records.py | head -60; grep -n "^def patch_asks" -A40 plugins/factory/scripts/factory.py | head -50
Exit: 0
Stages: 0 0
Output:
    4556-        for record, state in (("stop", "stopped"), ("aside", "aside")):
    4557-            path = patch_path(folder, k, record)
    4558-            if vouched(root, folder, path):
    4559-                lines = path.read_text(encoding="utf-8").splitlines()
    4560-                why = next(
    4561-                    (m.group(1) for x in lines if (m := run_records.PATCH_WHY_RE.match(x))), None
    4562-                )
    4563-                return {"round": k, "state": state, "why": why or "no WHY: line"}
    4564-        return {"round": k, "state": "running", "why": None}
    4565-    return None
    4566-
    4567-
    4568-def done_patches(root: Path, folder: Path) -> set[int]:
    4569-    """The patch rounds that ended `done`: a vouched ask record and a vouched done record."""
    4570-    return {
    4571-        k
    4572-        for k in patch_rounds(folder)
    4573-        if vouched(root, folder, patch_path(folder, k, "ask"))
    4574-        and vouched(root, folder, patch_path(folder, k, "done"))
    4575-    }

### Call 17

Command:
    grep -n "^def read_patch_ask" -A30 plugins/factory/scripts/factory.py; grep -n "def built_lines" -A15 scripts/run_records.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    4514-            continue
    4515-        if m := run_records.PATCH_TERMS_RE.match(line):
    4516-            out["terms"].setdefault(m.group(1), set()).add(m.group(2))
    4517-            continue
    plugins/factory/scripts/factory.py:4578:def built_lines(folder: Path, done: set[int]) -> tuple[dict[str, int], set[str]]:
    plugins/factory/scripts/factory.py-4579-    """Every unfenced `- BUILT: D<n>` line the builder wrote (`unfenced_lines()`): by id, the newest
    plugins/factory/scripts/factory.py-4580-    loop round whose report (`build/round-<R>.md`) holds one, and the ids the report of a patch
    plugins/factory/scripts/factory.py-4581-    round in `done` (`build/patch-<k>.md`) holds (R15): a running or stopped round's builds
    plugins/factory/scripts/factory.py-4582-    nothing yet."""
    plugins/factory/scripts/factory.py-4583-    rounds: dict[str, int] = {}
    plugins/factory/scripts/factory.py-4584-    patched: set[str] = set()
    plugins/factory/scripts/factory.py-4585-    for path in (folder / "build").glob("*.md"):
    plugins/factory/scripts/factory.py-4586-        m, p = (
    plugins/factory/scripts/factory.py-4587-            re.fullmatch(r"round-(\d+)\.md", path.name),
    plugins/factory/scripts/factory.py-4588-            run_records.PATCH_REPORT_RE.match(path.name),
    plugins/factory/scripts/factory.py-4589-        )
    plugins/factory/scripts/factory.py-4590-        if not (m or (p and int(p.group(1)) in done)):
    plugins/factory/scripts/factory.py-4591-            continue
    plugins/factory/scripts/factory.py-4592-        for line in run_records.unfenced_lines(path.read_text(encoding="utf-8", errors="replace")):
    plugins/factory/scripts/factory.py-4593-            if b := run_records.BUILT_RE.match(line):

### Call 18

Command:
    grep -n "setattr(factory, \"_claude\"" tests/*.py | head; grep -n "def as_the_person" -A10 tests/conftest.py
Exit: 0
Output:
    tests/test_autopilot.py:2581:    monkeypatch.setattr(factory, "_claude", claude)
    tests/test_autopilot.py:2711:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
    tests/test_autopilot.py:2789:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Done.\n"], None, None))
    tests/test_autopilot.py:4233:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
    tests/test_evidence_record.py:240:    monkeypatch.setattr(factory, "_claude", run)
    tests/test_factory_agent.py:1176:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1204:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    tests/test_factory_agent.py:1763:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    tests/test_factory_agent.py:2028:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    361:def as_the_person(monkeypatch) -> None:
    362-    """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
    363-    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    364-    running the suite would see the person's write refused. Named, never autouse: a test of that
    365-    refusal sets the variable itself and still sees it."""
    366-    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    367-
    368-
    369-def _factory_scripts() -> list[ModuleType]:
    370-    """Every copy of `factory.py` the test modules loaded by path: those with a
    371-    `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""

### Call 19

Command:
    sed -n 1160,1215p tests/test_factory_agent.py; sed -n 6834,6845p plugins/factory/scripts/factory.py; sed -n 6889,6900p plugins/factory/scripts/factory.py;  sed -n 6981,6995p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for shape in evidence_redact(root):
            text = shape.sub(evidence.REDACTED, text)
        return text


    def _own_folder(text: str, name: str) -> str:
        """`text` with each citation of the change's own folder by its bare number, `work/NNN`,
        `work/NNN/…` or the glob `work/NNN*`, written as its full name `work/NNN-slug`, which the
        repo's own scan accepts in a committed record. Another change's number, a longer one and a
        citation already followed by `-` are left as they are, as is `work/NNN*x`: the `*` is taken
        possessively, never backtracked off for the lookahead to pass on it."""
        number = name.split("-", 1)[0]
        return re.sub(rf"\bwork/{re.escape(number)}\*?+(?![\w-])", f"work/{name}", text)


    # ---------------------------------------------------------------- the machine's pool (355)
    # The code is `machine_pool.py`'s, its docstring the rules; its constants stay here, for the pins.

    # The machine's pool (355): each of `[machine] slots` is a lock on a file of its own in the git
    # common dir, which every worktree shares and no `git status` shows; never `sdlc.py`'s

### Call 20

Command:
    sed -n 968,1070p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
            told = factory.prompt_part(
                "land-arbitrate", "patch", round=k, base=ask["base"], paths=listed
            )
            return head + told + "\n" + "\n".join(asked), where / factory.run_records.VERIFIED, False
        if role == "arbiter":
            # Its `verified.md` that won't read, as a landing round's `land-mend` tells it (614 R12).
            rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
            gone = [p for p in v["problems"] if p.startswith(rel)]
            told = factory.prompt_part("mend", "arbitrate", problems="; ".join(gone))
            return told, where / factory.run_records.VERIFIED, False
        reply = report if role == "builder" else where / f"{role}.md"
        told = (
            factory.reviewer_told(v["problems"], folder, reply)
            if role != "builder"
            else factory.evidence_mend(v["problems"], reply.relative_to(folder).as_posix())
        )
        return told, reply, False


    def patch_unamended(root: Path, folder: Path) -> list[int]:

### Call 21

Command:
    grep -n "^import test_\|^from factory_helpers" tests/test_factory_agent.py tests/test_land.py tests/test_machine.py | head; tail -30 tests/test_factory_agent.py
Exit: 0
Output:
            assert code == 0, out
            assert record.read_text(encoding="utf-8").startswith(want), reply
            assert factory.vouched(root, folder, record), reply


    @pytest.mark.portable
    def test_a_rework_s_skip_lines_write_no_panel_record(tmp_path, capsys, monkeypatch):
        """569 R2, R7: only the build task writes a panel record; a rework's report with skip lines
        leaves round 1's record as it was and writes none for round 2."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _prompts(monkeypatch, "Built it.\n")
        assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
        first = (folder / "build" / "round-1.panel.md").read_text(encoding="utf-8")
        _kept(root, 1)
        _prompts(monkeypatch, SKIPS)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
        assert code == 0 and out["to"].endswith("build/round-2.md"), out
        assert not (folder / "build" / "round-2.panel.md").exists()
        assert (folder / "build" / "round-1.panel.md").read_text(encoding="utf-8") == first

### Call 22

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    # ---------------------------------------------------------------- 660: a builder's own report

    OWN_REPORT = (
        "Patched the flag.\n\n- BUILT: D1: paged at 100\n- BUILT: D2: logged it\n\n"
        "## Evidence\n\n`uv run pytest -q tests/test_drafts.py`: 3 passed.\n"
    )


    def _patch_open(tmp_path: Path, capsys) -> tuple[Path, Path]:
        """Change 008 at `stage: test` with patch round 1 open on D1 and D2, the builder at `build`."""
        import test_patch_round as patches

        ledger = patches.LEDGER + "- [x] D2 (test round 1, default): Log it? → decided: yes\n"
        root = patches._ready(tmp_path, ledger)
        assert patches._patch(root, capsys)[0] == 0
        return root, patches._folder(root)


    def _writes(monkeypatch, target: Path, text: str | None, replies: list[str], add: bool = False):
        """A session that writes `text` to `target` itself (added after what it held, with `add`),
        then replies `replies`, as `_claude()` gives them."""

        def session(argv, cwd):
            if text is not None:
                before = target.read_text(encoding="utf-8") if add and target.exists() else ""
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(before + text, encoding="utf-8", newline="\n")
            return 0, replies, None, None

        monkeypatch.setattr(factory, "_claude", session)


    def test_a_builder_s_own_report_is_never_filed_over(tmp_path, capsys, monkeypatch, as_the_person):
        """660 R1, #658: a patch builder that writes `build/patch-1.md` itself and ends on a message
        pointing at it, or on a bullet summary naming evidence with no `## Evidence` heading, has its
        own report filed, both `BUILT` lines and the Evidence kept, never the closing message."""
        for i, closing in enumerate((
            "Report written to build/patch-1.md.",
            "- Patched the flag\n- Built D1 and D2\n- evidence: the tests passed",
        )):  # fmt: skip
            root, folder = _patch_open(tmp_path / str(i), capsys)
            target = factory.patch_path(folder, 1, "report")
            _writes(monkeypatch, target, OWN_REPORT, ["Reading the ask.", closing])
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
            assert code == 0, out
            filed = target.read_text(encoding="utf-8")
            assert "- BUILT: D1: paged at 100" in filed and "- BUILT: D2: logged it" in filed, filed
            assert "## Evidence" in filed and closing not in filed, filed
            assert out["own_report"] is True, out


    def test_an_appended_report_the_builder_wrote_is_filed_once(
        tmp_path, capsys, monkeypatch, as_the_person
    ) -> None:
        """660 R2: a `patch-fix` session that adds its own report after the text the target held as
        it started has it filed once, after that text, never repeated, the closing message never
        added."""
        root, folder = _patch_open(tmp_path, capsys)
        target = factory.patch_path(folder, 1, "report")
        earlier = "Patched.\n- BUILT: D1: paged\n- BUILT: D2: logged\n\n## Evidence\n\nRan it.\n"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(earlier, encoding="utf-8")
        monkeypatch.setattr(
            factory.patch_round, "patch_verdicts",
            lambda root, folder, cfg: {"next": "fix", "recorded": False, "round": 1, "train": False,
                                       "missing": [], "mend": [], "problems": []},
        )  # fmt: skip
        added = "\nFixed the red gate.\n\n## Evidence\n\n`./check.sh`: green.\n"
        _writes(monkeypatch, target, added, ["Done: see build/patch-1.md."], add=True)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-fix", "builder", None)
        assert code == 0, out
        filed = target.read_text(encoding="utf-8")
        assert filed.startswith(earlier) and filed.count("Fixed the red gate.") == 1, filed
        assert "Done: see" not in filed and out["own_report"] is True, filed


    def test_the_session_s_write_is_kept_only_when_no_reply_holds_evidence(
        tmp_path, capsys, monkeypatch, as_the_person
    ) -> None:
        """660 R3: a reply holding `## Evidence` beats the file; a target the session didn't change,
        or one it wrote without `## Evidence`, files the last reply; a reviewer's target is never read
        this way."""
        root, folder = _patch_open(tmp_path, capsys)
        target = factory.patch_path(folder, 1, "report")
        said = "Patched it.\n- BUILT: D1: x\n- BUILT: D2: y\n\n## Evidence\n\nRan it.\n"
        cases = (
            (OWN_REPORT, [said, "Done."], said),  # a reply holding evidence wins
            (None, ["Done."], "Done.\n"),  # the session wrote nothing
            ("Notes, no evidence.\n", ["Done."], "Done.\n"),  # written without `## Evidence`
        )
        for text, replies, want in cases:
            target.unlink(missing_ok=True)
            _writes(monkeypatch, target, text, replies)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
            assert code == 0, out
            assert target.read_text(encoding="utf-8") == want, (text, replies)
            assert not out.get("own_report"), out
        # Bytes as the session found them are no write of its own, even holding `## Evidence`.
        target.write_text(OWN_REPORT, encoding="utf-8")
        _writes(monkeypatch, target, None, ["Done."])
        assert factory.own_report(OWN_REPORT.encode(), target, False, "builder", "patch") is None
        # A reviewer's target is never read this way, whatever it holds.
        target.write_text(OWN_REPORT, encoding="utf-8")
        assert factory.own_report(None, target, False, "code", "patch-review") is None
        assert factory.own_report(None, target, False, "builder", "patch") == OWN_REPORT


    def test_a_kept_report_is_redacted_as_a_reply_is(tmp_path, capsys, monkeypatch, as_the_person):
        """660 R4: a kept write passes `_own_folder()`, `_placeholders()` and `_host_redacted()` as a
        reply does, and `agent` says it was the session's own (`own_report`)."""
        root, folder = _patch_open(tmp_path, capsys)
        target = factory.patch_path(folder, 1, "report")
        machine = f"Ran it in {root}/src and read .sdlc/work/<008> for it.\n\n"
        _writes(monkeypatch, target, machine + OWN_REPORT, ["See the report."])
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
        assert code == 0 and out["own_report"] is True, out
        filed = target.read_text(encoding="utf-8")
        assert str(root) not in filed and f"{factory.CLONE_MARK}/src" in filed, filed
        assert f".sdlc/work/{NAME} for it" in filed, filed
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "own_report or own_ or appended_report or session_s_write or kept_report" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
        def test_a_kept_report_is_redacted_as_a_reply_is(tmp_path, capsys, monkeypatch, as_the_person):
            """660 R4: a kept write passes `_own_folder()`, `_placeholders()` and `_host_redacted()` as a
            reply does, and `agent` says it was the session's own (`own_report`)."""
            root, folder = _patch_open(tmp_path, capsys)
            target = factory.patch_path(folder, 1, "report")
            machine = f"Ran it in {root}/src and read .sdlc/work/<008> for it.\n\n"
            _writes(monkeypatch, target, machine + OWN_REPORT, ["See the report."])
            code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
    >       assert code == 0 and out["own_report"] is True, out
    E       AssertionError: {'refusals': ['no builder session to resume: run --task build first']}
    E       assert (1 == 0)

    tests/test_factory_agent.py:2798: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_builder_s_own_report_is_never_filed_over
    FAILED tests/test_factory_agent.py::test_an_appended_report_the_builder_wrote_is_filed_once
    FAILED tests/test_factory_agent.py::test_the_session_s_write_is_kept_only_when_no_reply_holds_evidence
    FAILED tests/test_factory_agent.py::test_a_kept_report_is_redacted_as_a_reply_is
    4 failed, 13 passed, 161 deselected in 3.64s

### Call 23

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "never_filed_over or appended_report or session_s_write or kept_report" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E
    E         Ran it.
    E
    E         Fixed the red gate.
    E
    E         ## Evidence
    E
    E         `./check.sh`: green.
    E
    E         Done: see build/patch-1.md.
    E
    E       assert ('Done: see' not in 'Patched.\n-...atch-1.md.\n'
    E
    E         'Done: see' is contained here:
    E           : green.
    E
    E           Done: see build/patch-1.md.
    E         ? +++++++++)
    tests/test_factory_agent.py:2759: AssertionError
    E       AttributeError: module 'factory_under_test' has no attribute 'own_report'

### Call 24

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "never_filed_over or appended_report or session_s_write or kept_report" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'CLONE_MARK'
    tests/test_factory_agent.py:2803: AttributeError
    1 failed, 3 passed, 174 deselected in 1.21s

### Call 25

Command:
    grep -n "CLONE_MARK\|^HOME_MARK\|^TMP_MARK" plugins/factory/scripts/factory.py | head -5
Exit: 0
Stages: 0 0
Output:
    6836:    `CLONE_MARK`, then the home directory as `HOME_MARK` and the temp directory as `TMP_MARK`: in
    6848:    text = run_records._through_links(run_records._marked(text, main, run_records.CLONE_MARK), main)
    6849:    text = run_records._marked(text, root, run_records.CLONE_MARK)
    6859:            for m in (run_records.CLONE_MARK, run_records.HOME_MARK, run_records.TMP_MARK)

### Call 26

Command:
    perl -0pi -e 's/f"\{factory\.CLONE_MARK\}\/src"/f"{factory.run_records.CLONE_MARK}\/src"/' tests/test_factory_agent.py && uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "never_filed_over or appended_report or session_s_write or kept_report" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    4 passed, 174 deselected in 1.20s

### Call 27

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "never_filed_over or appended_report or kept_report" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
                "- Patched the flag\n- Built D1 and D2\n- evidence: the tests passed",
    E           assert ('- BUILT: D1: paged at 100' in 'Report written to build/patch-1.md.\n')
    E       assert (True and 0 == 1)
    E       assert ('/private/va...dacted0/repo' not in 'See the report.\n'
    3 failed, 175 deselected in 0.88s

### Call 28

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "appended_report or session_s_write" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert (True and 2 == 1)
    tests/test_factory_agent.py:2758: AssertionError
    E       AssertionError: assert 'Patched the flag.\n\n- BUILT: D1: paged at 100\n- BUILT: D2: logged it\n\n## Evidence\n\n`uv run pytest -q tests/test_drafts.py`: 3 passed.\n' is None
    E        +  where 'Patched the flag.\n\n- BUILT: D1: paged at 100\n- BUILT: D2: logged it\n\n## Evidence\n\n`uv run pytest -q tests/test_drafts.py`: 3 passed.\n' = <function own_report at 0x1096d1800>(b'Patched the flag.\n\n- BUILT: D1: pag
    E        +    and   b'Patched the flag.\n\n- BUILT: D1: paged at 100\n- BUILT: D2: logged it\n\n## Evidence\n\n`uv run pytest -q tests/test_drafts.py`: 3 passed.\n' = <built-in method encode of str object at 0x1095a7470>()
    E        +      where <built-in method encode of str object at 0x1095a7470> = 'Patched the flag.\n\n- BUILT: D1: paged at 100\n- BUILT: D2: logged it\n\n## Evidence\n\n`uv run pytest -q tests/test_drafts.py`: 3 passed.\n'.encode
    tests/test_factory_agent.py:2786: AssertionError
    2 failed, 176 deselected in 0.79s

### Call 29

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "session_s_write" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 177 deselected in 0.80s

### Call 30

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "session_s_write" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'VERDICT: PASS\n\nIt holds.\n' is None
    tests/test_factory_agent.py:2789: AssertionError
    1 failed, 177 deselected in 0.56s

### Call 31

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "kept_report" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E         `uv run pytest -q tests/test_drafts.py`: 3 passed.
    E       assert ('/private/va...dacted0/repo' not in 'Ran it in /... 3 passed.\n'
    tests/test_factory_agent.py:2804: AssertionError
    1 failed, 177 deselected in 0.41s

### Call 32

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_agent.py -k "never_filed_over or appended_report or session_s_write or kept_report or second_reply or holds_picks" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ......                                                                   [100%]
    6 passed, 172 deselected in 1.76s

### Call 33

Command:
    ls plugins/factory/prompts/ 2>/dev/null || find plugins/factory -name "mend.md"; grep -n "^def evidence_mend\|^PROMPT_PARTS\|^def mend_problems\|^def mend_causes\|^def prompt_part" plugins/factory/scripts/factory.py
Exit: 0
Output:
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    marshal.md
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
    9644:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    9795:def prompt_part(name: str, key: str, /, **values: object) -> str:
    11889:def mend_causes(role: str, problems: list[str]) -> list[str]:
    11903:def mend_problems(
    11917:def evidence_mend(problems: list[str], where: str) -> str:

### Call 34

Command:
    cat plugins/factory/prompts/mend.md; echo =====; cat plugins/factory/prompts/patch.md; echo ====; sed -n 9644,9660p plugins/factory/scripts/factory.py; grep -n '"mend": {\|"patch": {' -A12 plugins/factory/scripts/factory.py | sed -n 1,40p; sed -n 11889,11935p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def evidence_mend(problems: list[str], where: str) -> str:
        """The evidence mend's prompt for the reply at `where`, naming every problem found in it
        (those starting with its path), joined by `; `, and no other reply's. Neither part asks for a
        citation (642): a builder's is `evidence`, a behaviour check's, under `reviews/`, the
        `behaviour-evidence` part, which asks for its verdict line too (563)."""
        found = "; ".join(p for p in problems if p.startswith(where))
        if where.startswith("reviews/"):
            return prompt_part("mend", "behaviour-evidence", problems=found)
        return prompt_part("mend", "evidence", problems=found)


    def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
        """The landing's prompts: the builder, resumed, resolving the files a rebase left conflicted,
        or making the fix the person asked for at landing (`build/land-<n>.ask.md`); the resolver in a
        fresh session of its own (`train-resolve`), told every change in the train, its spec and its
        diff, for a conflict while stacking; a reviewer
        reading the change's diff from the commit the round rebased it onto (`_land_diff()`); the
        arbiter on what they asked for, against that diff. Each reply goes under
        `reviews/land-<n>/`, the builder's and the resolver's to `build/land-<n>.md`."""

### Call 35

Command:
    grep -n "^MEND_MARKERS" -A20 plugins/factory/scripts/factory.py; grep -rn "BUILT: D<n>" plugins/factory/prompts/ tests/test_prompts.py | head
Exit: 0
Stages: 0 0
Output:
    11882-    (NO_REASON, "no-reason"),
    11883-    (NO_RISK, "no-reason"), (UNRUN_MARK, "unrun"), ("holds no VERDICT", "verdict-lines"),
    11884-    (NO_CHANGE_LINE, "change-lines"),
    11885-    (evidence.RAN_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    11886-)  # fmt: skip
    11887-
    11888-
    11889-def mend_causes(role: str, problems: list[str]) -> list[str]:
    11890-    """The causes of a mend or reask of `role` answering `problems` (290 R3): each problem's
    11891-    `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
    11892-    and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
    11893-    order. Pure: `agent` records it in `runs/mend-causes`, which nothing in the run reads."""
    11894-    found = {
    11895-        "arbiter-answers"
    11896-        if role == "arbiter"
    11897-        else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")
    11898-        for p in problems
    11899-    } or {"other"}
    11900-    return [c for c in run_records.MEND_CAUSE_NAMES if c in found]
    plugins/factory/prompts/patch.md:10:This change is at stage: test, its decision made, and the person opened patch round ${round} on it: build what follows, editing only what it needs, and run no git command. The decision, spec.md and decisi

### Call 36

Command:
    cat >> tests/test_patch_round.py <<'EOF'


    # ---------------------------------------------------------------- 660: the BUILT lines


    def test_a_patch_report_without_its_built_lines_never_reaches_done(
        tmp_path, capsys, no_evidence_check
    ) -> None:
        """660 R5, #658: a round sent D1 and D2 whose report holds `- BUILT:` for D1 alone (D2 only
        inside a fence) names `mend` of the builder, its problem the report's path and D2; once the
        builder was mended, `stop` naming D2; a report with a line for each goes on as today."""
        ledger = LEDGER + "- [x] D2 (test round 1, default): Log it? → decided: no\n"
        root = _ready(tmp_path, ledger)
        folder = _folder(root)
        assert _patch(root, capsys)[0] == 0
        report = _report(root, 1, "D1")
        report.write_text(
            report.read_text(encoding="utf-8") + "\n```\n- BUILT: D2: quoted\n```\n", encoding="utf-8"
        )
        out = _verdicts(root, capsys)
        assert (out["next"], out["mend"]) == ("mend", ["builder"]), out
        [problem] = out["problems"]
        assert problem.startswith("build/patch-1.md: ") and "D2" in problem and "D1" not in problem
        assert factory.mend_causes("builder", out["problems"]) == ["other"]
        (folder / "runs").mkdir(exist_ok=True)
        (folder / factory.run_records.MENDED).write_text("builder patch-1\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert out["next"] == "stop" and "D2" in out["why"], out
        _report(root, 1, "D1", "D2")
        out = _verdicts(root, capsys)
        assert (out["next"], out["problems"]) == ("gate", []), out


    def test_the_built_mend_names_the_missing_answers(tmp_path, capsys, no_evidence_check) -> None:
        """660 R6: the builder's mend for a missing `- BUILT:` line is sent `prompts/mend.md`'s `built`
        part, naming each missing id and asking for the whole report again with a `- BUILT: D<n>:`
        line for each answer and `## Evidence`, never the `evidence` part."""
        ledger = LEDGER + "- [x] D2 (test round 1, default): Log it? → decided: no\n"
        root = _ready(tmp_path, ledger)
        folder = _folder(root)
        assert _patch(root, capsys)[0] == 0
        _report(root, 1)
        prompt, target, append = factory.patch_round._patch_task(root, folder, "patch-mend", "builder")
        assert target == factory.patch_path(folder, 1, "report") and append is False
        assert "D1, D2" in prompt and "- BUILT: D<n>: <what you built>" in prompt, prompt
        assert "## Evidence" in prompt and "reads none of your reply's lines" not in prompt, prompt
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "built_lines_never or built_mend" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('gate', []) == ('mend', ['builder'])
    tests/test_patch_round.py:1299: AssertionError
    tests/test_patch_round.py:1321: ValueError
    2 failed, 53 deselected in 0.45s

### Call 37

Command:
    python3 - <<'EOF'
    import re
    p = "plugins/factory/prompts/mend.md"
    s = open(p).read()
    s = s.replace("\n## behaviour-evidence\n", "\n## built\n\nYour report names no `- BUILT:` line for ${ids}, answers this patch round was given, so the script can't tell they were built: it reads only a line that starts with `- BUILT: D<n>`, never one inside a code fence. Reply again, the whole report, with one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, ending with ## Evidence saying what you ran and what it showed.\n\n## behaviour-evidence\n", 1)
    open(p, "w").write(s)
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    old = '"mend": {"evidence": "problems", "behaviour-evidence": "problems", "verdict": "",'
    assert old in s
    s = s.replace(old, '"mend": {"evidence": "problems", "built": "ids", "behaviour-evidence": "problems",\n                 "verdict": "",', 1)
    open(p, "w").write(s)
    EOF
    sed -n 9673,9678p plugins/factory/scripts/factory.py
Exit: 0
Output:
            "mend": {"evidence": "problems", "built": "ids", "behaviour-evidence": "problems",
                     "verdict": "",
                     "no-verdict": "", "no-change": "", "unrun": "", "decision": "",
                     "no-decision": "", "confirm": "problems", "reason": "", "risk": "problems",
                     "arbitrate": "problems"},
            "reask": {"builder": "rel round"},

### Call 38

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py 2>&1 | grep -E "^E  .*assert|^tests.*Error|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    tests/test_patch_round.py:528: KeyError
    E       assert ('mend', False) == ('stop', True)
    tests/test_patch_round.py:502: AssertionError
    E       assert ('mend', False) == ('stop', True)
    tests/test_patch_round.py:502: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])
    tests/test_patch_round.py:630: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])
    tests/test_patch_round.py:630: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])
    tests/test_patch_round.py:630: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])
    tests/test_patch_round.py:630: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])
    tests/test_patch_round.py:630: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])
    tests/test_patch_round.py:630: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])
    tests/test_patch_round.py:630: AssertionError
    E       assert ('mend', ['bu...1 was given']) == ('gate', [], [])

### Call 39

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py 2>&1 | grep -E "^FAILED|passed|failed"; git diff --stat
Exit: 0
Output:
    FAILED tests/test_patch_round.py::test_a_kept_line_is_offered_until_a_done_round_names_it
    FAILED tests/test_patch_round.py::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[hook-refused]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[never-run]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[no-evidence]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[no-exit]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[part-run]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[read-cited]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[red-run]
    FAILED tests/test_patch_round.py::test_a_patch_report_is_never_stopped_for_its_citations[refused]
    FAILED tests/test_patch_round.py::test_a_done_patch_builds_only_what_it_says_it_built
    FAILED tests/test_patch_round.py::test_a_patch_round_is_reviewed_by_the_roles_it_answers
    FAILED tests/test_patch_round.py::test_an_empty_or_gate_fault_patch_round_is_not_reviewed
    14 failed, 41 passed in 28.04s
     plugins/factory/prompts/mend.md        |   4 ++
     plugins/factory/scripts/factory.py     |  48 +++++++++++--
     plugins/factory/scripts/patch_round.py |  33 +++++++++
     tests/test_factory_agent.py            | 125 +++++++++++++++++++++++++++++++++
     tests/test_patch_round.py              |  46 ++++++++++++
     5 files changed, 251 insertions(+), 5 deletions(-)

### Call 40

Command:
    for t in test_a_patch_rounds_done_prints_what_landing_now_weighs test_a_kept_line_is_offered_until_a_done_round_names_it test_a_stopped_rounds_changes_outlive test_a_patch_round_is_reviewed_by_the_roles_it_answers test_an_empty_or_gate_fault_patch_round_is_not_reviewed; do grep -n "def $t" tests/test_patch_round.py; done; sed -n 380,560p tests/test_patch_round.py | grep -n "_report(\|_patch_report\|def test" 
Exit: 0
Output:
    513:def test_a_patch_rounds_done_prints_what_landing_now_weighs(
    541:def test_a_kept_line_is_offered_until_a_done_round_names_it(
    568:def test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them(
    1126:def test_a_patch_round_is_reviewed_by_the_roles_it_answers(
    1181:def test_an_empty_or_gate_fault_patch_round_is_not_reviewed(
    2:def test_patch_verdicts_walks_a_round_to_done_and_to_each_stop(
    13:    _report(root, 1, "D1")
    26:    _report(red, 1, "D1")
    52:        _report(one, 1, "D1")
    75:    _report(edited, 1, "D1")
    84:def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
    93:    _report(root, 1, "D1")
    113:    _report(root, k)
    129:    _report(root, k)
    134:def test_a_patch_rounds_done_prints_what_landing_now_weighs(
    145:    _report(root, 1)
    162:def test_a_kept_line_is_offered_until_a_done_round_names_it(

### Call 41

Command:
    sed -n 480,600p tests/test_patch_round.py
Exit: 0
Output:
            ended = {"round": k, "next": "stop", "why": "the review asked for 1 change(s)"}
            assert factory.patch_round._record_patch_end(root, folder, ended) is None

        assert _patch(root, capsys)[0] == 0
        asked_for(1, "a.py:1: say more")
        line, other = "patch-1: code: a.py:1: say more", "patch-3: code: b.py:2: say why"
        assert _patch(root, capsys)[1]["kept"] == [line]
        _stop_on_a_red_gate(root, capsys, 2)
        assert _start(root, capsys)[1]["patch"]["kept"] == [line]
        assert _patch(root, capsys)[1]["kept"] == [line]
        asked_for(3, "b.py:2: say why")
        assert _patch(root, capsys)[1]["kept"] == [other, line], "both rounds' own review changes"
        ask = factory.patch_path(folder, 4, "ask").read_text(encoding="utf-8")
        assert f"KEPT: {other}\nKEPT: {line}\n" in ask, ask
        _to_done(root, capsys, 4)
        assert _start(root, capsys)[1]["patch"]["kept"] == []


    @pytest.mark.portable
    def test_every_patch_step_has_a_readme_row() -> None:

### Call 42

Command:
    grep -n "_report(\(root\|red\|one\|edited\), [0-9k])" tests/test_patch_round.py; sed -n 1120,1240p tests/test_patch_round.py | grep -n "report\|_ready\|LEDGER\|def "
Exit: 0
Stages: 0 0
Output:
    1320:    _report(root, 1)
    2:    _report(root, 1)
    7:def test_a_patch_round_is_reviewed_by_the_roles_it_answers(
    13:    root = _ready(tmp_path / "raised", ledger=LEDGER + UI_ASKED)
    24:    words = _ready(tmp_path / "words", ledger=LEDGER + WORDS)
    31:    small = _ready(tmp_path / "small")
    37:def test_a_train_round_is_reviewed_by_its_kept_roles(
    47:    root = _ready(tmp_path)
    51:    (root / "tests" / "test_a.py").write_text("def test_a(): pass\n", encoding="utf-8")
    57:    (root / "tests" / "test_a.py").write_text("def test_a(): assert 1\n", encoding="utf-8")
    62:def test_an_empty_or_gate_fault_patch_round_is_not_reviewed(
    69:    empty = _ready(tmp_path / "empty")
    72:    _report(empty, 1)
    78:    train = _ready(tmp_path / "train-empty")
    83:    _report(train, 1)
    89:    red = _ready(tmp_path / "red")
    102:def test_a_due_round_on_a_sensitive_path_gets_a_security_read(
    109:    person = _ready(tmp_path / "person", extra=SENSITIVE_SRC)
    115:    unlisted = _ready(tmp_path / "unlisted", extra=SENSITIVE_SRC)
    121:    kept = _ready(tmp_path / "kept", extra=SENSITIVE_SRC)

### Call 43

Command:
    grep -n "^UI_ASKED\|^SENSITIVE_SRC" -A2 tests/test_patch_round.py; grep -n "def _train_round" -A25 tests/test_patch_round.py | grep -n "report"
Exit: 0
Stages: 0 0
Output:
    1103:UI_ASKED = "- [x] D2 (ui round 1, default): Grey the button? → decided: yes\n"
    1104-
    1105-
    --
    1218:SENSITIVE_SRC = '[review]\nsensitive = ["src/"]\n'
    1219-
    1220-
    3:796-    its report filed) and gated green: its reviewers next."""
    12:805-    _report(root, 1)

### Call 44

Command:
    grep -n "def test_the_built_mend_names" -A12 tests/test_patch_round.py | grep -n "_report(root, 1)"
Exit: 0
Stages: 0 0
Output:
    9:1323-    _report(root, 1)

### Call 45

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py 2>&1 | grep -E "^E  .*assert|^tests.*Error|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'mend' == 'done'
    tests/test_patch_round.py:670: AssertionError
    FAILED tests/test_patch_round.py::test_a_done_patch_builds_only_what_it_says_it_built
    1 failed, 54 passed in 32.26s

### Call 46

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "only_what_it_says or built_lines_never or built_mend" 2>&1 | grep -E "^E  .*assert|^tests.*Error|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 52 deselected in 1.22s

### Call 47

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "built_lines_never" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('gate', []) == ('mend', ['builder'])
    tests/test_patch_round.py:1305: AssertionError
    1 failed, 54 deselected in 0.25s

### Call 48

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "built_lines_never" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('mend' == 'stop'
    tests/test_patch_round.py:1312: AssertionError
    1 failed, 54 deselected in 0.37s

### Call 49

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "built_mend" 2>&1 | grep -E "^E  .*assert|^tests.*Error|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('D1, D2' in "The script can't accept your evidence: build/patch-1.md: names no - BUILT: line for D1, D2, answers patch round 1 was...ur report rests on, then reply again, the whole reply, ending with ## Evidence saying what
    tests/test_patch_round.py:1329: AssertionError
    1 failed, 54 deselected in 0.22s

### Call 50

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "built_mend or built_lines_never" 2>&1 | tail -1; grep -n "patch\b\|\"patch\"" tests/test_prompts.py | head -20
Exit: 0
Stages: 0 0
Output:
    89:    def __init__(self, tmp_path: Path, monkeypatch) -> None:
    94:        self.mp = monkeypatch
    98:        mp = monkeypatch
    521:def _patch(
    524:    """456 R11: a patch round's prompts, each at the step `patch-verdicts` names, round 1 sent an
    537:    c.write("decisions.md", "# Decisions\n\n- [x] R1 (person, patch): name the flag keep_drafts\n")
    552:    return _patch(c, "patch", "builder", ask=TRAIN_PAIRED_ASK, train=True)
    557:    c.write("reviews/patch-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
    559:    return _patch(c, "patch-arbitrate", "arbiter", ask=TRAIN_GATE_ASK, train=True, review=review)
    720:    "patch": lambda c: _patch(c, "patch", "builder"),
    721:    "patch-fix": lambda c: _patch(c, "patch-fix", "builder"),
    722:    "patch-review": lambda c: _patch(c, "patch-review", "code"),
    723:    "patch-train": lambda c: _patch(c, "patch", "builder", ask=TRAIN_GATE_ASK, train=True),
    724:    "patch-paired": _patch_paired,
    725:    "patch-review-train": lambda c: _patch(
    726:        c, "patch-review", "code", ask=TRAIN_KEPT_ASK, train=True, next="check"
    728:    "patch-arbitrate": _patch_arbitrate,
    729:    "patch-mend-builder": lambda c: _patch(
    730:        c, "patch-mend", "builder", ("build/patch-1.md: `npm test` has no `exit:` line",)
    732:    "patch-mend-verdict": lambda c: (

### Call 51

Command:
    sed -n 1,60p tests/test_prompts.py | grep -n "SNAP\|UPDATE\|environ\|golden\|\.txt\|json" ; grep -n "UPDATE\|environ.get" tests/test_prompts.py | head
Exit: 0
Stages: 0 0
Output:
    8:writing them, never passing for a checked one (502 R14). The golden test runs against any copy of
    19:import json
    29:UNDER_TEST = os.environ.get("SDLC_FACTORY_UNDER_TEST")
    29:UNDER_TEST = os.environ.get("SDLC_FACTORY_UNDER_TEST")
    778:    record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))

### Call 52

Command:
    sed -n 1,18p tests/test_prompts.py; sed -n 770,800p tests/test_prompts.py
Exit: 0
Output:
    def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
        """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
        matches passes and one that differs fails."""
        path = tmp_path / "prompts" / "case.txt"
        with pytest.raises(pytest.fail.Exception, match="recorded case.txt: review it in the diff"):
            _check_recorded("the prompt\n", path, True)
        assert path.read_text(encoding="utf-8") == "the prompt\n"
        _check_recorded("the prompt\n", path, False)
        with pytest.raises(AssertionError):
            _check_recorded("another prompt\n", path, False)


    def test_every_recorded_copy_is_a_case() -> None:
        """A recorded copy no case renders is a branch the golden test no longer covers."""
        assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)


    # ---------------------------------------------------------------- the files themselves

### Call 53

Command:
    python3 - <<'EOF'
    p = "plugins/factory/prompts/patch.md"
    s = open(p).read()
    old_main = "Report what you built in ${rel}/build/patch-${round}.md's reply, with one `- BUILT: D<n>: <what you built>` line for each answer below that the code now follows, and end it with ## Evidence.\n\n## answers"
    assert old_main in s
    s = s.replace(old_main, "Report what you built in ${rel}/build/patch-${round}.md's reply, and end it with ## Evidence.\n\n## answers", 1)
    old_ans = "The person answered these in decisions.md, and the build doesn't follow them yet:${answers}Build each as answered."
    assert old_ans in s
    s = s.replace(old_ans, "The person answered these in decisions.md, and the build doesn't follow them yet:${answers}Build each as answered, and give your report one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, never inside a code fence: the round ends only once each answer has one.", 1)
    open(p, "w").write(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "matches_its_recorded" 2>&1 | grep -E "recorded |passed|failed" | head; git diff --stat tests/prompts/
Exit: 0
Output:
            """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
            """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    >           pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
    E           Failed: recorded approve.txt: review it in the diff, then run again unrecorded
            """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
            """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    >           pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
    E           Failed: recorded approve-autopilot.txt: review it in the diff, then run again unrecorded
     tests/prompts/patch.txt | 4 ++--
     1 file changed, 2 insertions(+), 2 deletions(-)

### Call 54

Command:
    git diff tests/prompts/ | cat; git status --short tests/prompts | head; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    diff --git a/tests/prompts/patch.txt b/tests/prompts/patch.txt
    index 90cf3ffe..5254b703 100644
    --- a/tests/prompts/patch.txt
    +++ b/tests/prompts/patch.txt
    @@ -1,6 +1,6 @@
    -Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. This change is at stage: test, its decision made, and the person opened patch round 1 on it: build what follows, editing only what it needs, and run no git command. The decisio
    +Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. This change is at stage: test, its decision made, and the person opened patch round 1 on it: build what follows, editing only what it needs, and run no git command. The decisio
     D1: Page at 50? → 100
    -Build each as answered. A review kept these changes, each `<round>: <role>: <change>`:
    +Build each as answered, and give your report one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, never inside a code fence: the round ends only once each answer has one. A review kept these changes, each `<roun
     land-1: code: src/a.py:1: x
     Make each. The person's words for this round, R1: name the flag keep_drafts

     M tests/prompts/patch.txt
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    1 failed, 114 passed in 0.92s

### Call 55

Command:
    sed -n 521,550p tests/test_prompts.py; sed -n 726,740p tests/test_prompts.py
Exit: 0
Output:
            "outcome": "acted",
            "kind": "FAULT",
            "faults": ["007-keep-tabs", NAME],
            "proofs": {"007-keep-tabs": ["FAIL tests/test_tabs.py::test_keep - assert 1 == 2"]},
        }
            c, "patch-review", "code", ask=TRAIN_KEPT_ASK, train=True, next="check"
        ),
        "patch-arbitrate": _patch_arbitrate,
        "patch-mend-builder": lambda c: _patch(
            c, "patch-mend", "builder", ("build/patch-1.md: `npm test` has no `exit:` line",)
        ),
        "patch-mend-verdict": lambda c: (
            c.write("reviews/patch-1/code.md", "It looks fine to me.\n"),
            _patch(c, "patch-mend", "code", ("reviews/patch-1/code.md: no verdict reads",)),
        )[1],
        # 216 R20: under autopilot alone, the spec-writer, builder and approver are asked for the
        # contracts they'd break or relax; and autopilot's own two agents, the planner and the
        # intent-writer, each told its brief.
        "spec-autopilot": lambda c: _autopilot(c, "spec", _state(next="spec"), "spec-writer"),
        "build-autopilot": lambda c: _autopilot(c, "build", _state(), "builder"),

### Call 56

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "patch_mend_built" 2>&1 | grep -E "recorded |passed|failed" | tail -2; cat tests/prompts/patch-mend-built.txt; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Stages: 1 0
Output:
    [31m[bat error][0m: 'tests/prompts/patch-mend-built.txt': No such file or directory (os error 2)
    2 failed, 114 passed in 0.94s

### Call 57

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-mend-built]" 2>&1 | grep -E "^E |passed|failed" | tail -4; command cat tests/prompts/patch-mend-built.txt; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    E           Failed: recorded patch-mend-built.txt: review it in the diff, then run again unrecorded
    1 failed in 0.11s
    Your report names no `- BUILT:` line for D1, answers this patch round was given, so the script can't tell they were built: it reads only a line that starts with `- BUILT: D<n>`, never one inside a code fence. Reply again, the whole report,

### Call 58

Command:
    grep -n "^def read_only_command\|^def _path_refusal\|^READ_ONLY_PROGRAMS\|^READ_ONLY\b\|^ACCEPT_PROGRAMS" -A30 plugins/factory/scripts/landing.py | head -120
Exit: 0
Stages: 0 0
Output:
    2386-    symlink out met by a program walking the tree itself is refused only by the grep flags above,
    2387-    grep being the one program on the list that can follow a link as it recurses. `text` must pass
    2388-    read both ways, its comments left out as the shell does and then kept as text, so a comment
    2389-    hides no command and none makes a check pass that its words had refused (562). It never runs
    2390-    anything, and never judges intent: `cat .env` passes, which is why the approver reads it
    2391-    too."""
    2392-    parts, why = _simple_commands(text)
    2393-    if why:
    2394-        return why
    2395-    as_text, text_why = _simple_commands(text, comments=False)
    2396-    for part in parts + as_text:
    2397-        try:
    2398-            words = shlex.split(part, posix=True)
    2399-        except ValueError as e:
    2400-            return f"`{part.strip()}` can't be read: {e}"
    2401-        if not words:
    2402-            return "an empty command between separators"
    2403-        program = words[0]
    2404-        if program not in READ_ONLY_PROGRAMS:
    2405-            return f"`{program}` isn't a read-only program the list names"

### Call 59

Command:
    sh -ec "grep -A2 '^## answers\$' plugins/factory/prompts/patch.md | grep -qF -- '- BUILT: D<n>: <what you built>'; grep -A2 '^## main\$' plugins/factory/prompts/patch.md | grep -cF -- '- BUILT:' | grep -qx 0" && echo PASS; uv run --quiet --script scripts/sdlc.py --help 2>&1 | grep -o "accept[a-z-]*" | sort -u; uv run --quiet --script plugins/factory/scripts/factory.py --help 2>&1 | grep -oE "(precheck|accept|read-only)[a-z-]*" | sort -u
Exit: 0
Stages: 0 0 0
Output:
    PASS
    accept
    acceptance
    accept
    acceptance
    precheck
    read-only

### Call 60

Command:
    git show HEAD:plugins/factory/prompts/patch.md > /tmp/patch-base-660.md; sh -ec "grep -A2 '^## answers\$' /tmp/patch-base-660.md | grep -qF -- '- BUILT: D<n>: <what you built>'" ; echo "base exit: $?"; rm /tmp/patch-base-660.md; uv run --quiet --script plugins/factory/scripts/factory.py precheck --help 2>&1 | head -12
Exit: 0
Stages: 0 0
Output:
    base exit: 1
    usage: factory.py precheck [-h] id

    positional arguments:
      id

    options:
      -h, --help  show this help message and exit

### Call 61

Command:
    grep -n "def slot_free" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11003:def slot_free(script: str, root: Path, cwd: Path) -> bool:

### Call 62

Command:
    sed -n 10940,11075p plugins/factory/scripts/factory.py
Exit: 0
Output:
                               "-r"})  # fmt: skip


    def _script_words(script: str) -> list[str]:
        """`script`'s words, each `&&`, `|` or `;` a word of its own, and each word after `eval` read
        as a script of its own in its place; quoting that won't parse falls back to plain splitting."""
        try:
            lexer = shlex.shlex(script, posix=True, punctuation_chars=True)
            lexer.whitespace_split = True
            lexer.commenters = ""
            words = list(lexer)
        except ValueError:
            words = script.split()
        out: list[str] = []
        for i, word in enumerate(words):
            if i and words[i - 1] == "eval":
                out += [";", *_script_words(word), ";"]
            else:
                out.append(word)
        return out

### Call 63

Command:
    grep -n "^def _simple_commands" -A40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Stages: 0 0
Output:
    2342-            quote = ch
    2343-        elif ch in "|;\n" or text[i : i + 2] == "&&":
    2344-            step = 2 if text[i : i + 2] in ("&&", "||") else 1
    2345-            parts.append("")
    2346-            i += step
    2347-            continue
    2348-        elif ch in GLOBS and parts[-1].strip():
    2349-            # Past a command's first character: `[ -f x ]` is the one first word that is one.
    2350-            return [], f"an unquoted `{ch}`, which the shell expands"
    2351-        parts[-1] += ch
    2352-        i += 1
    2353-    if quote:
    2354-        return [], "a quote left open"
    2355-    return parts, None
    2356-
    2357-
    2358-def _path_refusal(word: str, checkout: Path) -> str | None:
    2359-    """Why `word`, a command's argument, reaches outside `checkout`: absolute, `~`, a `..`
    2360-    component, or an existing path that resolves outside it (a symlink out). None when it
    2361-    doesn't."""

### Call 64

Command:
    grep -n "def test_paths_are_judged_from_where_the_command_runs\|def test_any_other_sed_or_ls_holds_its_slot\|def _slot_free\|def test_.*slot_free\|slot_free(" tests/test_machine.py | head -30
Exit: 0
Stages: 0 0
Output:
    1853:        _every_slot_free(root, 6)
    1860:    _every_slot_free(root, 6)
    1863:def _every_slot_free(root: Path, slots: int) -> None:
    2354:def test_a_slot_free_read_never_enters_the_pool(tmp_path, capfd, monkeypatch) -> None:
    2368:def test_a_slot_free_read_runs_with_the_agents_room_full(tmp_path, capfd, monkeypatch) -> None:
    2396:def test_a_listed_read_is_slot_free(outcome, command) -> None:
    2448:def test_sed_by_line_number_and_ls_are_slot_free(outcome, command) -> None:
    2482:def test_any_other_sed_or_ls_holds_its_slot(outcome, command) -> None:
    2488:def test_paths_are_judged_from_where_the_command_runs(tmp_path, outcome) -> None:
    2556:def test_a_slot_free_read_comes_through_as_the_bare_command(
    2572:            assert factory.slot_free(script, root, Path())
    2580:def test_a_slot_free_reads_environment(tmp_path, monkeypatch) -> None:
    2611:def test_the_audit_counts_a_slot_free_read(tmp_path, monkeypatch) -> None:
    5529:    assert factory.slot_free(_tool(read), root, Path())

### Call 65

Command:
    sed -n 2375,2556p tests/test_machine.py
Exit: 0
Output:
        """560 R5: a comment's apostrophe can hide a later command, so a word starting `#` holds."""
        assert outcome(command) == "held"


    @pytest.mark.parametrize("error", [OSError, ValueError, RuntimeError])
    def test_an_error_while_judging_holds_the_slot(outcome, monkeypatch, error) -> None:
        """560 R5: a call the script fails to judge is held, never refused or run unheld."""

        def fail(*a):
            raise error("no")

        monkeypatch.setattr(factory.landing, "read_only_command", fail)
        assert outcome("cat README.md") == "held"


    @pytest.mark.parametrize(
        ("command", "code"),
        [("cat README.md", 0), ("grep -q nothing README.md", 1), ("cat README.md gone.txt", 1)],
    )
    def test_a_slot_free_read_comes_through_as_the_bare_command(

### Call 66

Command:
    grep -n "def outcome" -B3 -A40 tests/test_machine.py | head -60
Exit: 0
Stages: 0 0
Output:
    2340-            checkout, NAME, "normal", None, _tool(command) if script is None else script
    2341-        )
    2342-        return {0: "free", factory.COMMAND_BUSY_EXIT: "held"}[code]
    2343-
    2344-    return take
    2345-
    2346-
    2347-def _pool_files(root: Path) -> list[str]:
    2348-    """What the pool left in the git common dir (a hold, a ticket, its history, a slot's file)
    2349-    and in the change's `runs/`."""
    2350-    runs = root / ".sdlc" / "work" / NAME / "runs"
    2351-    return sorted(p.name for p in [*_common(root).glob("sdlc-factory-*"), *runs.iterdir()])
    2352-
    2353-
    2354-def test_a_slot_free_read_never_enters_the_pool(tmp_path, capfd, monkeypatch) -> None:
    2355-    """560 R1: `machine_slots()` is never entered for a slot-free read."""
    2356-    root = _pool(tmp_path, monkeypatch)
    2357-    monkeypatch.chdir(root)
    2358-
    2359-    def entered(*a, **k):

### Call 67

Command:
    cd /tmp && python3 -c "
    import os, stat, pathlib, tempfile
    f = tempfile.NamedTemporaryFile(delete=False); f.write(b'x'); f.flush()
    fd = os.open(f.name, os.O_RDONLY)
    p = f'/dev/fd/{fd}'
    print(p, pathlib.Path(p).resolve(), stat.S_ISREG(os.stat(pathlib.Path(p).resolve()).st_mode))
    os.unlink(f.name)
    "
Exit: 0
Output:
    /dev/fd/4 /dev/fd/4 True
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/660-reports-reads-and-fixed-nits

### Call 68

Command:
    python3 - <<'EOF'
    p = "tests/test_machine.py"
    s = open(p).read()
    for line in ('        "sed -n 5p ../outside/secret",\n', '        "sed -n 5p /etc/passwd",\n', '        "sed -n 5p out-link/secret",\n'):
        assert line in s
        s = s.replace(line, "", 1)
    old = '''    """560 R3: `sed` that isn't printing lines by number, any option after its script, and
        either naming a file that reaches outside the working directory."""'''
    new = '''    """560 R3: `sed` that isn't printing lines by number, or any option after its script, and
        either naming a path outside the working directory that isn't a regular file (660 R9)."""'''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''    """560 R4: relative paths from the working directory, the checkout or a folder in it; an
        absolute one passes only when it resolves inside that directory; `..` and a link out never."""
        checkout, src = tmp_path / "checkout", tmp_path / "checkout" / "src"
        for program in ("cat", "sed -n 1p", "ls", "grep -n one"):
            assert outcome(f"{program} {checkout}/src/a.py") == "free", program
            assert outcome(f"{program} {checkout}/in-link/a.py") == "free", program
            assert outcome(f"{program} src/a.py") == "free", program
            assert outcome(f"{program} {tmp_path}/outside/secret") == "held", program
            assert outcome(f"{program} {checkout}/out-link/secret") == "held", program
            assert outcome(f"{program} {checkout}/src/../README.md") == "held", program
            assert outcome(f"{program} src/../README.md") == "held", program
            assert outcome(f"{program} out-link/secret") == "held", program
            assert outcome(f"{program} a.py", here=src) == "free", program
            assert outcome(f"{program} {src}/a.py", here=src) == "free", program
            assert outcome(f"{program} {checkout}/README.md", here=src) == "held", program'''
    new = '''    """560 R4: relative paths from the working directory, the checkout or a folder in it; an
        absolute one passes only when it resolves inside that directory, and a `..` inside it never.
        A regular file outside it is read slot-free wherever it is, by an absolute path, a `..` or a
        link out (660 R8, which moved the outside cases from held)."""
        checkout, src = tmp_path / "checkout", tmp_path / "checkout" / "src"
        for program in ("cat", "sed -n 1p", "ls", "grep -n one"):
            assert outcome(f"{program} {checkout}/src/a.py") == "free", program
            assert outcome(f"{program} {checkout}/in-link/a.py") == "free", program
            assert outcome(f"{program} src/a.py") == "free", program
            assert outcome(f"{program} {tmp_path}/outside/secret") == "free", program
            assert outcome(f"{program} {checkout}/out-link/secret") == "free", program
            assert outcome(f"{program} {checkout}/src/../README.md") == "held", program
            assert outcome(f"{program} src/../README.md") == "held", program
            assert outcome(f"{program} out-link/secret") == "free", program
            assert outcome(f"{program} a.py", here=src) == "free", program
            assert outcome(f"{program} {src}/a.py", here=src) == "free", program
            assert outcome(f"{program} {checkout}/README.md", here=src) == "free", program'''
    assert old in s
    s = s.replace(old, new, 1)
    anchor = "def test_a_read_from_outside_the_checkout_holds_its_slot(tmp_path, outcome) -> None:"
    assert anchor in s
    add = '''READS = ("cat", "head -n 5", "tail -5", "grep -n one", "wc -l", "sed -n 1p", "ls -l")


    def test_a_read_of_a_regular_file_outside_the_checkout_is_slot_free(tmp_path, outcome) -> None:
        """660 R8: a slot-free read naming a regular file outside the folder it runs in takes no slot,
        by an absolute path, a relative one with `..` or a link out, for each program the rule reads,
        and `cat <log> | tail -5` peeking at a check's output under the test's own temp directory."""
        log = tmp_path / "check.log"
        log.write_text("one\\ntwo\\n", encoding="utf-8")
        for program in READS:
            for path in (f"{tmp_path}/outside/secret", "../outside/secret", "out-link/secret", log):
                assert outcome(f"{program} {path}") == "free", (program, path)
            assert outcome(f"{program} README.md {log}") == "free", program
        assert outcome(f"cat {log} | tail -5") == "free"


    def test_a_read_of_anything_but_a_regular_file_holds_its_slot(tmp_path, outcome) -> None:
        """660 R9: a path word that resolves under `/dev`, `/proc` or `/sys`, to a FIFO, a directory or
        a socket, to nothing that exists, or that starts `~`, still holds the call; a link to
        `/dev/zero` is judged by where it resolves."""
        import socket
        import tempfile

        outside = tmp_path / "outside"
        os.mkfifo(outside / "fifo")
        (outside / "zero").symlink_to("/dev/zero")
        short = Path(tempfile.mkdtemp(prefix="s", dir="/tmp"))
        sock = socket.socket(socket.AF_UNIX)
        sock.bind(str(short / "s"))
        held = ["/dev/zero", "/dev/null", "/proc/self/status", "/sys/kernel/mm", f"{outside}/fifo",
                "out-link/fifo", f"{outside}/zero", "out-link/zero", str(outside), "out-link",
                f"{outside}/gone", "../outside/gone", "~", "~/.profile", str(short / "s")]  # fmt: skip
        if sys.platform == "darwin":
            # A regular file stats as one through `/dev/fd/N` here, where Linux links it out of `/dev`.
            fd = os.open(outside / "secret", os.O_RDONLY)
            held.append(f"/dev/fd/{fd}")
        try:
            for program in READS:
                for path in held:
                    assert outcome(f"{program} {path}") == "held", (program, path)
        finally:
            sock.close()
            shutil.rmtree(short)
            if sys.platform == "darwin":
                os.close(fd)


    def test_the_acceptance_list_still_refuses_a_path_outside_the_checkout(tmp_path, outcome):
        """660 R10: `landing.read_only_command()` still refuses an absolute path, a `..` and a link out;
        a call holding an off-list program, a redirect, a substitution or a glob still holds its slot
        whatever files it names; and a word set aside never changes how the list reads a program or a
        flag."""
        checkout, secret = <redacted> / "checkout", tmp_path / "outside" / "secret"
        for word in (str(secret), "../outside/secret", "out-link/secret"):
            assert factory.landing.read_only_command(f"cat {word}", checkout), word
        for command in (f"python3 {secret}", f"cat {secret} | python3", f"cat {secret} > out.txt",
                        f"cat $(cat {secret})", f"cat {secret} `make`", f"cat {secret} *.md",
                        f"git {secret} log", f"git log --output {secret}", f"git log --output={secret}",
                        f"grep -R one {secret}", f"grep --dereference-recursive one {secret}",
                        f"sed -n 5p {secret} -i", f"sed -i 5p {secret}", f"ls -- -d {secret}x",
                        f"FOO=1 cat {secret}", f"/bin/cat {secret}"):  # fmt: skip
            assert outcome(command) == "held", command
    '''
    s = s.replace(anchor, add + "\n\n" + anchor, 1)
    open(p, "w").write(s)
    EOF
    head -40 tests/test_machine.py | grep -n "^import\|^from"
Exit: 0
Stages: 0 0
Output:
    3:from it, through the gate queue, and is told its share of the machine in `SDLC_CPUS`."""
    5:from __future__ import annotations
    7:import importlib.util
    8:import inspect
    9:import json
    10:import os
    11:import re
    12:import shlex
    13:import shutil
    14:import subprocess
    15:import sys
    16:import threading
    17:from contextlib import ExitStack, contextmanager, suppress
    18:from datetime import datetime, timedelta
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import (
    [This command modified 1 file you've previously read: tests/test_machine.py. Call Read before editing.]

### Call 69

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "regular_file or acceptance_list_still or paths_are_judged or any_other_sed" 2>&1 | grep -E "^E  .*assert|^tests.*Error|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           assert 'held' == 'free'
    E               assert 'held' == 'free'
    FAILED tests/test_machine.py::test_paths_are_judged_from_where_the_command_runs
    FAILED tests/test_machine.py::test_a_read_of_a_regular_file_outside_the_checkout_is_slot_free
    2 failed, 23 passed, 595 deselected in 1.68s

### Call 70

Command:
    grep -n "^import stat\|^import os" plugins/factory/scripts/factory.py; uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "regular_file or acceptance_list_still or paths_are_judged or any_other_sed or slot_free or listed_read or off_the_list or sed_by_line" 2>&1 | grep -E "^E  .*assert|^tests.*Error|^FAILED|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    128:import os
    134:import stat
    71 passed, 549 deselected in 3.03s

### Call 71

Command:
    python3 - <<'EOF'
    p = "tests/test_machine.py"
    s = open(p).read()
    old = '''    (outside / "zero").symlink_to("/dev/zero")
    '''
    new = '''    (outside / "zero").symlink_to("/dev/zero")
        # A `~` the shell expands to the home directory, never this link out of the checkout.
        (tmp_path / "checkout" / "~").symlink_to(outside, target_is_directory=True)
    '''
    assert old in s
    s = s.replace(old, new, 1)
    old = '''"~", "~/.profile", str(short / "s")]'''
    new = '''"~", "~/secret", str(short / "s")]'''
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "anything_but_a_regular" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 619 deselected in 1.25s

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "anything_but_a_regular" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E                   assert 'free' == 'held'
    1 failed, 619 deselected in 0.35s

### Call 73

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "anything_but_a_regular" 2>&1 | grep -E "^E  .*(assert|AssertionError)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E                   AssertionError: ('cat', '<tmp>/pytest-of-<user>/pytest-3716/test_a_read_of_anything_but_a_0/outside/fifo')
    E                   assert 'free' == 'held'
    1 failed, 619 deselected in 0.29s

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "anything_but_a_regular" 2>&1 | grep -E "^E  .*(assert|AssertionError)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E                   AssertionError: ('cat', '/dev/fd/12')
    E                   assert 'free' == 'held'
    1 failed, 619 deselected in 0.39s

### Call 75

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "paths_are_judged or acceptance_list_still" 2>&1 | grep -E "^E  .*(assert|AssertionError)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: cat
    E           assert 'free' == 'held'
    1 failed, 1 passed, 618 deselected in 0.37s

### Call 76

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "acceptance_list_still" 2>&1 | grep -E "^E  .*(assert|AssertionError)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: git <tmp>/pytest-of-<user>/pytest-3720/test_the_acceptance_list_still0/outside/secret log
    E           assert 'free' == 'held'
    1 failed, 619 deselected in 0.31s

### Call 77

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_machine.py -k "slot or read or sed or paths_are or list" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    232 passed, 388 deselected in 13.01s

### Call 78

Command:
    git grep -n -i "slot-free\|slot free\|takes no slot\|outside the checkout\|outside the working" -- plugins/factory/README.md plugins/factory/MACHINE.md docs/ README.md | grep -iv "^docs/FEATURES.md:.*acceptance" | head -40
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:662:the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. A slot-free read, a
    docs/REFERENCE.md:664:by line number or `ls`, takes no slot and never waits. Bash permission
    docs/REFERENCE.md:3642:a slot-free read and a UI review's screenshots) adds one row there as it lets its slots go, failed or
    docs/REFERENCE.md:3651:slot-free read adds a `command` row (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, a round gate's
    docs/REFERENCE.md:3657:from the `command` line, not the `agent` one. A `Close` commit made before slot-free reads were
    plugins/factory/MACHINE.md:28:call returns. A **slot-free read** books nothing and never waits: a call that only reads files in
    plugins/factory/MACHINE.md:33:run. The README's *Per-command slots* lists those cases, and says exactly what a slot-free read
    plugins/factory/README.md:590:  call its session runs, but for a slot-free read, for as long as it runs, not by the session while
    plugins/factory/README.md:669:  said*). A **slot-free read** is the exception: it
    plugins/factory/README.md:735:  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
    plugins/factory/README.md:796:  commands it ran. Per command, each Bash call but a slot-free read adds a `command` row
    plugins/factory/README.md:2159:holds a slot for, which is also told the weight it holds in `SDLC_MACHINE_HELD` (a slot-free read

### Call 79

Command:
    sed -n 658,668p docs/REFERENCE.md; echo ----; sed -n 26,36p plugins/factory/MACHINE.md; echo ----; sed -n 665,685p plugins/factory/README.md; git grep -n -i "slot-free\|slot free" docs/FEATURES.md | head
Exit: 0
Stages: 0 0
Output:
      (`sdlc-factory-command-stages-<key>.txt`, removed with the wrapper and any run's scratch file
      beside it), which changes nothing the command does and sets no shell option (*Shown, not
      said*). A **slot-free read** is the exception: it
      runs at once, taking no slot and waiting on neither slots nor memory (`slot_free()`). It is a
      call whose every simple command is on the read-only list a landing keeps for acceptance checks
      (`grep`, `cat`, `head`, `tail`, `wc`, `test`, `git log`, `git show`, `git diff` and the rest of
      `read_only_command()`'s), or `sed -n` printing lines by number (`sed -n '10,40p' <file>`), or
      `ls`, run in the session's checkout and naming no path outside the folder it runs in. One command
      off the list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole
      call holds its slot. It changes no permission: the rules have already decided the call. Anything
      else the harness runs that way
      (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
      nothing while it thinks. So a gate waits only behind commands that are running, never behind a
      session thinking. Admitted by measured fit, a command reserves what commands of its own size have
      used (`command_kind()`): a `suite` (`check.sh`, `factory.py check`, or `pytest` given no test path
      or `-n` above 1) what full runs used, a `remote` (a `check.sh` given `--remote`, or `factory.py
      check` where the base branch names `round_check` and `round_remote`) what remote runs used, and
      never the suite's, any other command what small ones used, about a core. A `remote` check that
      falls back runs here under a gate's hold of its own, which declares the cores it uses. Where
    docs/FEATURES.md:90:- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent

### Call 80

Command:
    python3 - <<'EOF'
    edits = {
    "docs/REFERENCE.md": [(
    """call that only reads inside the checkout with the commands a landing may run unattended, `sed -n`
    by line number or `ls`, takes no slot and never waits.""",
    """call that only reads with the commands a landing may run unattended, `sed -n` by line number or
    `ls`, inside the checkout or a regular file outside it, takes no slot and never waits; one naming
    anything under `/dev`, a FIFO or a directory outside the checkout still takes one.""")],
    "plugins/factory/MACHINE.md": [(
    """call that only reads files in
    the checkout, with `grep`, `cat`, `sed -n`, `ls`, `git diff` and the like, uses too little of the
    machine to be worth queueing for.""",
    """call that only reads files in
    the checkout, or a regular file outside it, with `grep`, `cat`, `sed -n`, `ls`, `git diff` and the
    like, uses too little of the machine to be worth queueing for; one naming `/dev`, a FIFO or a
    directory outside the checkout still books its slot.""")],
    "plugins/factory/README.md": [(
    """  `ls`, run in the session's checkout and naming no path outside the folder it runs in. One command
      off the list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole
      call holds its slot.""",
    """  `ls`, run in the session's checkout and naming no path outside the folder it runs in but a
      regular file (`_outside_file()`): `cat /tmp/<log> | tail -5` is free, while a path under `/dev`,
      `/proc` or `/sys`, a FIFO, a socket, a directory, a path that doesn't exist or one starting `~`
      outside it holds, and the acceptance checks' list itself stays as strict. One command off the
      list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole call
      holds its slot.""")],
    "docs/FEATURES.md": [(
    """a slot-free read (a call that only reads inside the checkout, by the acceptance checks' read-only list, `sed -n` by line number or `ls`)""",
    """a slot-free read (a call that only reads inside the checkout, or a regular file outside it, by the acceptance checks' read-only list, `sed -n` by line number or `ls`)""")],
    }
    for p, pairs in edits.items():
        s = open(p).read()
        for old, new in pairs:
            assert old in s, (p, old[:40])
            s = s.replace(old, new, 1)
        open(p, "w").write(s)
    EOF
    git diff --stat -- docs plugins/factory/*.md
Exit: 0
Output:
     docs/FEATURES.md           | 2 +-
     docs/REFERENCE.md          | 5 +++--
     plugins/factory/MACHINE.md | 5 +++--
     plugins/factory/README.md  | 9 ++++++---
     4 files changed, 13 insertions(+), 8 deletions(-)

### Call 81

Command:
    cat >> .sdlc/work/660-reports-reads-and-fixed-nits/checks.md <<'EOF'

    ## The docs say a read outside the checkout is slot-free

    R11: the factory README's *Per-command slots*, `MACHINE.md` and `REFERENCE.md` say a regular file
    outside the checkout is read slot-free and `/dev`, a FIFO or a directory is not; only rewording
    them back could fail this.

    ```sh
    grep -qzE 'outside[[:space:]]+the[[:space:]]+folder[[:space:]]+it[[:space:]]+runs[[:space:]]+in[[:space:]]+but[[:space:]]+a[[:space:]]+regular[[:space:]]+file' plugins/factory/README.md
    grep -qzE '`/proc`[[:space:]]+or[[:space:]]+`/sys`,[[:space:]]+a[[:space:]]+FIFO,[[:space:]]+a[[:space:]]+socket,[[:space:]]+a[[:space:]]+directory' plugins/factory/README.md
    grep -qzE 'or[[:space:]]+a[[:space:]]+regular[[:space:]]+file[[:space:]]+outside[[:space:]]+it,[[:space:]]+with' plugins/factory/MACHINE.md
    grep -qzE 'naming[[:space:]]+`/dev`,[[:space:]]+a[[:space:]]+FIFO[[:space:]]+or[[:space:]]+a[[:space:]]+directory' plugins/factory/MACHINE.md
    grep -qzE 'a[[:space:]]+regular[[:space:]]+file[[:space:]]+outside[[:space:]]+it,[[:space:]]+takes[[:space:]]+no[[:space:]]+slot' docs/REFERENCE.md
    grep -qzE 'anything[[:space:]]+under[[:space:]]+`/dev`,[[:space:]]+a[[:space:]]+FIFO[[:space:]]+or[[:space:]]+a[[:space:]]+directory' docs/REFERENCE.md
    ```
    EOF
    uv run --quiet --script plugins/factory/scripts/factory.py precheck 660 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    {
      "change": "660-reports-reads-and-fixed-nits",
      "refusals": [
        "660-reports-reads-and-fixed-nits has no decision the script reads yet"
      ]
    }

### Call 82

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20; grep -n "def cmd_accept" -A12 scripts/sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)
    4617:def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
    4618-    """Run a change's acceptance checks from its checkout root, each through `sh -c` under
    4619-    errexit (`ERREXIT`), so any command failing outside a test, a `||` or `&&` list or a `!`
    4620-    fails the check, and say which pass. A check passes when it exits 0 within its limit
    4621-    (`_limited()`) and leaves the working tree as it found it: ship commits that tree. One stopped
    4622-    at its limit is `timed_out`, and so is a run that only timeouts kept from passing (529). Each
    4623-    is told `SDLC_BASE` (`_accept_base()`, over any value inherited), or has it taken out when no
    4624-    base is found; a `base` that names no ancestor of `HEAD` is refused before any check runs.
    4625-    Never in ALLOW_RULES or a skill's allowed-tools, since an agent may have written the
    4626-    commands: a person sees them listed and answers a prompt first."""
    4627-    path = _one_change(root, ident)
    4628-    if path is None:
    4629-        return 1

### Call 83

Command:
    uv run --quiet --script scripts/sdlc.py accept 660 2>&1 | tail -20; python3 - <<'EOF'
    import importlib.util, sys, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("landing_t", "plugins/factory/scripts/landing.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    text = Path(".sdlc/work/660-reports-reads-and-fixed-nits/checks.md").read_text()
    for block in re.findall(r"```sh\n(.*?)```", text, re.S):
        print(repr(m.read_only_command(block, Path.cwd())))
    EOF
Exit: 0
Output:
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
      "base": "10b21abffc12f3731e1ba8bb2c3854b954652309",
      "problems": [],
      "warnings": [
        "checks.md: ## The patch answers part asks for BUILT lines: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }
    'an empty command between separators'
    'an empty command between separators'

### Call 84

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/660-reports-reads-and-fixed-nits/checks.md"
    s = open(p).read()
    old = """grep -A2 '^## answers$' plugins/factory/prompts/patch.md | grep -qF -- '- BUILT: D<n>: <what you built>'
    grep -A2 '^## main$' plugins/factory/prompts/patch.md | grep -cF -- '- BUILT:' | grep -qx 0
    """
    new = """grep -qzE '## answers[[:space:]]+The[[:space:]]+person[[:space:]]+answered[^#]*- BUILT: D<n>: <what you built>' plugins/factory/prompts/patch.md
    grep -czE '## main[[:space:]]+[^#]*- BUILT:' plugins/factory/prompts/patch.md | grep -qx 0
    """
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 660 2>&1 | grep -E '"passed"|warnings|checks.md' ; python3 - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("landing_t", "plugins/factory/scripts/landing.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    text = Path(".sdlc/work/660-reports-reads-and-fixed-nits/checks.md").read_text()
    for block in re.findall(r"```sh\n(.*?)```", text, re.S):
        print(repr(m.read_only_command(block.strip(), Path.cwd())))
    EOF
    git show HEAD:plugins/factory/prompts/patch.md > /tmp/patch-base-660.md; grep -czE '## main[[:space:]]+[^#]*- BUILT:' /tmp/patch-base-660.md; grep -qzE '## answers[[:space:]]+The[[:space:]]+person[[:space:]]+answered[^#]*- BUILT: D<n>: <what you built>' /tmp/patch-base-660.md; echo "answers on base: $?"; rm /tmp/patch-base-660.md
Exit: 0
Output:
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": [
        "checks.md: ## The patch answers part asks for BUILT lines: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
    None
    None
    1
    answers on base: 1

### Call 85

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/660-reports-reads-and-fixed-nits/checks.md"
    s = open(p).read()
    s = s.replace("[^#]*- BUILT: D<n>: <what you built>'", "[^#]*-[[:space:]]+BUILT:[[:space:]]+D<n>:[[:space:]]+<what[[:space:]]+you[[:space:]]+built>'", 1)
    s = s.replace("[^#]*- BUILT:' plugins", "[^#]*-[[:space:]]+BUILT:' plugins", 1)
    open(p, "w").write(s)
    EOF
    grep -n "BUILT" .sdlc/work/660-reports-reads-and-fixed-nits/checks.md; uv run --quiet --script scripts/sdlc.py accept 660 2>&1 | grep -E '"passed"|warnings|checks.md'
Exit: 0
Stages: 0 0
Output:
    13:## The patch answers part asks for BUILT lines
    15:R7: the sentence asking for a `- BUILT:` line moved from `prompts/patch.md`'s `main` part into its
    19:grep -qzE '## answers[[:space:]]+The[[:space:]]+person[[:space:]]+answered[^#]*-[[:space:]]+BUILT:[[:space:]]+D<n>:[[:space:]]+<what[[:space:]]+you[[:space:]]+built>' plugins/factory/prompts/patch.md
    20:grep -czE '## main[[:space:]]+[^#]*-[[:space:]]+BUILT:' plugins/factory/prompts/patch.md | grep -qx 0
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": [
        "checks.md: ## The patch answers part asks for BUILT lines: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"

### Call 86

Command:
    grep -n "greps a phrase in a" -B30 scripts/sdlc.py | grep -n "def \|re.compile\|if \|return" | head -30
Exit: 0
Stages: 0 0 0
Output:
    1:2080-        m = None if fenced else OPEN_ITEM_RE.match(line)
    2:2081-        if m:
    4:2083-    return out
    11:2090-SH_FENCE_RE = re.compile(r"^\s*(```|~~~)\s*sh\s*$")
    15:2094-CHECK_LIMIT_RE = re.compile(r"^Timeout:\s*(.*?)\s*$")
    22:2101-MERGE_BASE_RE = re.compile(r"(?<![\w-])merge-base(?![\w-])")

### Call 87

Command:
    grep -n "PHRASE\|line by line" scripts/sdlc.py | head; 
Exit: 0
Stages: 0 0
Output:
    2107:# A check grepping a phrase in a doc line by line fails on a rewrap, or, negated, can't fail
    2109:PHRASE_GREP_WARNING = (
    2110:    "greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't "
    2122:    `.md` file line by line: the grep names the file or reads it by `<`, or reads a pipe some
    2213:    doc line by line (`_greps_a_phrase()`), both said in one line, which never refuse.
    2274:                  (PHRASE_GREP_WARNING, _greps_a_phrase(blocks[0])))  # fmt: skip
    12695:# under the first rule it meets. A fixed order a person can argue with line by line, never a

### Call 88

Command:
    sed -n 2105,2175p scripts/sdlc.py
Exit: 0
Output:
            if words[0] in {"tr", "echo", "printf"}:  # joins the lines, or names a file unread
                fed = False
                continue
            if words[0] in {"grep", "egrep", "fgrep"}:
                files = _grep_phrase_files(words[1:])
                if files is not None and (any(_is_doc(f) for f in files) or (fed and not files)):
                    return True
            fed = fed or any(_is_doc(w) for i, w in enumerate(words) if words[i - 1 : i] != [">"])
        return False


    def _is_doc(word: str) -> bool:
        return word.lower().endswith(".md")


    def _grep_phrase_files(args: list[str]) -> list[str] | None:
        """The files a `grep` reads (a `<` redirect's included), when its pattern holds a phrase,
        else None."""
        patterns: list[str] = []
        rest: list[str] = []

### Call 89

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/660-reports-reads-and-fixed-nits/checks.md"
    s = open(p).read()
    s = s.replace("'## answers[[:space:]]+", "'##[[:space:]]answers[[:space:]]+", 1).replace("'## main[[:space:]]+", "'##[[:space:]]main[[:space:]]+", 1)
    open(p, "w").write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 660 2>&1 | grep -E '"passed"|warnings|checks.md'; git show HEAD:plugins/factory/prompts/patch.md > /tmp/patch-base-660.md; grep -czE '##[[:space:]]main[[:space:]]+[^#]*-[[:space:]]+BUILT:' /tmp/patch-base-660.md; grep -czE '##[[:space:]]main[[:space:]]+[^#]*-[[:space:]]+BUILT:' plugins/factory/prompts/patch.md; rm /tmp/patch-base-660.md
Exit: 0
Output:
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": []
    1
    0

### Call 90

Command:
    grep -n "def agent_findings\|def finding_pass\|^FINDING_HEAD_RE\|def cmd_carry\|agent_findings(" plugins/factory/scripts/*.py scripts/run_records.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:617:FINDING_HEAD_RE = re.compile(r"^## F(\d+)\.")
    plugins/factory/scripts/factory.py:619:# What a weighed nit's `Reason:` says when it isn't filed as one (`agent_findings()`): a later
    plugins/factory/scripts/factory.py:3385:def finding_pass(role: str, text: str) -> tuple[str, str]:
    plugins/factory/scripts/factory.py:5332:def cmd_carry(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:5335:    nit weighed `high` or `L` (`agent_findings()`'s `note`), as an unticked `- [ ]` line in
    plugins/factory/scripts/factory.py:5339:    `Reason:` (`agent_findings()`)."""
    plugins/factory/scripts/factory.py:5359:    wanted += [f"{i['role']}: {i['text']}" for i in agent_findings(rounds) if i["note"]]
    plugins/factory/scripts/factory.py:5384:def agent_findings(rounds: list[dict]) -> list[dict]:
    plugins/factory/scripts/factory.py:5549:    """findings.md with the agents' findings (`agent_findings()`) in place of the ones a run of
    plugins/factory/scripts/factory.py:5573:    items = agent_findings(rounds)
    plugins/factory/scripts/landing.py:610:    """The agents' findings of change `folder`, as `carry` writes them (`agent_findings()` of the
    plugins/factory/scripts/landing.py:612:    return factory.agent_findings(factory._rounds_at_depth(root, folder, cfg)[0])
    plugins/factory/scripts/landing.py:714:    found = factory.agent_findings(rounds) if root is not None and cfg is not None else []

### Call 91

Command:
    sed -n 605,640p plugins/factory/scripts/factory.py; sed -n 3385,3400p plugins/factory/scripts/factory.py; sed -n 5332,5620p plugins/factory/scripts/factory.py
Exit: 0
Output:
    @memo_call
    def cmd_snapshot(root: Path, ident: str, n: int) -> int:
        """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
        left it, so the next round's reviewers read what the rework changed, but a path that can never
        land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
        folder, never a commit, a stash or anything under `.git/`. The build is whole once this is
        written, so a green `check` that ran on it is then taken as the round's gate attempt, `gate`
        in what it prints saying so, or why not (`take_check()`, 559); and the round's checks off the
        read-only list are recorded then, named in `off_list` (`record_off_list()`, 652 R4)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if n < 1:
            return emit({"refusals": ["a round is 1 or more"]}, 1)
        base = _base(root)
        if base is None:
            return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
        lines = [f"{digest}  {p}\n" for p, digest in _landing_hashes(root, base).items()]
        path = snapshot_path(folder, n)

### Call 92

Command:
    sed -n 600,620p plugins/factory/scripts/landing.py; sed -n 700,735p plugins/factory/scripts/landing.py; grep -n "write_findings\|nit_findings(" plugins/factory/scripts/*.py | grep -v "def "
Exit: 0
Stages: 0 0
Output:
        confirms = factory.approver_weighing(folder)[2]
        checks = (pre.get("checks") or {}).get("checks") or []
        # Passed when its accept record is a vouched, current `PASS` (308 R11): `precheck`'s during
        # the build, or `accept`'s since, on the build and `checks.md` as they stand: one verdict for
        # the change's checks together, never each its own. A change shipped whose commit failed is
        # matched on the same digest (`factory.accept_build()`, 308 D3, R12).
        passed = (
            bool(checks)
            and factory.vouched(where, folder, factory.accept_path(folder))
            and _accept_state(where, folder) == "PASS"
        )
        warned = warnings_by_check(checks, (pre.get("checks") or {}).get("warnings") or [])
        return {
            "checks": [{"name": c["name"], "command": c["command"], "passed": passed,
                        "warning": warned.get(c["name"]), **own_limit(c)} for c in checks],
    plugins/factory/scripts/factory.py:5338:    round, in `findings.md` beside notes.md (`write_findings()`), each nit left unfiled with its
    plugins/factory/scripts/factory.py:5371:    findings = write_findings(folder, rounds)
    plugins/factory/scripts/landing.py:673:    entries (`nit_findings()`'s `file`, with the line the question shows of each); the reviewers
    plugins/factory/scripts/landing.py:1816:        past = sum(i["reason"] == factory.CAP_REASON for i in nit_findings(worktree, folder, cfg))
    plugins/factory/scripts/landing.py:3641:        factory.write_findings(folder, factory._rounds_at_depth(root, folder, cfg)[0] + landing)

### Call 93

Command:
    sed -n 1795,1840p plugins/factory/scripts/landing.py; sed -n 3620,3650p plugins/factory/scripts/landing.py
Exit: 0
Output:
        # The base branch moved since the change was gated and reviewed: close would only refuse (it
        # fast-forwards), so the landing goes back to its rebase, `land` again, with the move
        # recorded before the amend so the commit it was found on carries it.
        cfg, _ = factory.load_config(root)
        # The landing's review rounds join carry's record before it is amended in, every rerun
        # included; with none reviewed, carry's file stands as it is.
        landing, _ = factory.read_rounds(folder, [], "land")
        for r in landing:
            r["complete"] = bool(r["reviews"])
        if any(r["complete"] for r in landing):
            factory.write_findings(folder, factory._rounds_at_depth(root, folder, cfg)[0] + landing)
        named = factory.train.train_names(root, folder)
        if named is None:
            # Outside a train nothing rebases: a base that moved since the change was gated is the
            # train's to follow, never this command's.
            if _behind(root) > 0:
                base = factory._base(root) or "the base branch"
                why = (f"{base} moved since {folder.name} was gated: run /sdlc-factory:land again, "
                       "which stacks it on the base anew")  # fmt: skip
                return _close_stopped(root, folder, why)

### Call 94

Command:
    grep -n "\"nits\"\]\|\['nits'\]\|parts\[\"nits\"\]\|land_parts(" plugins/factory/scripts/*.py | head -20; grep -n "^def land_parts" -A12 plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1815:    if n := len(parts["nits"]):
    plugins/factory/scripts/landing.py:2149:        "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
    plugins/factory/scripts/landing.py:2173:    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    plugins/factory/scripts/landing.py:2811:    (`land_parts()`'s `nits`) as a `[nit]` with its
    plugins/factory/scripts/landing.py:2813:    `file as …` (`land_parts()`'s `filed`, 465 R7) as an `[idea]` or a `[bug]`, opening with
    plugins/factory/scripts/landing.py:2821:    parts = land_parts(folder, pre, root, cfg)
    plugins/factory/scripts/landing.py:2825:    nits, looks = parts["nits"], parts.get("filed") or []
    658:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    659-    """What the batch's yes approves for change `folder`, each part empty when it has none: its
    660-    acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
    661-    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its `warning`, the
    662-    line `sdlc.py` wrote of it, else None (`warnings_by_check()`, 511 R7), and its `timeout` when
    663-    it sets its own (`own_limit()`, 529), its person's steps
    664-    (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    665-    each with its whole text (`note_items()`) and the disposition the approver proposed for its
    666-    first line or its whole text (a seed titled by the note's first sentence when none was; a bug
    667-    with what the question shows of it; a nit with its weights and what the question shows of it,
    668-    or, when it can't be filed, a seed saying why, 371), its assumed decisions (the open
    669-    defaults, each with what the build assumed, its first `- OPTION:`, and the approver's
    670-    `- CONFIRM:` reason, each None when it has none), the defaults the approver settled, each

### Call 95

Command:
    grep -n "NIT:\|def test.*nit" tests/test_land.py | head -30
Exit: 0
Stages: 0 0
Output:
    2601:def test_a_landing_retires_the_nits_its_intent_names(tmp_path, capsys) -> None:
    2639:def test_the_landings_nits_are_the_ones_sdlc_reads(tmp_path) -> None:
    2663:def test_a_nit_named_but_not_taken_in_stays(tmp_path, capsys) -> None:
    2693:def test_the_nits_taken_in_line_is_read_in_its_forms(tmp_path) -> None:
    2699:def test_core_reads_nits_taken_in_as_the_factory_does(tmp_path) -> None:
    4353:def test_read_proposals_reads_a_nit_in_every_shape(tmp_path, line) -> None:
    4388:def test_a_nit_that_cant_be_filed_is_carried_as_a_seed(tmp_path, tail, title, why) -> None:
    4408:def test_land_check_shows_an_undone_nit_and_the_question_names_it(tmp_path, capsys) -> None:
    4564:    """Add `- NIT:` lines to the build round's `role` review."""
    4566:    path.write_text(path.read_text() + "".join(f"- NIT: {n}\n" for n in nits))
    4570:def test_land_check_shows_the_nits_it_would_file(tmp_path, capsys) -> None:
    4588:def test_land_question_names_the_nits() -> None:
    4611:def test_nits_to_file_keep_the_gate_the_persons(tmp_path, capsys) -> None:
    4629:def test_a_landing_files_the_nits_sdlc_reads(tmp_path, capsys) -> None:
    4662:def test_a_landing_rerun_files_each_nit_once(tmp_path) -> None:
    4688:def test_land_files_an_undone_nit_that_sdlc_nits_reads(tmp_path, capsys) -> None:
    4724:def test_a_landing_rerun_files_an_undone_nit_once(tmp_path, monkeypatch) -> None:
    4746:def test_an_undone_nit_is_not_counted_against_the_cap(tmp_path, capsys) -> None:
    4957:def test_a_landing_resolution_never_keeps_the_nits_it_retired(tmp_path, capsys) -> None:
    6657:def test_a_landing_holds_its_carried_seeds_bugs_and_nits(tmp_path, capsys) -> None:

### Call 96

Command:
    sed -n 4540,4690p tests/test_land.py
Exit: 0
Output:
        assert refused is None and len(filed) == 2
        register = folder / factory.landing.ENTRIES
        once = register.read_text(encoding="utf-8")
        assert once.count("] [nit] terse wording.") == 2, "one title, two nits: both filed"
        assert factory.landing._dispose(tree, folder, pre) == ([], None)
        assert register.read_text(encoding="utf-8") == once
        assert len(sdlc.nit_entries(_held(tree))[0]) == 2


    def _undone_nit(folder: Path) -> None:
        """An unticked note in `notes.md` and the approver's `→ nit:` for it in `decision.md`."""
        (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
        decision = folder / "decision.md"
        decision.write_text(decision.read_text(encoding="utf-8") + f"\n{NIT_LINE}\n", encoding="utf-8")


    @needs_uv
    def test_land_files_an_undone_nit_that_sdlc_nits_reads(tmp_path, capsys) -> None:
        """371 R4: the yes holds the approver's nit in `entries.md` as a `[nit]` with its `Theme:`,
        `Paths:`, `Cost:`, `Value:` and a bare `Raised by:`, ticks the note `→ nit: <id>`, and reports

### Call 97

Command:
    grep -n "def _done_patch\|def _patched\|patch_path(.*\"done\")\|\"done\")" tests/test_land.py tests/factory_helpers.py tests/test_factory_loop.py | head; grep -n "^def _ready\|^def _repo\|^def _folder\|^def _held" -A12 tests/test_land.py | head -60
Exit: 0
Stages: 0 0
Output:
    780-    the ones the landing adds (246)."""
    781-    hashes = factory._tree_hashes(tree, "main")
    782-    factory.snapshot_path(_folder(tree), 1).write_text(
    783-        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    784-    )
    785-
    786-
    787:def _held(tree: Path) -> Path:
    788-    """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
    789-    what the landing holds for close to file."""
    790-    held = tree.parent / f"{tree.name}-held"
    791-    (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    792-    source = _folder(tree) / factory.landing.ENTRIES
    793-    text = source.read_text(encoding="utf-8") if source.is_file() else ""
    794-    (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
    795-    return held
    796-
    797-
    798-def _config(root: Path, text: str) -> None:
    799-    """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""

### Call 98

Command:
    sed -n 2253,2300p tests/test_land.py
Exit: 0
Output:
        """The records ledger's lines for change `name`."""
        where = Path(_git(root, "rev-parse", "--git-common-dir"))
        ledger = (where if where.is_absolute() else root / where) / factory.run_records.RECORDS_LEDGER
        return [ln for ln in ledger.read_text(encoding="utf-8").splitlines() if name in ln]


    @needs_uv
    def test_a_patch_round_done_before_the_first_landing_goes_into_its_commit(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """480 R1, R2: one `land` of a change at `stage: test` with a done patch round makes one
        commit holding the round's edit, the vouched `build/patch-1.amended` naming its paths, and one
        `Patched (patch-1): …` paragraph just before the trailers, the worktree left clean; a second
        `land` changes nothing: HEAD, the message and the ledger's lines all stay."""
        root = _repo(tmp_path)
        tree = _patched_at_test(root, capsys, monkeypatch, "patched")
        folder = _folder(tree)
        before = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out

### Call 99

Command:
    sed -n 463,500p tests/test_land.py; grep -n "^PATCH_WORDS" tests/test_land.py
Exit: 0
Output:
                _recorded(folder / "reviews" / "round-1" / f"{role}.md")
        return tree


    @needs_uv
    def test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed(
        tmp_path, capsys
    ) -> None:
        """Two ready changes edit one line: the train commits both, stacks the second on the first,
        which conflicts; the rebase is left for the landing agent, its resolution is reviewed again at
        the run's depth, and both close in order. Each commit says who passed the gate, and nothing is
        left behind."""
        root = _repo(tmp_path)
        first, second = _ready(root, "first", "first's one"), _ready(root, "second", "second's one")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and [c["change"] for c in batch["batch"]] == [first.name, second.name]
        assert batch["clear"] is True, batch
        assert [c["impact"] for c in batch["batch"]] == ["minor", "minor"]

    2228:PATCH_WORDS = "- [x] R1 (person, patch): say more\n"

### Call 100

Command:
    grep -n "^REVIEWED\b\|^REVIEWED =" tests/test_land.py; grep -n "_recorded(" tests/test_land.py | head -3; tail -5 tests/test_land.py
Exit: 0
Output:
    44:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    482:            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    545:        _recorded(reviews / f"{role}.md")
    2909:        _recorded(reviews / f"{role}.md")
        monkeypatch.setattr(factory.landing, "trim_round", lambda *a: None)
        code, without = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["signals"] for c in without["batch"]] == [c["signals"] for c in out["batch"]]
        assert without["clear"] == out["clear"], (without["clear"], out["clear"])
        assert "Review: behaviour at landing" not in factory.landing.land_blocks(without["batch"])[0]

### Call 101

Command:
    python3 -c "
    import importlib.util
    s=importlib.util.spec_from_file_location('f','plugins/factory/scripts/factory.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);print(m.DEFAULTS['reviewers'])" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    ['code', 'security', 'test', 'behaviour']

### Call 102

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- 660: a nit a patch round fixed

    IMPACT_NIT = "src/impact.py:3: carry_impact reads IMPACT_PATH twice. Read it once {code S med}"
    TERSE_NIT = "README.md:2: a terse line. Say more {docs S med}"


    def _patch_fixes_a_nit(root: Path, capsys, monkeypatch) -> tuple[Path, dict[str, int]]:
        """657's shape: a change at `stage: test` whose security review raised two weighed nits, which
        `carry` numbered in findings.md, and whose patch round 1, on the person's words naming the
        first's `F<n>`, ended `done`. Returns its worktree and each nit's id, by its path."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
        _git(root, "add", ".sdlc/config.toml")
        _git(root, "commit", "-q", "-m", "a gate")
        tree = _ready(root, "patched", "patched's one")
        folder, num = _folder(tree), tree.name.split("-")[0]
        _nit(folder, "security", IMPACT_NIT, TERSE_NIT)
        assert _run(capsys, factory.cmd_carry, tree, num)[0] == 0
        text = (folder / "findings.md").read_text(encoding="utf-8")
        ids = {path: int(n) for n, path in re.findall(r"^## F(\d+)\..*\n\n(\S+?):", text, re.M)}
        assert set(ids) == {"src/impact.py", "README.md"}, text
        words = f"- [x] R1 (person, patch): fix F{ids['src/impact.py']}, the impact read twice\n"
        (folder / "decisions.md").write_text("# Decisions\n\n" + words, encoding="utf-8")
        monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's round (456 R10)
        monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
        assert _run(capsys, factory.patch_round.cmd_patch, tree, num, "R1")[0] == 0
        (tree / "patched.txt").write_text("read once\n", encoding="utf-8", newline="\n")
        factory.patch_path(folder, 1, "report").write_text(
            "Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8"
        )
        assert _run(capsys, factory.cmd_gate, tree, num, False, False, True)[0] == 0
        out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)[1]
        assert out["next"] == "done" and out["recorded"], out
        return tree, ids


    @needs_uv
    def test_a_nit_a_done_patch_round_fixed_is_not_filed(tmp_path, capsys, monkeypatch) -> None:
        """660 R12: a weighed nit whose `F<n>` a done patch round's direction names is `fixed`, by
        `PATCH_FIXED_REASON`, with no `file`: not under "Agents' nits to file", not counted, not in
        `entries.md` as the landing writes it; the nit the direction doesn't name is still filed."""
        root = _repo(tmp_path)
        tree, ids = _patch_fixes_a_nit(root, capsys, monkeypatch)
        folder = _folder(tree)
        cfg = factory.load_config(tree)[0]
        found = {i["text"].split(":")[0]: i for i in factory.landing.nit_findings(tree, folder, cfg)}
        fixed = found["src/impact.py"]
        assert (fixed["disposition"], fixed["file"]) == ("fixed", None), fixed
        assert fixed["reason"] == factory.PATCH_FIXED_REASON.format(round=1), fixed
        assert found["README.md"]["file"] is not None, "the nit the words don't name is filed"
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert [n["paths"] for n in entry["nits"]] == [["README.md"]], entry["nits"]
        assert "nits to file: 1" in entry["signals"], entry["signals"]
        code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name.split("-")[0], "person")
        assert (code, out["state"]) == (0, "committed"), out
        nits, problems = sdlc.nit_entries(_held(tree))
        assert problems == [] and [n["paths"] for n in nits] == [["README.md"]], nits


    @needs_uv
    def test_the_landing_s_findings_say_a_patched_nit_is_fixed(tmp_path, capsys, monkeypatch) -> None:
        """660 R14: findings.md as the landing amends it into the change gives the nit a done patch
        round fixed `Disposition: fixed` and its reason, though no landing round was reviewed, its
        `F<n>` ids unchanged."""
        root = _repo(tmp_path)
        tree, ids = _patch_fixes_a_nit(root, capsys, monkeypatch)
        folder = _folder(tree)
        code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name.split("-")[0], "person")
        assert (code, out["state"]) == (0, "committed"), out
        text = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/findings.md")
        sections = {int(n): body for n, body in re.findall(r"^## F(\d+)\.(.*?)(?=^## |\Z)", text,
                                                           re.M | re.S)}  # fmt: skip
        fixed, filed = sections[ids["src/impact.py"]], sections[ids["README.md"]]
        assert "src/impact.py:3:" in fixed and "Disposition: fixed" in fixed, fixed
        assert f"Reason: {factory.PATCH_FIXED_REASON.format(round=1)}" in fixed, fixed
        assert "README.md:2:" in filed and "Disposition: recorded" in filed, filed
    EOF
    grep -n "^import re\|^import" tests/test_land.py | head; uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "patch_round_fixed or patched_nit_is_fixed" 2>&1 | grep -E "^E  .*(assert|Error)|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    11:import ast
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    E       AssertionError: {'role': 'security', 'text': 'src/impact.py:3: carry_impact reads IMPACT_PATH twice. Read it once', 'round': 1, 'reason': None, ...}
    E       assert ('recorded', ...ct.py'], ...}) == ('fixed', None)
    tests/test_land.py:9107: AssertionError
    E       AssertionError:  [nit] [contract] carry_impact reads IMPACT_PATH twice.
    E       assert ('src/impact.py:3:' in ' [nit] [contract] carry_impact reads IMPACT_PATH twice.\n\nsrc/impact.py:3: carry_impact reads IMPACT_PATH twice. Rea...mpact.py:3\nClass: security review, round 1\nDisposition: recorded\nTheme: code\n
    tests/test_land.py:9134: AssertionError
    2 failed, 363 deselected in 2.29s

### Call 103

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    reps = [
    ("""def write_findings(folder: Path, rounds: list[dict]) -> int:""",
     """def write_findings(folder: Path, rounds: list[dict], patched: dict | None = None) -> int:"""),
    ("""    With no complete round, an existing file is left as it is. How many agent findings it holds.""",
     """    With no complete round, an existing file is left as it is. `patched` is `agent_findings()`'s,
        which moves a disposition and never a finding's place, so every `F<n>` keeps its number. How
        many agent findings it holds."""),
    ("""    items = agent_findings(rounds)
        parts = ["\\n".join(head).rstrip("\\n") + "\\n"]""",
     """    items = agent_findings(rounds, patched)
        parts = ["\\n".join(head).rstrip("\\n") + "\\n"]"""),
    ("""    rounds, _, _ = _rounds_at_depth(root, folder, cfg)
        done = [r for r in rounds if r["complete"]]
        wanted = []""",
     """    rounds, _, _ = _rounds_at_depth(root, folder, cfg)
        patched = patch_fixed_nits(root, folder)
        done = [r for r in rounds if r["complete"]]
        wanted = []"""),
    ("""    wanted += [f"{i['role']}: {i['text']}" for i in agent_findings(rounds) if i["note"]]""",
     """    wanted += [f"{i['role']}: {i['text']}" for i in agent_findings(rounds, patched) if i["note"]]"""),
    ("""    findings = write_findings(folder, rounds)
        return emit(""",
     """    findings = write_findings(folder, rounds, patched)
        return emit("""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new, 1)
    open(p, "w").write(s)

    p = "plugins/factory/scripts/landing.py"
    s = open(p).read()
    reps = [
    ("""    rounds at the run's depth): the one reading the landing files nits from.\"\"\"
        return factory.agent_findings(factory._rounds_at_depth(root, folder, cfg)[0])""",
     """    rounds at the run's depth, a nit a done patch round fixed read `fixed`, 660): the one reading
        the landing files nits from.\"\"\"
        rounds = factory._rounds_at_depth(root, folder, cfg)[0]
        return factory.agent_findings(rounds, factory.patch_fixed_nits(root, folder))"""),
    ("""    found = factory.agent_findings(rounds) if root is not None and cfg is not None else []""",
     """    found = (
            factory.agent_findings(rounds, factory.patch_fixed_nits(where, folder))
            if root is not None and cfg is not None
            else []
        )"""),
    ("""    # The landing's review rounds join carry's record before it is amended in, every rerun
        # included; with none reviewed, carry's file stands as it is.
        landing, _ = factory.read_rounds(folder, [], "land")
        for r in landing:
            r["complete"] = bool(r["reviews"])
        if any(r["complete"] for r in landing):
            factory.write_findings(folder, factory._rounds_at_depth(root, folder, cfg)[0] + landing)""",
     """    # The landing's review rounds join carry's record before it is amended in, every rerun
        # included, and so does a nit a done patch round fixed (660 R14); with neither, carry's file
        # stands as it is.
        landing, _ = factory.read_rounds(folder, [], "land")
        for r in landing:
            r["complete"] = bool(r["reviews"])
        patched = factory.patch_fixed_nits(root, folder)
        if any(r["complete"] for r in landing) or patched:
            rounds = factory._rounds_at_depth(root, folder, cfg)[0] + landing
            factory.write_findings(folder, rounds, patched)"""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "patch_round_fixed or patched_nit_is_fixed" 2>&1 | grep -E "^E  .*(assert|Error)|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:  [nit] [contract] carry_impact reads IMPACT_PATH twice.
    E       assert ('src/impact.py:3:' in ' [nit] [contract] carry_impact reads IMPACT_PATH twice.\n\nsrc/impact.py:3: carry_impact reads IMPACT_PATH twice. Rea...mpact.py:3\nClass: security review, round 1\nDisposition: recorded\nTheme: code\n
    tests/test_land.py:9134: AssertionError
    1 failed, 1 passed, 363 deselected in 2.75s

### Call 104

Command:
    awk 'NR<3650 && /^def /{name=$0; line=NR} END{}; NR==3645{print line": "name}' plugins/factory/scripts/landing.py; grep -n "findings.md\|write_findings" plugins/factory/scripts/landing.py | head -20
Exit: 0
Stages: 0 0
Output:
    3608: def _close_guards(root: Path, folder: Path) -> int | None:
    2650:    """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
    2651:    path = folder / "findings.md"
    3650:        factory.write_findings(folder, rounds, patched)

### Call 105

Command:
    sed -n 3608,3625p plugins/factory/scripts/landing.py; grep -n "_close_guards(" plugins/factory/scripts/landing.py; git -C "$(ls -d /private/var/folders/77/*/T/pytest-of-<term>/pytest-*/test_the_landing_s_findings_sa0 2>/dev/null | tail -1)/host" log --oneline -3 2>/dev/null | head
Exit: 0
Output:
        recorded, the landing made the person's, the rule for a resolution no review passed, carry's
        record, and, in a train, the base's tip against the one it expects and the rebase past the
        `Close` commits before it. The exit of a stop, or None to go on."""
        # Before the amend, so the step is in the commit close merges.
        factory._record_land(root, folder, "close")
        # A batch that passed itself closes a change resolved while landing only once its review
        # passed: the script's rule, never only the skill's. Read before the amend moves `HEAD`. Only
        # the landing's signal: `land` read the rest before it committed, and its own rebase can move
        # the files `conflicts.md` names with nothing resolved.
        num = folder.name.split("-")[0]
        if why := _relanded_by_person(root, folder):
            return _close_stopped(root, folder, why)
        # Autopilot's landings are held to the same rule as a batch that passed itself (216): no one
        # read the resolution or the fix.
        said = factory._git(root, "log", "-1", "--format=%B") or ""
        found = re.search(rf"^{factory.run_records.LANDED}: by=(auto|autopilot)\b", said, re.M)
    3599:    if not resuming and (code := _close_guards(root, folder)) is not None:
    3608:def _close_guards(root: Path, folder: Path) -> int | None:
    eb56ee3 a gate
    9e71cfb init

### Call 106

Command:
    grep -n "findings.md" tests/test_land.py | head -20; grep -n "^def cmd_land\b\|^def cmd_land(" -A3 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3745:    findings = folder / "findings.md"
    3751:    # A rerun replaces the line, in a findings.md that has findings, inside its note.
    3788:    assert code == 1 and "why" in out["refusals"][0] and not (folder / "findings.md").exists()
    3796:    assert "Skill evals: ran, 1 of 1" in (folder / "findings.md").read_text(encoding="utf-8")
    3962:    (folder / "findings.md").write_text(OPEN_FINDING, encoding="utf-8")
    3983:    (folder / "findings.md").write_text(
    4522:    (folder / "findings.md").write_text(OPEN_FINDING, encoding="utf-8")
    4539:    (folder / "findings.md").write_text(
    5875:    """findings.md's sections a factory role raised, as written."""
    5882:    """127: `land --close` writes the landing rounds' findings into findings.md beside carry's,
    5901:    path = folder / "findings.md"
    5922:    rel = f".sdlc/work/{tree.name}/findings.md"
    9068:    `carry` numbered in findings.md, and whose patch round 1, on the person's words naming the
    9078:    text = (folder / "findings.md").read_text(encoding="utf-8")
    9122:    """660 R14: findings.md as the landing amends it into the change gives the nit a done patch
    9130:    text = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/findings.md")
    3065:def cmd_land(root: Path, ident: str, by: str) -> int:
    3066-    """Land change `ident`'s first half, in its worktree: the impact on `intent.md` (the one the
    3067-    person gave at `train --begin`, else the approver's, 275 R4),
    3068-    `sdlc.py ship` (stamped, the change's own paths staged; the seed is retired at close) and the

### Call 107

Command:
    sed -n 5880,5935p tests/test_land.py
Exit: 0
Output:
            encoding="utf-8",
        )

        _move(root, 2)
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert (code, out.get("state")) == (0, "moved"), out
        rel = f".sdlc/work/{tree.name}/findings.md"
        first = _git(tree, "show", f"HEAD:{rel}")
        assert _git(tree, "status", "--porcelain") == "", "the findings are in the commit"
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert reading["next"] == "stack", reading
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
        assert (code, out["state"], out["round"]) == (0, "stacked", 2), out
        _pass_behaviour(folder, 2)
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 0 and "merge" in out["done"], out

        landed = _git(root, "show", f"main~1:{rel}")
        # Kept in the last landing round, with none after it, it was never claimed fixed; once round
        # 2 passes, it is. Nothing else changes.

### Call 108

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "patch_round_fixed or patched_nit_is_fixed" 2>&1 | grep -E "^E  .*(assert|Error)|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 363 deselected in 3.83s

### Call 109

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "patched_nit_is_fixed" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('src/impact.py:3:' in ' [nit] [contract] carry_impact reads IMPACT_PATH twice.\n\nsrc/impact.py:3: carry_impact reads IMPACT_PATH twice. Rea...mpact.py:3\nClass: security review, round 1\nDisposition: recorded\nTheme: code\n
    1 failed, 364 deselected in 1.71s

### Call 110

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "patch_round_fixed" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('recorded', ...ct.py'], ...}) == ('fixed', None)
    1 failed, 364 deselected in 0.91s

### Call 111

Command:
    grep -n "agent_findings\|def _nit_round\|def _rounds\b" tests/test_factory_loop.py | head -20
Exit: 0
Stages: 0 0
Output:
    1206:    filed = [i["file"]["text"] for i in factory.agent_findings(_carried_rounds(root)) if i["file"]]
    1237:    found = factory.agent_findings(rounds)
    1249:        for i in factory.agent_findings(_carried_rounds(root))
    1330:    assert [i["file"]["text"] for i in factory.agent_findings(rounds) if i["file"]] == [

### Call 112

Command:
    sed -n 1150,1260p tests/test_factory_loop.py; sed -n 1,60p tests/test_factory_loop.py | grep -n "import\|^from\|    _"
Exit: 0
Stages: 0 0
Output:
    33:    _gate_config,
    34:    _git,
    35:    _head,
    36:    _main_moves,
    37:    _on_base,
    38:    _on_main,
    39:    _record,
    40:    _recorded,
    41:    _report,
    42:    _restart,
    43:    _review,
    44:    _round,
    45:    _run,
    46:    _step,
    47:    _tier1_run,
    48:    _touch,
    49:    _upgraded,
    50:    _verdicts,
    51:    _verified,
    56:from test_evidence_record import HOST_PATTERN, base_redacts

### Call 113

Command:
    sed -n 4518,4540p plugins/factory/scripts/factory.py; grep -n "^PATCH_WORDS_RE\|^PATCH_BASE_RE\|^PATCH_DIRECTION_RE\|^PATCH_WHY_RE" plugins/factory/scripts/factory.py scripts/run_records.py
Exit: 0
Output:
            elif m := run_records.PATCH_DIRECTION_RE.match(line):
                out["directions"].append(m.group(1))
            elif m := run_records.PATCH_BASE_RE.match(line):
                if out["base"] is not None:
                    return None
                out["base"] = m.group(1)
            elif m := run_records.PATCH_UNTRACKED_RE.match(line):
                out["untracked"].append(m.group(1))
            else:
                return None
        return out if out["base"] is not None else None


    def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
        """Every patch round's ask record the records ledger vouches for, by round."""
        found = {}
    plugins/factory/scripts/factory.py:9457:PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
    scripts/run_records.py:1233:PATCH_WHY_RE = re.compile(r"^WHY: (.+?)\s*$")
    scripts/run_records.py:1238:PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    scripts/run_records.py:1239:PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")

### Call 114

Command:
    cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- 660 R13: a patch round's words


    def _patch_record(root: Path, k: int, direction: str, end: str | None) -> None:
        """Patch round `k`'s vouched ask record on the person's words `direction`, and its vouched
        `end` record (`done`, `stop` or `aside`), or none while it runs."""
        folder = root / ".sdlc" / "work" / NAME
        ask = f"DIRECTION: {direction}\nBASE-TREE: {'a' * 40}\n"
        records = [("ask", ask)] + ([(end, "WHY: it ended\n")] if end else [])
        for record, text in records:
            path = factory.patch_path(folder, k, record)
            factory._vouch(root, folder, path, text)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")


    def test_only_a_done_patch_round_s_words_mark_a_nit_fixed(tmp_path, capsys) -> None:
        """660 R13: only a done round's direction marks a nit `fixed`; a running, stopped or set-aside
        round naming it changes nothing, nor does an `F<n>` naming no section, a section a factory
        reviewer didn't write, or a finding that isn't a nit; a nit weighed `high` value or `L` cost
        keeps its `note`."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1, code="CHANGES")
        _verified(root, 1, kept=["code: code fix 1"])
        _nits(root, 1, "code", "src/a.py:1: named by the done round {style S med}",
              "src/b.py:2: named by the others alone {style S med}",
              "src/c.py:3: users hit it {robustness S high}",
              "src/d.py:4: rethink the module {design L med}")  # fmt: skip
        assert _run(capsys, factory.cmd_carry, root, "008")[0] == 0
        text = (folder / "findings.md").read_text(encoding="utf-8")
        ids = {said: int(n) for n, said in re.findall(r"^## F(\d+)\..*\n\n(\S+?):", text, re.M)}
        assert {"code fix 1", "src/a.py", "src/c.py", "src/d.py"} <= set(ids), text
        ship = "\n## F40. [nit] [correctness] ship's own\n\nsrc/b.py:2: named by the others alone\n\n"
        (folder / "findings.md").write_text(text + ship + "By: ship-code\n", encoding="utf-8")
        named = [ids[k] for k in ("src/a.py", "code fix 1", "src/c.py", "src/d.py")]
        words = ["fix " + " ".join(f"F{n}" for n in named) + ", F40 and F99",
                 f"fix F{ids['src/b.py']}"]  # fmt: skip
        (folder / "decisions.md").write_text(
            "# Decisions\n\n" + "".join(f"- [x] R{i} (person, patch): {w}\n" for i, w in
                                        enumerate(words + words[1:] * 2, 1)), encoding="utf-8",
        )  # fmt: skip
        for k, end in ((1, "done"), (2, "stop"), (3, "aside"), (4, None)):
            _patch_record(root, k, f"R{k}", end)
        patched = factory.patch_fixed_nits(root, folder)
        assert set(patched.values()) == {1} and len(patched) == 4, patched
        found = {i["text"].split(":")[0]: i for i in
                 factory.agent_findings(_carried_rounds(root), patched)}  # fmt: skip
        assert found["src/a.py"]["disposition"] == "fixed", found["src/a.py"]
        assert found["src/a.py"]["reason"] == factory.PATCH_FIXED_REASON.format(round=1)
        assert found["src/b.py"]["file"] is not None, "named only by rounds that didn't end done"
        assert found["code fix 1"]["rank"] == "important", "a kept change, never a nit"
        assert found["src/c.py"]["note"] and found["src/c.py"]["reason"] == factory.HIGH_REASON
        assert found["src/d.py"]["note"] and found["src/d.py"]["reason"] == factory.IDEA_REASON
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "only_a_done_patch" 2>&1 | grep -E "^E  .*(assert|Error)|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: # Findings
    E       assert {'code fix 1'...', 'src/d.py'} <= {'src/a.py', ...', 'src/d.py'}
    tests/test_factory_loop.py:3586: AssertionError
    1 failed, 254 deselected in 0.47s

### Call 115

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "only_a_done_patch" 2>&1 | grep -A30 "AssertionError: # Findings" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E         > words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
    E         > or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
    E         > `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
    E         > line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
    E         > their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
    E         > ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
    E         > `## Evidence` section: each command on a `$ ` line, then the tail of its output.
    E
    E         ## F1. [important] [correctness] code fix 1
    E
    E         code fix 1
    E
    E         Evidence: reviews/round-1/code.md
    E         Class: code review, round 1
    E         Disposition: recorded
    E         By: code
    E
    E         ## F2. [nit] [correctness] named by the done round
    E
    E         src/a.py:1: named by the done round

### Call 116

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_loop.py"
    s = open(p).read()
    old = """    ids = {said: int(n) for n, said in re.findall(r"^## F(\\d+)\\..*\\n\\n(\\S+?):", text, re.M)}"""
    new = """    ids = {said.split(":")[0]: int(n) for n, said in re.findall(r"^## F(\\d+)\\..*\\n\\n(.+)$", text,
                                                                    re.M)}  # fmt: skip"""
    assert old in s, "missing"
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "only_a_done_patch" 2>&1 | grep -E "^E  .*(assert|Error)|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 254 deselected in 0.36s

### Call 117

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "only_a_done_patch" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {('code', 'src/a.py:1: named by the done round'): 1, ('code', 'code fix 1'): 1, ('code', 'src/c.py:3: users hit it'): 1, ('code', 'src/d.py:4: rethink the module'): 1, ...}
    E       assert ({1, 2} == {1}
    1 failed, 254 deselected in 0.32s

### Call 118

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "only_a_done_patch" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {('code', 'src/a.py:1: named by the done round'): 1, ('code', 'code fix 1'): 1, ('code', 'src/c.py:3: users hit it'): 1, ('code', 'src/d.py:4: rethink the module'): 1, ...}
    E       assert ({1} == {1}
    1 failed, 254 deselected in 0.32s

### Call 119

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "only_a_done_patch" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (False)
    1 failed, 254 deselected in 0.37s

### Call 120

Command:
    git diff plugins/factory/scripts/factory.py | grep -n "^[-+]" | grep -n "patched.get\|done_patches\|REVIEWERS and said\|return regular" ; uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py tests/test_land.py -k "only_a_done_patch or patch_round_fixed or patched_nit_is_fixed or nit" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    36:70:+    for k in sorted(done_patches(root, folder)):
    42:76:+                if by in run_records.REVIEWERS and said:
    53:101:+        elif k := patched.get((role, finding_pass(role, text)[1])):
    89:169:+    return regular and not pseudo and not real.is_relative_to(here)
    47 passed, 573 deselected in 14.25s

### Call 121

Command:
    grep -n "^def shots\|^def cmd_shots" plugins/factory/scripts/factory.py
Exit: 0
Output:
    16235:def shots(
    16384:def shots_left_out(
    16447:def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:

### Call 122

Command:
    sed -n 16235,16384p plugins/factory/scripts/factory.py
Exit: 0
Output:
        _vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


    def base_hashes(root: Path, folder: Path) -> dict[str, str]:
        """The base set's hash of each PNG name, from `BASE_SHOTS_RECORD` while the records ledger
        vouches for it; empty otherwise, so no review is left out."""
        path = folder / BASE_SHOTS_RECORD
        if not vouched(root, folder, path):
            return {}
        lines = path.read_text(encoding="utf-8").splitlines()
        return {m.group(1): m.group(2) for m in map(BASE_SHOT_RE.match, lines) if m}


    # Why a build round's UI reviewer is left out (651 R13).
    SHOTS_MATCH = "its screenshots match the base's on every page and width"


    def shots_left_out(

### Call 123

Command:
    grep -n "factory.shots(\|def _ui\b\|def _ui(\|UI = \|def test_" tests/test_factory_ui.py | head -40
Exit: 0
Stages: 0 0
Output:
    288:def test_a_missing_fixture_refuses_the_ui_review(tmp_path, capsys, claude) -> None:
    293:    paths, record = factory.shots(root, folder, "round-1", _fixture_ui(tmp_path, root), "ui")
    318:def test_the_ui_and_ux_reviews_of_a_round_run_at_once(
    391:def test_shots_take_a_new_port_when_theirs_is_lost(tmp_path, monkeypatch) -> None:
    403:        paths, record = factory.shots(root, folder, "round-1", ui, "ui")
    412:        _, record = factory.shots(root, folder, "round-2", ui, "ui")
    421:def test_a_port_is_lost_only_when_it_wont_bind_whichever_way_the_server_ended() -> None:
    454:def test_a_server_that_answered_and_closed_first_has_not_lost_its_port() -> None:
    493:def test_only_time_wait_reads_the_proc_tables(tmp_path) -> None:
    522:def test_a_port_a_wildcard_listener_holds_is_lost() -> None:
    535:def test_a_server_that_fails_on_its_own_is_started_once(tmp_path, monkeypatch) -> None:
    545:    _, record = factory.shots(root, folder, "round-1", _ui(tmp_path, serve, timeout=5), "ui")
    552:def test_a_refused_bind_is_lost_only_when_more_than_a_time_wait_holds_it(monkeypatch) -> None:
    604:def test_a_ui_change_shoots_its_base_once(tmp_path, capsys, monkeypatch) -> None:
    661:def test_a_ui_review_whose_shots_match_the_base_is_left_out(
    706:def test_a_landing_round_s_ui_review_is_never_left_out(tmp_path, capsys, claude) -> None:
    710:    paths, record = factory.shots(root, folder, "round-1", factory.load_config(root)[0]["ui"], "ui")
    717:def test_a_forged_line_for_another_role_is_never_vouched(tmp_path, capsys, claude) -> None:
    743:def test_forged_shots_never_leave_a_review_out(tmp_path, capsys, claude, monkeypatch) -> None:
    762:    paths, record = factory.shots(root, folder, "round-1", factory.load_config(root)[0]["ui"], "ui")

### Call 124

Command:
    sed -n 125,210p tests/test_factory_ui.py
Exit: 0
Output:
        assert record["problem"] is None and paths[0].is_file(), record
        assert "http://localhost:" in record["shots"][0]["command"]


    def test_a_failed_shot_or_a_silent_server_still_stops_the_server(tmp_path, monkeypatch) -> None:
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setenv("FAKE_SHOOT_EXIT", "3")
        paths, record = factory.shots(root, folder, "round-1", _ui(tmp_path), "ui")
        assert "exited 3" in record["problem"] and not any(p.is_file() for p in paths)
        assert not _alive(int((tmp_path / "server.pid").read_text()))
        monkeypatch.delenv("FAKE_SHOOT_EXIT")
        (tmp_path / "sleep.py").write_text(SLEEPER)
        sleeper = f'"{sys.executable}" "{tmp_path / "sleep.py"}" "{tmp_path / "sleep.pid"}"'
        paths, record = factory.shots(root, folder, "round-2", _ui(tmp_path, sleeper, timeout=1), "ui")
        assert "didn't answer" in record["problem"]
        assert not _alive(int((tmp_path / "sleep.pid").read_text())), "never left running"


    def test_a_ui_review_never_runs_blind(tmp_path, capsys, claude, monkeypatch) -> None:

### Call 125

Command:
    cat >> tests/test_factory_ui.py <<'EOF'


    def test_a_planted_png_never_stands_in_for_a_shot(tmp_path) -> None:
        """660 R15 (nit 2026-12-28-28): each wanted PNG is removed before its shoot command runs, so a
        command that exits 0 and writes nothing is a `problem` naming that PNG though a file of that
        name stood there before; a PNG that can't be removed is a `problem` too, its command never
        run."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        ran = tmp_path / "ran"
        ui = _ui(tmp_path, shoot=f'touch "{ran}"; true "{{url}}" "{{out}}"', pages=["/"],
                 widths=[[390, 844]])  # fmt: skip
        where = root / ".sdlc" / "reports" / "shots" / NAME / "round-1" / "ui"
        where.mkdir(parents=True)
        planted = where / "index-390x844.png"
        planted.write_bytes(b"\x89PNG planted")
        paths, record = factory.shots(root, folder, "round-1", ui, "ui")
        assert paths == [planted] and ran.exists(), record
        assert record["problem"] and "index-390x844.png" in record["problem"], record
        assert not planted.exists(), "the planted file was cleared before the shot"

        ran.unlink()
        stuck = root / ".sdlc" / "reports" / "shots" / NAME / "round-2" / "ui" / "index-390x844.png"
        (stuck / "inside").mkdir(parents=True)
        paths, record = factory.shots(root, folder, "round-2", ui, "ui")
        assert record["problem"].startswith("couldn't clear index-390x844.png before shooting it: ")
        assert not ran.exists() and record["shots"] == [], "its command never ran"
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_ui.py -k "planted_png" 2>&1 | grep -E "^E  .*(assert|Error)|^tests.*Error|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'serve': '"<path-to-clone>/.claude/worktrees/660-reports-reads-and-fixed-nits/.venv/bin/pytho..." ".sdlc/reports/shots/008-reopen-drafts/round-1/ui/index-390x844.png"', 'exit': 0, 'tail': ''}
    E       assert (None)
    tests/test_factory_ui.py:814: AssertionError
    1 failed, 27 deselected in 0.35s

### Call 126

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_ui.py 2>&1 | grep -E "^E  .*(assert|Error)|^tests.*Error|^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    28 passed in 15.77s

### Call 127

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_ui.py -k "planted_png" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert False
    1 failed, 27 deselected in 0.80s

### Call 128

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    reps = [
    ("""    of its own, so a round's ui and ux reviewers can take theirs at once. With `fixture` set, the
        server is given a fresh copy of it (`_fixture_copy()`), or isn't started at all.\"\"\"""",
    """    of its own, so a round's ui and ux reviewers can take theirs at once. With `fixture` set, the
        server is given a fresh copy of it (`_fixture_copy()`), or isn't started at all. Each PNG is
        removed before its command runs, so a file already there never stands in for a shot not taken;
        one that can't be removed is the `problem`, its command never run (660 R15).\"\"\""""),
    ("""    filed, with the vouched `runs/edited.md` (`session_edits()`). A filed `fix` that was sent the
        round's off-list checks adds their told lines to the vouched `runs/checks-told`
        (`record_told()`, 652 R6), named in `told`.\"\"\"""",
    """    filed, with the vouched `runs/edited.md` (`session_edits()`). A filed `fix` that was sent the
        round's off-list checks adds their told lines to the vouched `runs/checks-told`
        (`record_told()`, 652 R6), named in `told`. When no reply holds the role's answer, the report a
        builder's or resolver's session wrote to the target itself is filed in the last reply's place,
        through the same passes, and `own_report` says so (`own_report()`, 660).\"\"\""""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:50]
        s = s.replace(old, new, 1)
    open(p, "w").write(s)
    p = "plugins/factory/scripts/patch_round.py"
    s = open(p).read()
    old = """    no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or a reviewer's
        reply with no verdict or failing evidence;"""
    new = """    no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or that names no
        unfenced `- BUILT:` line for an answer the round was given (`unbuilt_in_report()`, 660 R5), or
        a reviewer's reply with no verdict or failing evidence;"""
    assert s.count(old) == 1
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    git grep -n -i "not raised again by a later\|FIXED_REASON\|own_report\|mend\.md\|evidence mend\|no - BUILT\|BUILT: D<n>" -- README.md docs plugins/factory/README.md plugins/factory/MACHINE.md plugins/factory/agents 2>/dev/null | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:183:  no later builder round says it built, its `- BUILT: D<n>` line, unless it names a builder
    plugins/factory/README.md:1045:`- BUILT: D<n>` for since it was raised (or, for a run from before that rule, no builder was sent
    plugins/factory/README.md:1959:a reviewer or the approver raised that no later builder round says it built (`- BUILT: D<n>`,
    plugins/factory/agents/builder.md:292:Every answer a round builds gets one line, `- BUILT: D<n>: <what you built>`: an answer the

### Call 129

Command:
    git grep -n "one mend\|mend once\|a report whose evidence\|later complete build round\|doesn't raise again\|filed from its role\|nits to file" -- README.md docs plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:397:  config of its own that sets what a close runs, undone notes, nits to file, a
    plugins/factory/README.md:886:  a later round of its review doesn't raise again is taken as fixed (or as reworded, when a later
    plugins/factory/README.md:1034:| `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once th
    plugins/factory/README.md:1095:| `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, or of a train round's `verified.md` that won't (`agent --task patch-mend`) | `AGENT_TIMEOUT`

### Call 130

Command:
    sed -n 880,892p plugins/factory/README.md; sed -n 1090,1100p plugins/factory/README.md
Exit: 0
Output:
      of its own), an `L` or a `high` value is carried to `notes.md`, and an unweighed nit is only
      recorded. Each reviewer back for a later round is named the nits it raised before, to raise
      again word for word any still true, and a role's nits are filed from its last round only: one
      a later round of its review doesn't raise again is taken as fixed (or as reworded, when a later
      nit names its path), whatever its weights. Of what is left, an `S` or `M` of `med` value is
      filed at landing, five a change at most, and one of `low` value is only recorded.
    - **An answer's round reads what the answer changed.** When `agent --task decided` writes a
      round's report itself, it records `build/round-<N>.answered.md` (each answer's id and the
      report's hash, vouched by the records ledger), and adds to it for each answer after. Such a
      round is reviewed by the code, test and behaviour reviewers, the docs reviewer when the paths
    | `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply counted for the build its session
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote it (`verified.build`) | `AGENT_
    | `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, or of a train round's `verified.md` that won't (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    | `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too, and a pair's upper round `GATE: tip`, never gated but at the tip) | terminal |
    | `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, a record the script didn't write, or, a tr

    <!-- patch steps -->

### Call 131

Command:
    python3 - <<'EOF'
    p = "plugins/factory/README.md"
    s = open(p).read()
    reps = [
    ("""  nit names its path), whatever its weights. Of what is left, an `S` or `M` of `med` value is
      filed at landing, five a change at most, and one of `low` value is only recorded.""",
    """  nit names its path), whatever its weights. One whose `F<n>` in `findings.md` the person's
      words for a patch round that ended done name is taken as fixed by that round
      (`patch_fixed_nits()`), unless it was carried to `notes.md`. Of what is left, an `S` or `M` of
      `med` value is filed at landing, five a change at most, and one of `low` value is only
      recorded."""),
    ("""| `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, or of a train round's `verified.md` that won't (`agent --task patch-mend`) |""",
    """| `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, of a builder's report naming no `- BUILT:` line for an answer the round was given, or of a train round's `verified.md` that won't (`agent --task patch-mend`) |"""),
    ("""| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend,""",
    """| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, a report still missing a `- BUILT:` line after its mend,"""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:50]
        s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    git grep -n "builder's report\|own report\|files the last reply\|the last reply that holds" -- plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:478:  that holds, so a mend, an answer or a direction that rewrites the builder's report but edits no
    plugins/factory/README.md:480:  attempt's `Build:` is the tree as the gate left it, with the builder's report taken in as well,
    plugins/factory/README.md:1019:| `build` | `build` | the builder's report, `build/round-<N>.md` | `AGENT_TIMEOUT` |
    plugins/factory/README.md:1024:| `rework` | `build` | the builder's report for the next round | `AGENT_TIMEOUT`, and the round limit |
    plugins/factory/README.md:1033:| `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again when it edits a landable path | `AGENT_TIMEOUT` |
    plugins/factory/README.md:1092:| `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
    plugins/factory/README.md:1098:| `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, of a builder's report naming no `- BUILT:` line for an answer the round was given, or of a t
    plugins/factory/README.md:1137:  Every builder prompt of the run names it, the builder's report says which it built from
    plugins/factory/README.md:1278:`- FINDING: <what, and why it matters>` line in any reply `decisions` reads: the builder's report,
    plugins/factory/README.md:1417:  build/round-<N>.md            the builder's reports, each ending with its ## Evidence

### Call 132

Command:
    git grep -n "holds()\|last reply" -- plugins/factory/README.md docs/ README.md | head; git grep -n "shots.json\|stands in for a shot\|exits 0 and writes" -- plugins/factory/README.md docs/REFERENCE.md | head -5
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1355:takes it first, each lost try in `shots.json`'s `retries`; only a port that already answers, or
    plugins/factory/README.md:1360:under `.sdlc/reports/shots/<change>/round-<N>/<role>/` with a `shots.json` of what ran, a folder
    plugins/factory/README.md:2287:  whose layout no `<label>/<role>/shots.json` glob matches.

### Call 133

Command:
    sed -n 1355,1366p plugins/factory/README.md; git grep -n "the reply as it was\|files its reply\|files the reply\|its reply is filed\|session's replies" -- plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    takes it first, each lost try in `shots.json`'s `retries`; only a port that already answers, or
    won't bind once the server has exited, is lost, and a server that fails on its own is started
    once), takes each page at each width with its screenshot command, stops the process group it
    started, and gives the reviewer the images and the changed paths. A shot that fails refuses that
    review, with what the commands printed, so neither judges a page it couldn't see. The images go
    under `.sdlc/reports/shots/<change>/round-<N>/<role>/` with a `shots.json` of what ran, a folder
    that ignores itself, so none is committed. Each reviewer has its own folder, fixture copy and
    server, so a round's two start together. **A review whose page didn't change is left out** (651):
    when a change's intent or spec names a path under `[ui] paths`, its first build session first
    shoots a base set, once, of every page at every width while its worktree still is the base, under
    `.sdlc/reports/shots/<change>/base/` (a failed shot is only its record's, never the builder's
    stop), each PNG's hash vouched in the change folder's `build/base-shots.md`; a build round's ui or
    plugins/factory/README.md:981:  `agent` files the last of a session's replies that holds its answer, so a background task's

### Call 134

Command:
    sed -n 978,988p plugins/factory/README.md
Exit: 0
Output:
      disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
      answers in another shape), goes back to the agent that wrote it once a round, a
      landing round included, and its new reply is written over the old; a second stops the run.
      `agent` files the last of a session's replies that holds its answer, so a background task's
      notice answered after a verdict never replaces it. The gate
      itself is the script's, so "the gate passes" is never taken on an agent's word.
    - **Depth follows risk.** With `[review] sensitive` set in the base branch's
      `.sdlc/config.toml`, a diff touching none of those paths runs the light depth (`[light]` below);
      one touching any runs the full depth, and a run never lightens. With no list, every run is full.
      Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
      either tier, the check a light change's landing runs again, only when the full depth runs it:

### Call 135

Command:
    python3 - <<'EOF'
    p = "plugins/factory/README.md"
    s = open(p).read()
    reps = [
    ("""  `agent` files the last of a session's replies that holds its answer, so a background task's
      notice answered after a verdict never replaces it. The gate""",
    """  `agent` files the last of a session's replies that holds its answer, so a background task's
      notice answered after a verdict never replaces it; when none holds it, a builder's or
      resolver's report its session wrote to the target itself, with its `## Evidence`, is filed in
      place of a closing message pointing at it (`own_report()`). The gate"""),
    ("""started, and gives the reviewer the images and the changed paths. A shot that fails refuses that
    review,""",
    """started, and gives the reviewer the images and the changed paths. Each image is removed before
    its command runs, so a command that exits 0 and writes nothing fails its shot, whatever stood
    there before. A shot that fails refuses that
    review,"""),
    ]
    for old, new in reps:
        assert s.count(old) == 1, old[:50]
        s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ tests/ 2>&1 | tail -15; uv run --group dev ruff format --check plugins/factory/scripts/ tests/ 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (106 > 100)
       --> plugins/factory/scripts/patch_round.py:458:101
        |
    456 |     no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or that names no
    457 |     unfenced `- BUILT:` line for an answer the round was given (`unbuilt_in_report()`, 660 R5), or
    458 |     a reviewer's reply with no verdict or failing evidence; `gate` while no attempt judges the build as it
        |                                                                                                     ^^^^^^
    459 |     stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a due review
    460 |     (`patch_review_due()`) lacks a reviewer: the roles that raised what the round builds
        |

    Found 1 error.
    740 +         ),
    741 |     )[1],
        |

    3 files would be reformatted, 226 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/README.md. Call Read before editing.]

### Call 136

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/patch_round.py"
    s = open(p).read()
    old = """    a reviewer's reply with no verdict or failing evidence; `gate` while no attempt judges the build as it
        stands;"""
    new = """    a reviewer's reply with no verdict or failing evidence; `gate` while no attempt judges the
        build as it stands;"""
    assert old in s
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff format --diff plugins/factory/scripts/ tests/ 2>&1 | head -80
Exit: 0
Stages: 1 0
Output:
    +++ tests/test_prompts.py
    @@ -732,9 +732,12 @@
         # 660 R6: a report naming no `- BUILT:` line for an answer the round was given.
         "patch-mend-built": lambda c: (
             c.write("build/patch-1.md", "Patched.\n\n## Evidence\n\nRan it.\n"),
    -        _patch(c, "patch-mend", "builder", (
    -            "build/patch-1.md: names no - BUILT: line for D1, answers patch round 1 was given",
    -        )),
    +        _patch(
    +            c,
    +            "patch-mend",
    +            "builder",
    +            ("build/patch-1.md: names no - BUILT: line for D1, answers patch round 1 was given",),
    +        ),
         )[1],
         "patch-mend-verdict": lambda c: (
             c.write("reviews/patch-1/code.md", "It looks fine to me.\n"),

    3 files would be reformatted, 226 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/patch_round.py. Call Read before editing.]

### Call 137

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/patch_round.py tests/test_prompts.py 2>&1 | tail -1; uv run --group dev ruff check . 2>&1 | tail -2; uv run --group dev ruff format --check . 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    3 files reformatted

    Found 1 error.
    527 files already formatted
    [This command modified 3 files you've previously read: tests/test_prompts.py, plugins/factory/scripts/patch_round.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 138

Command:
    uv run --group dev ruff check . 2>&1 | head -12
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (107 > 100)
       --> plugins/factory/scripts/patch_round.py:459:101
        |
    457 |     unfenced `- BUILT:` line for an answer the round was given (`unbuilt_in_report()`, 660 R5), or
    458 |     a reviewer's reply with no verdict or failing evidence; `gate` while no attempt judges the
    459 |     build as it stands; `fix` after a red attempt, at most `PATCH_FIXES` times; `review` while a due review
        |                                                                                                     ^^^^^^^
    460 |     (`patch_review_due()`) lacks a reviewer: the roles that raised what the round builds
    461 |     (`raised_roles()`), or the run's full panel when none did (651 R5), security added on a
        |

    Found 1 error.

### Call 139

Command:
    uv run --group dev ruff check . 2>&1 | tail -1; uv run --group dev ruff format --check . 2>&1 | tail -1; git status --short
Exit: 0
Output:
    527 files already formatted
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/prompts/patch.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M tests/prompts/patch.txt
     M tests/test_factory_agent.py
     M tests/test_factory_loop.py
     M tests/test_factory_ui.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
    ?? .sdlc/work/660-reports-reads-and-fixed-nits/
    ?? tests/prompts/patch-mend-built.txt

### Call 140

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 660 > /tmp/check-660.log 2>&1; echo "exit: $?"; tail -40 /tmp/check-660.log
Exit: 0
Output:
    1 failed, 7 passed, 724 deselected in 1.55s
    The remote gate couldn't run: the static tests are red here, so the remote wasn't started. The gate to run here: ./check.sh --round.
    660-reports-reads-and-fixed-nits: [commands] round_remote couldn't run (exit 75), so [commands] check runs here
    All checks passed!
    527 files already formatted
    ..F.....                                                                 [100%]
    =================================== FAILURES ===================================
    ____________________ test_nothing_in_the_repo_is_forbidden _____________________

        def test_nothing_in_the_repo_is_forbidden() -> None:
    >       assert forbidden(ROOT, main_checkout() / LOCAL) == []
    E       assert ['tests/test_...r it.\\n\\n"'] == []
    E
    E         Left contains one more item: 'tests/test_factory_agent.py:2799: machine = f"Ran it in {root}/src and read .sdlc/work/<008> for it.\\n\\n"'
    E         Use -v to get more diff

    tests/test_nothing_local.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden - a...
    1 failed, 7 passed, 724 deselected in 1.43s

### Call 141

Command:
    grep -rn "_own_folder\|work/\" + \|\"work\" + \|work/{" tests/test_factory_agent.py tests/test_evidence_record.py | head -8
Exit: 0
Stages: 0 0
Output:
    tests/test_evidence_record.py:263:    assert out["evidence"] == {"record": f".sdlc/work/{NAME}/build/round-1.evidence.md",
    tests/test_evidence_record.py:430:    """R4: the record is written through `_own_folder()` and `_placeholders()`, so the repo's
    tests/test_evidence_record.py:436:    work, users, homes = "work" + "/", "/" + "Users/someone/", "/" + "home/someone/"
    tests/test_evidence_record.py:445:    assert f"<path-to-clone>/.sdlc/work/{NAME} <home>/x" in text
    tests/test_factory_agent.py:853:    assert "s-2" in _git(tree, "show", f"HEAD:.sdlc/work/{NAME}/runs/costs.jsonl")
    tests/test_factory_agent.py:926:    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/reviews/round-1/code.md", out
    tests/test_factory_agent.py:964:    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/decision.md", out
    tests/test_factory_agent.py:991:    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/{reply.relative_to(folder).as_posix()}"

### Call 142

Command:
    sed -n 2790,2810p tests/test_factory_agent.py
Exit: 0
Output:
        target.write_text(OWN_REPORT, encoding="utf-8")
        assert factory.own_report(None, target, False, "builder", "patch") == OWN_REPORT


    def test_a_kept_report_is_redacted_as_a_reply_is(tmp_path, capsys, monkeypatch, as_the_person):
        """660 R4: a kept write passes `_own_folder()`, `_placeholders()` and `_host_redacted()` as a
        reply does, and `agent` says it was the session's own (`own_report`)."""
        root, folder = _patch_open(tmp_path, capsys)
        target = factory.patch_path(folder, 1, "report")
        machine = f"Ran it in {root}/src and read .sdlc/work/<008> for it.\n\n"
        _writes(monkeypatch, target, machine + OWN_REPORT, ["See the report."])
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
        assert code == 0 and out["own_report"] is True, out
        filed = target.read_text(encoding="utf-8")
        assert str(root) not in filed and f"{factory.run_records.CLONE_MARK}/src" in filed, filed
        assert f".sdlc/work/{NAME} for it" in filed, filed

### Call 143

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_nothing_local.py "tests/test_factory_agent.py::test_a_kept_report_is_redacted_as_a_reply_is" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    9 passed in 1.82s

### Call 144

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 660 > /tmp/check-660.log 2>&1; echo "exit: $?"; grep -E "FAILED|passed|failed|error|couldn't|remote" /tmp/check-660.log | tail -30
Exit: 75
Output:
    660-reports-reads-and-fixed-nits: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 145

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 660 > /tmp/check-660.log 2>&1; echo "exit: $?"; grep -E "FAILED|passed|failed|error|couldn't|remote|slots" /tmp/check-660.log | tail -30
Exit: 0
Stages: 0 0
Output:
    Command did not complete within its 900s timeout and was moved to the background (ID: bxz2zzwqg). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-660-reports-reads-and-fixed-nits

### Call 146

Command:
    for i in $(seq 40); do grep -qE "passed|failed|couldn't|exit" /tmp/check-660.log 2>/dev/null && break; sleep 15; done; tail -c 1500 /tmp/check-660.log
Exit: 0
Output:
    remote-gate-time 151.613 tests/test_pull_request.py
    remote-gate-time 89.453 tests/test_register_github.py
    remote-gate-time 23.186 tests/test_register_move.py
    remote-gate-time 5.049 tests/test_registry.py
    remote-gate-time 32.167 tests/test_remote_gate.py
    remote-gate-time 6.527 tests/test_resolve.py
    remote-gate-time 0.256 tests/test_risk.py
    remote-gate-time 0.637 tests/test_ship_ledger.py
    remote-gate-time 2.001 tests/test_ship_marker.py
    remote-gate-time 2.215 tests/test_ship_rounds.py
    remote-gate-time 1.069 tests/test_short_questions.py
    remote-gate-time 2.276 tests/test_stalled.py
    remote-gate-time 10.869 tests/test_train_lifecycle.py
    remote-gate-time 2.694 tests/test_unrun.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other - AssertionError: assert ['never seen:...cts --record'] == []
    FAILED tests/test_modules.py::test_patch_round_defines_no_constant - AssertionError: ['factory = None', "NO_BUILT = 'names no - BUILT: line for'"]
    Remote gate red (red at gate (4): pytest, gate (3): pytest): run 52270141448
    660-reports-reads-and-fixed-nits: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $116 would carry it there

### Call 147

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_lifecycle.py -k "each_command_makes" 2>&1 | grep -E "^E |assert" | head -20
Exit: 75
Output:
    660-reports-reads-and-fixed-nits: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 148

Command:
    grep -n "never seen\|def test_each_command_makes\|_report(\|BUILT\|ANSWER\|decisions.md" tests/test_patch_lifecycle.py | head -30
Exit: 0
Stages: 0 0
Output:
    27:    "running": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n"},
    28:    "done": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "done": "DONE\nREVIEWED: no\n"},
    29:    "stopped": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "stop": "STOP\nWHY: red\n"},
    30:    "aside": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "aside": f"ASIDE\nWHY: {ASIDE_WHY}\n"},
    42:    (folder / "decisions.md").write_text(
    108:def test_each_command_makes_its_declared_transitions_and_no_other(

### Call 149

Command:
    sed -n 36,160p tests/test_patch_lifecycle.py
Exit: 0
Output:
    def _reading(root: Path, folder: Path) -> dict:
        """The change as `status` and the board read it: a factory run at `test`."""
        read = sdlc.run_records.reading(folder, _ledger(root))
        return {**read, "id": "008", "stage": "test", "mode": "factory"}


    def _signals(root: Path, folder: Path, run) -> list[str]:
        found = factory.landing.unbuilt_signals(root, folder)
        return [s for s in found if s.startswith("patch round")]


    def _offer(root: Path, folder: Path, run) -> tuple:
        offer = factory.patch_round.patch_offer(root, folder, "test")[0]
        return offer["round"], offer["running"]


    def _next(root: Path, folder: Path, run) -> tuple:
        out = factory.patch_round.patch_verdicts(root, folder, factory.load_config(root)[0])

### Call 150

Command:
    python3 - <<'EOF'
    p = "tests/test_patch_lifecycle.py"
    s = open(p).read()
    old_g = """def _green(root: Path, folder: Path, capsys) -> None:
        factory.patch_path(folder, 1, "report").write_text("Patched.\\n", encoding="utf-8")"""
    new_g = """# A report holding the line for the round's one answer, as one must to go on (660 R5).
    REPORT = "Patched.\\n- BUILT: D1: paged at 100\\n"


    def _green(root: Path, folder: Path, capsys) -> None:
        factory.patch_path(folder, 1, "report").write_text(REPORT, encoding="utf-8")"""
    old_f = """def _forged(root: Path, folder: Path, capsys) -> None:
        factory.patch_path(folder, 1, "report").write_text("Patched.\\n", encoding="utf-8")"""
    new_f = """def _forged(root: Path, folder: Path, capsys) -> None:
        factory.patch_path(folder, 1, "report").write_text(REPORT, encoding="utf-8")"""
    for o, n in ((old_g, new_g), (old_f, new_f)):
        assert s.count(o) == 1, o[:40]
        s = s.replace(o, n, 1)
    open(p, "w").write(s)

    p = "plugins/factory/scripts/patch_round.py"
    s = open(p).read()
    old = """# A patch report's problem naming the answers it holds no `- BUILT:` line for (660 R5), the
    # marker `_patch_task()` reads to send the builder's mend the `built` part.
    NO_BUILT = "names no - BUILT: line for"


    """
    assert s.count(old) == 1
    s = s.replace(old, "", 1)
    assert s.count("{NO_BUILT}") == 1 and s.count("NO_BUILT in p") == 1
    s = s.replace("{NO_BUILT}", "{factory.NO_BUILT}").replace("NO_BUILT in p", "factory.NO_BUILT in p")
    open(p, "w").write(s)

    p = "plugins/factory/scripts/factory.py"
    s = open(p).read()
    anchor = "def patch_asks(root: Path, folder: Path) -> dict[int, dict]:"
    assert s.count(anchor) == 1
    s = s.replace(anchor, """# A patch report's problem naming the answers it holds no `- BUILT:` line for (660 R5), the
    # marker `patch_round._patch_task()` reads to send the builder's mend the `built` part.
    NO_BUILT = "names no - BUILT: line for"


    """ + anchor, 1)
    open(p, "w").write(s)
    EOF
    grep -n "NO_BUILT" plugins/factory/scripts/*.py; grep -rn "\"Patched.\\\\n\"" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:4540:NO_BUILT = "names no - BUILT: line for"
    plugins/factory/scripts/patch_round.py:496:        problem = (f"{report.relative_to(folder).as_posix()}: {factory.NO_BUILT} {ids}, answers patch "
    plugins/factory/scripts/patch_round.py:1090:        and any(factory.NO_BUILT in p for p in v["problems"])
    tests/test_board.py:1696:BUILT_ALL = "Patched.\n" + "".join(f"- BUILT: D{n}: built\n" for n in range(1, 10))

### Call 151

Command:
    uv run --group dev ruff check . 2>&1 | tail -1; uv run --group dev ruff format --check . 2>&1 | tail -1; uv run --group dev pytest -q -p no:randomly tests/test_modules.py tests/test_patch_lifecycle.py tests/test_patch_round.py tests/test_prompts.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    527 files already formatted
    ....................................                                     [100%]
    396 passed in 77.96s (0:01:17)

### Call 152

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 660 > /tmp/check-660.log 2>&1; echo "exit: $?"; grep -E "FAILED|passed|failed|couldn't|Remote gate|slots" /tmp/check-660.log | tail -15
Exit: none (it ran in the background)
Output:
    Command running in background with ID: ba0eo4uhw. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-660-reports-reads-and-fixed-nits/cfb9d113-c2c1-4448-b85c-422586f9285a/tasks/ba0e

### Call 153

Command:
    for i in $(seq 55); do grep -qE "^exit: " "/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-660-reports-reads-and-fixed-nits/cfb9d113-c2c1-4448-b85c-422586f9285a/tasks/ba0eo4uhw.output" 2>/dev/null && break; sleep 15; done; cat "/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-660-reports-reads-and-fixed-nits/cfb9d113-c2c1-4448-b85c-422586f9285a/tasks/ba0eo4uhw.output"
Exit: 0
Output:
    exit: 0
    8 passed, 724 deselected in 1.34s
    Remote gate run 52273819937 dispatched
    Remote gate passed: run 52273819937
    ✔ Validation passed
    ✔ Validation passed

    [exited with code 0]

### Call 154

Command:
    uv run --quiet --script scripts/sdlc.py accept 660 2>&1 | grep -E '"passed"|warnings|"problems"'; git diff | grep -nE "^\+.*(if False|False and|    pass$|w != SET_ASIDE)" ; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
          "passed": true,
          "passed": true,
      "passed": true,
      "problems": [],
      "warnings": []
     18 files changed, 671 insertions(+), 61 deletions(-)

