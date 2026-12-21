# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b24dac60-2db4-4fdf-b5e5-29f021c28ed8
Task: build

### Call 1

Command:
    ls .sdlc/work/516-cards-say-whats-happening/ && cat .sdlc/work/516-cards-say-whats-happening/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/516-cards-say-whats-happening/
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

### Call 3

Command:
    cat .sdlc/work/516-cards-say-whats-happening/intent.md .sdlc/work/516-cards-say-whats-happening/spec.md .sdlc/work/516-cards-say-whats-happening/plan.md; ls .sdlc/work/516-cards-say-whats-happening/runs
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
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 4

Command:
    grep -n "_stopped\|_run_deploy\|_deploy_plan\|_step_deploy\|def _person\|DEPLOY_RECORD\|TAIL\|_open_deploys\|def deploy" scripts/closing.py | head -60; wc -l scripts/closing.py scripts/sdlc.py scripts/board.py scripts/board.html scripts/run_records.py plugins/factory/scripts/factory.py plugins/factory/scripts/train.py
Exit: 0
Output:
    1090:def _stopped(code: int | None, stdout: str, stderr: str) -> dict:
    1107:def _deploy_plan(cfg: dict | None, fallback: dict, number: str) -> dict | None:
    1121:def _open_deploys(c: _Close) -> list[str]:
    1371:        report["refusals"] += _open_deploys(c)
    1428:    if kind == "shipped" and (deploy := _deploy_plan(at, cfg, branch.split("-")[0])):
    1520:        _step_deploy(c)
    1529:    if not c.landed and (held := _open_deploys(c)):
    1708:def _step_deploy(c: _Close) -> None:
    1759:        outcome = _run_deploy(c.main, command)
    1771:def _run_deploy(main: Path, command: str) -> dict:
    1773:    (`sdlc._own_group()`), and say how it ended (`_stopped()`). Past `DEPLOY_TIMEOUT` its whole
    1791:    return _stopped(proc.returncode, stdout or "", stderr or "")
        1914 scripts/closing.py
       14537 scripts/sdlc.py
        1593 scripts/board.py
        2000 scripts/board.html
        3489 scripts/run_records.py
       13551 plugins/factory/scripts/factory.py
        2332 plugins/factory/scripts/train.py
       39416 total

### Call 5

Command:
    sed -n 1070,1135p scripts/closing.py; sed -n 1415,1440p scripts/closing.py; sed -n 1700,1800p scripts/closing.py
Exit: 0
Output:
                stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=sdlc.host_env(),
                **sdlc._own_group(),
            )  # fmt: skip
        except OSError as e:
            return {"state": "stopped", "exit": None, "why": f"didn't run: {e}"[:DEPLOY_LINE]}
        try:
            stdout, stderr = sdlc._communicate_whole(proc, DEPLOY_TIMEOUT)
        except subprocess.TimeoutExpired as e:
            tail = {"stdout": _tail(_said(e.stdout)), "stderr": _tail(_said(e.stderr))}
            line = f"timed out after {DEPLOY_TIMEOUT}s"
            return {"state": "stopped", "exit": None, "line": line, "tail": tail}
        return _stopped(proc.returncode, stdout or "", stderr or "")


    def _said(captured: bytes | str | None) -> str:
        """What a timed-out run captured, as text: `TimeoutExpired` holds bytes whatever the text
        mode, so they are decoded as UTF-8 with `errors="replace"`."""
        if isinstance(captured, bytes):
            return captured.decode("utf-8", errors="replace")
        return captured or ""

### Call 6

Command:
    grep -n "def deploy_line\|def deploys_of\|def deploy_ended\|def cmd_deployed\|land_deploy\|def deploy_record\|read as written\|def _apply_config\|\"deployed\"" scripts/sdlc.py | head -50
Exit: 0
Output:
    142:    "close", "deployed", "sync", "lookup", "config", "readiness", "drift", "record",
    271:        "land_deploy": None,
    641:def _apply_config(cfg: dict, data: dict) -> list[str]:
    4820:# entry in any other state, which only an earlier plugin wrote, is read as written (503).
    4835:def deploy_record(home: Path) -> dict[str, dict]:
    4872:def deploy_ended(entry: dict) -> str:
    4885:def deploy_line(change: str, entry: dict, train: bool = False, running: bool = False) -> str:
    4918:def deploys_of(home: Path) -> list[dict]:
    4946:def cmd_deployed(root: Path, ident: str) -> int:
    4971:    "deployed",

### Call 7

Command:
    sed -n 255,300p scripts/sdlc.py; sed -n 641,800p scripts/sdlc.py
Exit: 0
Output:
                found.update(layout="answers", guide=guide)
            return found
        if key == "review":
            return {
                "path": guide,
                "exists": True,
                "source": "plugin",
                "layout": "answers",
                "guide": None,
            }
        found = {"path": rel, "exists": False, "source": "host"}
        return found | ({"layout": "answers", "guide": guide} if guide else {})


    def project_doc(root: Path, cfg: dict) -> tuple[dict[str, dict], list[str]]:
        """The issue fields the project doc turns on, each with its lookup, and what's wrong with it.

        Its frontmatter names each field with `tracker` (the tracker's own list), a list of the values
        allowed, or any other text, a host command printing one value per line. No file, or a field
        left out or empty, is off: the issue gets the plugin's labels and its opener, nothing more."""

### Call 8

Command:
    sed -n 4810,4990p scripts/sdlc.py
Exit: 0
Output:
        "deployed",
        "the person's word that a landed change's stopped deploy is done: remove its entry from the "
        "deploy record, so the next close goes ahead; refused while it runs; runs nothing",
        arg("id", help="the change, e.g. 023"),
    )
    def cli_deployed(root: Path, home: Path, args) -> int:
        return cmd_deployed(root, args.id)


    def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
        """Append the factory's records ledger line for `text`, about to be written to the hand
        gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
        (pinned by `tests/test_records_ledger.py`): the factory reads a green hand gate only while the
        ledger vouches for it. Raises OSError when it can't, so no record is written unvouched."""
        where = _ledger_dir(root)
        if where is None:
            raise OSError("no git common dir to keep the records ledger in")
        line = run_records.ledger_line(folder.name, path.relative_to(folder).as_posix(), text)
        fd = os.open(where / run_records.RECORDS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
        try:

### Call 9

Command:
    grep -n "def deploy_said\|def _deploy_stop\|deploy_said" plugins/factory/scripts/*.py | head; grep -n "deploy_stop\|deploy_said" plugins/factory/scripts/autopilot.py | head
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:1371:    (`landing.deploy_said()`); None when there is none. A close that ran none has no state."""
    plugins/factory/scripts/autopilot.py:1374:            return f"{d['change']}'s deploy {factory.train.deploy_said(d)}"
    plugins/factory/scripts/train.py:1714:def deploy_said(deploy: dict) -> str:
    plugins/factory/scripts/train.py:1730:def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    plugins/factory/scripts/train.py:1746:        reasons.append(f"its deploy {deploy_said(deploy)}")
    1363:    if stopped and (why := deploy_stop(run_out.get("deploys") or [], landed)):
    1364:        got["deploy_stop"] = why
    1368:def deploy_stop(deploys: list[dict], landed: list[str]) -> str | None:
    1371:    (`landing.deploy_said()`); None when there is none. A close that ran none has no state."""
    1374:            return f"{d['change']}'s deploy {factory.train.deploy_said(d)}"
    1549:    if got.get("deploy_stop") and not state.get("deploy_stop"):
    1550:        state["deploy_stop"] = got["deploy_stop"]
    1635:            ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
    1663:    if why := state.get("deploy_stop"):

### Call 10

Command:
    sed -n 1700,1760p plugins/factory/scripts/train.py; sed -n 1360,1380p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        # A landed change's deploy that stopped (448 R14, 488 R14) ends the run: `sdlc.py close`
        # refuses every later close until the person says `deployed`, so no train after it could land.
        if stopped and (why := deploy_stop(run_out.get("deploys") or [], landed)):
            got["deploy_stop"] = why
        return got


    def deploy_stop(deploys: list[dict], landed: list[str]) -> str | None:
        """The first landed change's deploy in any state but `done` (488 R14), as the run's end names
        it: `<change>'s deploy stopped (exit <n>): <line>`, in the train's words
        (`landing.deploy_said()`); None when there is none. A close that ran none has no state."""
        for d in deploys:
            if d.get("change") in landed and d.get("state") not in (None, "done"):
                return f"{d['change']}'s deploy {factory.train.deploy_said(d)}"
        return None


    def pushed(main: Path, name: str) -> bool:
        """Whether change `name`'s `Close` commit is on its base branch's upstream: its close pushed."""
        base = factory._base(main)

### Call 11

Command:
    grep -n "^def test_\|^@pytest\|^def _\|^[A-Z_]* = " tests/test_deploy.py | head -120; wc -l tests/test_deploy.py
Exit: 0
Output:
    547:@pytest.mark.parametrize(
    556:def test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing(
    578:def test_a_dropped_change_runs_no_deploy_and_is_never_refused(
    596:AT = "2026-12-20T04:41:00+00:00"
    597:DEPLOYING = {"state": "deploying", "command": "make deploy 9", "at": AT}
    598:STOPPED = {
    602:WAY = "once you've done what it says, sdlc.py deployed 009"
    604:PENDING = {"state": "pending", "command": "make deploy 9", "steps": ["make deploy 9"],
    606:OWED = {"state": "owed", "steps": ["./a 9", "./b"], "command": "./a 9", "exit": 77,
    610:@pytest.mark.portable
    611:@pytest.mark.parametrize(
    630:def test_each_deploy_line_says_only_what_happened(entry, running, said) -> None:
    644:def test_deploys_of_tries_the_lock_and_never_makes_one(tmp_path) -> None:
    675:def test_an_entry_in_a_state_no_reader_knows_is_shown_as_written(tmp_path) -> None:
    698:@pytest.mark.parametrize("kind", ["running", "crashed", "stopped", "old"])
    699:def test_close_refuses_while_another_deploy_is_open(tmp_path, capsys, monkeypatch, kind) -> None:
    723:def test_the_merge_checks_again_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    741:def test_deployed_removes_the_entry_and_refuses_none(tmp_path, capsys, monkeypatch) -> None:
    769:def test_deployed_refuses_a_running_deploy(tmp_path, capsys, monkeypatch) -> None:
         786 tests/test_deploy.py

### Call 12

Command:
    sed -n 1,260p tests/test_deploy.py
Exit: 0
Output:
    @pytest.mark.skipif(not hasattr(os, "killpg"), reason="a process group is POSIX's")
    def test_a_hung_deploy_and_what_it_started_are_ended(tmp_path, capsys, monkeypatch) -> None:
        """488 R3: past `DEPLOY_TIMEOUT` the deploy's whole group is killed, a process it started in
        the background included, never its `sh` alone; it is stopped with no exit, `timed out after
        <N>s`, and what it printed before the kill."""
        pid = tmp_path / "pid"
        body = f'sleep 30 &\necho $! > "{pid}"\necho migrating the drafts\nsleep 30\n'
        root = _repo(tmp_path, _script(tmp_path, body))
        _, branch = _shipped(root)
        monkeypatch.setattr(sdlc.closing, "DEPLOY_TIMEOUT", 1)
        code, out = _close(root, capsys, monkeypatch)
        assert code == 0
        deploy = out["deploy"]
        assert (deploy["state"], deploy["exit"], deploy["line"]) == (
            "stopped", None, "timed out after 1s"
        )  # fmt: skip
        assert "migrating the drafts" in deploy["tail"]["stdout"], deploy
        assert _record(root)[branch]["state"] == "stopped"

### Call 13

Command:
    sed -n 395,420p tests/test_deploy.py; sed -n 590,786p tests/test_deploy.py
Exit: 0
Output:
    def test_deployed_refuses_a_running_deploy(tmp_path, capsys, monkeypatch) -> None:
        """488 R12: while a close holds the change's deploy lock, `deployed` refuses, saying its
        deploy is running, and writes nothing; once it is free, it removes the entry."""
        root = _repo(tmp_path, "")
        _owe(root, "009-other", DEPLOYING)
        before = (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes()
        monkeypatch.chdir(root)
        capsys.readouterr()
        fd = _held(root, "009-other")
        try:
            assert sdlc.cmd_deployed(root, "009") == 1
        finally:
            os.close(fd)
        [why] = json.loads(capsys.readouterr().out)["refusals"]
        assert "009-other" in why and "running" in why, why
        assert (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes() == before
        assert sdlc.cmd_deployed(root, "009") == 0
        assert _record(root) == {}

### Call 14

Command:
    grep -n "def card_reading\|def patch_reading\|def _round\b\|def _round(\|def round_gate\|PATCH_RECORDS\|PATCH_ASK_RE\|PATCH_WHY_RE\|def _vouched_record\|def vouched\|def _patch" scripts/run_records.py | head -40
Exit: 0
Output:
    1118:PATCH_ASK_RE = re.compile(r"^patch-(\d+)\.ask\.md$")
    1119:PATCH_WHY_RE = re.compile(r"^WHY: (.+?)\s*$")
    1120:PATCH_RECORDS = {
    1148:def _vouched_record(folder: Path, rel: str, ledger: Path | None) -> str | None:
    1292:    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    1295:        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
    1301:def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    1304:    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    1306:        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
    1314:                (m.group(1) for x in stop.splitlines() if (m := PATCH_WHY_RE.match(x))), None
    1445:def card_reading(folder: Path, problems: list[str], ledger: Path | None = None) -> dict:
    1513:def _round(
    1549:def round_gate(folder: Path, rel: str, ledger: Path | None) -> str | None:
    2641:def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:

### Call 15

Command:
    sed -n 1100,1340p scripts/run_records.py
Exit: 0
Output:
    def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
        """The run of `OPTION_RE` and `WHY_RE` lines `lines` starts with, as options in their order
        and the first why; the first line that is neither ends it."""
        options, why = [], None
        for line in lines:
            if m := OPTION_RE.match(line):
                options.append({"option": m.group(1), "notes": m.group(2)})
            elif m := WHY_RE.match(line):
                why = why or m.group(1)
            else:
                break
        return options, why


    def open_ledger(folder: Path) -> dict:
        """The ledger's lines still open, as ship reads them (254): `assumed`, each unticked default
        as `{"id", "by", "text", "options", "why", "line"}` (`sub_lines()`, `line` from 1), `blocking`,
        each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
        for an open box that won't read, a line for each open blocking line (ship's yes can't answer
        one), or a file that won't read. A look or finding line is never listed, open or not, nor is

### Call 16

Command:
    sed -n 1440,1580p scripts/run_records.py
Exit: 0
Output:
    def accept_verdict(folder: Path) -> str | None:
        """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
        or `FAIL`; None before one ran, or when its last attempt has no verdict line."""
        try:
            attempts = gate_attempts(folder / LAND_ACCEPT)
        except OSError:
            return None
        return attempts[-1]["verdict"] if attempts else None


    def reviewed(folder: Path, n: int) -> int:
        """How many replies in `reviews/round-<n>/` hold a verdict `opening()` reads, `verified.md`
        aside."""
        count = 0
        for file in (folder / "reviews" / f"round-{n}").glob("*.md"):
            if file.name == VERIFIED:
                continue
            lines = file.read_text(encoding="utf-8", errors="replace").splitlines()

### Call 17

Command:
    grep -n "PATCH_ANSWER_RE\|PATCH_KEPT_RE\|PATCH_DIRECTION_RE\|def read_patch_ask\|run_records.PATCH_ASK_RE\|run_records.PATCH_WHY_RE\|def patch_state\|def patch_rounds" plugins/factory/scripts/*.py scripts/*.py tests/*.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4081:PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")
    plugins/factory/scripts/factory.py:4082:PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
    plugins/factory/scripts/factory.py:4083:PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    plugins/factory/scripts/factory.py:4094:def patch_rounds(folder: Path) -> list[int]:
    plugins/factory/scripts/factory.py:4097:        run_records.PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")
    plugins/factory/scripts/factory.py:4102:def read_patch_ask(folder: Path, k: int) -> dict | None:
    plugins/factory/scripts/factory.py:4112:        if m := PATCH_ANSWER_RE.match(line):
    plugins/factory/scripts/factory.py:4114:        elif m := PATCH_KEPT_RE.match(line):
    plugins/factory/scripts/factory.py:4116:        elif m := PATCH_DIRECTION_RE.match(line):
    plugins/factory/scripts/factory.py:4140:def patch_state(root: Path, folder: Path) -> dict | None:
    plugins/factory/scripts/factory.py:4153:                (m.group(1) for x in lines if (m := run_records.PATCH_WHY_RE.match(x))), None

### Call 18

Command:
    sed -n 4060,4165p plugins/factory/scripts/factory.py; grep -rn "PATCH_ANSWER_RE\|PATCH_KEPT_RE\|PATCH_DIRECTION_RE\|factory.PATCH_" plugins/factory/scripts/ tests/ | grep -v "^plugins/factory/scripts/factory.py:408" | head
Exit: 0
Output:
            return {"round": k, "state": "running", "why": None}
        return None


    def done_patches(root: Path, folder: Path) -> set[int]:
        """The patch rounds that ended `done`: a vouched ask record and a vouched done record."""
        return {
            k
            for k in patch_rounds(folder)
            if vouched(root, folder, patch_path(folder, k, "ask"))
    plugins/factory/scripts/patch_round.py:50:        m = factory.PATCH_WORDS_RE.match(line)
    plugins/factory/scripts/patch_round.py:272:        f"{gate} gates it (up to {factory.PATCH_FIXES} fixes), {review}, the decision and the "
    plugins/factory/scripts/patch_round.py:294:        f"Gate: {check or 'none'}, on the round's own paths, up to {factory.PATCH_FIXES} fixes",
    plugins/factory/scripts/patch_round.py:410:        if len(attempts) > factory.PATCH_FIXES:
    plugins/factory/scripts/patch_round.py:462:        done = f"{factory.PATCH_DONE}\nREVIEWED: {reviewed}\n"
    plugins/factory/scripts/patch_round.py:469:        writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\nWHY: {why}\n")]
    plugins/factory/scripts/patch_round.py:504:    step = factory.PATCH_TASK_STEP[task]
    plugins/factory/scripts/landing.py:964:        said = next((m.group(1) for x in lines if (m := factory.PATCH_REVIEWED_RE.match(x))), "no")
    plugins/factory/scripts/factory.py:4112:        if m := PATCH_ANSWER_RE.match(line):
    plugins/factory/scripts/factory.py:4114:        elif m := PATCH_KEPT_RE.match(line):

### Call 19

Command:
    grep -n "KEPT_APART\|def test_no_factory_script_defines\|run_records" tests/test_modules.py | head -20; grep -n "patch\|def next_action\|def _card\|card_reading\|deploys_of\|def _entry\|progress\"\]\|\"progress\"" scripts/board.py | head -60
Exit: 0
Output:
    1998:    factory = _load("factory_run_records_test", FACTORY_PY)
    1999:    for script, mod in (("sdlc", sdlc.run_records), ("factory", factory.run_records)):
    2002:    assert sdlc.run_records is not factory.run_records, "each script loads its own"
    46:`deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,
    187:        "deploys": sdlc.deploys_of(home),
    281:            if card.get("progress"):
    282:                card["progress"]["unattended"] = True
    464:def _entry(
    551:        entry.update(sdlc.run_records.card_reading(folder, problems, ledger))
    575:        entry["progress"] = read(
    580:        if entry["progress"] and entry["progress"]["kind"] == "build":
    581:            entry["progress"]["plan"] = read(
    614:    landing = entry.get("progress") or {}
    799:    landing = entry.get("progress") or {}
    1233:def next_action(entry: dict) -> str:
    1248:    landing = entry.get("progress") or {}
    1348:    if stage == "test" and (entry.get("patch") or {}).get("state") == "running":
    1349:        # A patch round under way (456 R5): the factory's, as a landing in flight is.
    1351:            f"the factory is patching it, in patch round {entry['patch']['round']}: wait for it, "
    1355:        # Answers the build doesn't follow (456 R6): a patch round builds them first.

### Call 20

Command:
    sed -n 464,640p scripts/board.py
Exit: 0
Output:
        entry["held"] = (
            read(sdlc.run_records.HELD.as_posix(),
                 lambda: sdlc.run_records.held(folder), None)
            if rec["stage"] in ("plan", "design")
            else None
        )  # fmt: skip
        # When the hold was made (455 R7), for how long it has waited.
        entry["held_since"] = sdlc.run_records.held_since(folder) if entry["held"] else None
        # A run upgraded to Tier 2 (401): at `plan`, its factory run drafts the spec, never a hand.
        entry["upgraded"] = rec["stage"] == "plan" and sdlc.run_records.upgraded(folder)
        # What an approving hold approves (303), so its next step names the approved run.
        entry["held_approves"] = sdlc.run_records.held_approves(folder) if entry["held"] else None
        entry["problems"] = problems
        entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
        # A step its supervisor owes, with nothing running on it (435 R11), as `status` reads it.
        if entry["mode"] == "factory":
            entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        fields = read(
            sdlc.run_records.OWED.as_posix(),
            lambda: (stall or sdlc._stall_reading(home))(folder, entry),

### Call 21

Command:
    sed -n 1233,1400p scripts/board.py
Exit: 0
Output:
            # A change held until what it waits on lands (291): the wait, then the factory's build.
            return step
        if stage == "plan" and tier == 2 and entry.get("upgraded"):
            # A run upgraded to Tier 2 (401): its spec-writer drafts the spec, asked in its build.
            return (
                "its factory run drafts the spec: follow it in the session running "
                f"/sdlc-factory:build {entry['id']} (rerun it if that session ended)"
            )
        if stage == "plan":
            return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
        if stage == "design":
            return "plan mode, then build it"
        if stage == "build":
            return "build it, then /sdlc:ship"
        return "/sdlc:ship"


    def file_at(root: Path, change: str, rel: str) -> Path | None:
        """The file `rel` of the folder of change `change`, one the board shows, or None: a path that
        leaves the folder, by `..`, by being absolute or through a link, is never served."""

### Call 22

Command:
    grep -n "PRECEDENCE\|^BOTH\|def test_rounds_are_labelled\|def test_the_deploy_drawer\|patch\|node\b\|def _node\|def _run_page\|deployWords\|deployView" tests/test_board.py | head -80; wc -l tests/test_board.py
Exit: 0
Output:
    2909:def test_train_order_reads_as_read_train(tmp_path: Path, monkeypatch, text: str) -> None:
    2914:    monkeypatch.setattr(factory.train, "train_path", lambda root: path)
    2970:def test_no_train_no_lock_probe(repo, monkeypatch) -> None:
    2973:    monkeypatch.setattr(board, "train_run_held", lambda home: calls.append(home) or True)
    2989:def test_a_train_with_no_loop_running_needs_you(repo, monkeypatch, capsys, stage) -> None:
    3002:    assert _placed(_status(repo, monkeypatch, capsys)[0])["030"] == LABEL["needs-you"]
    3006:        placed = _placed(_status(repo, monkeypatch, capsys)[0])
    3053:def test_rounds_are_labelled_b_and_landings_l() -> None:
    3159:def test_status_lists_a_stopped_landing_under_needs_you(repo, monkeypatch, capsys) -> None:
    3168:    out, a = _status(repo, monkeypatch, capsys)
    3188:# The drawer's ids, each a stand-in node, and a `fetch` whose responses the test releases in the
    3216:    """The page's `show()` and `paint()`, run under node over the stand-in DOM."""
    3227:        ["node", "-e", program],
    3236:@needs_node
    3248:@needs_node
    3272:def test_a_green_hand_gate_clears_a_gate_reason_until_an_edit(repo, capsys, monkeypatch) -> None:
    3289:    assert "040" not in _status(repo, monkeypatch, capsys)[0].split("■ Needs you")[1]
    3318:def test_a_ready_with_shown_notes_is_ready(repo, monkeypatch, capsys) -> None:
    3331:    assert "042" not in _status(repo, monkeypatch, capsys)[0].split("■ Needs you")[1]
        7087 tests/test_board.py

### Call 23

Command:
    sed -n 1515,1670p tests/test_board.py
Exit: 0
Output:
        entry = _in_states(high[1], low[1])
        if entry is None:
            pytest.skip(f"{high[0]} and {low[0]} set different stages")
        one = [k for k in ("progress", "shipping") if k in high[1] and k in low[1]]
        if high is not low and one:
            pytest.skip(f"{high[0]} and {low[0]} are two readings of one record")
        assert board.next_action(entry) == BOTH.get((high[0], low[0]), high[2])


    @pytest.mark.portable
    def test_a_restart_the_person_chose_names_its_build() -> None:
        """465 R9: an escalation whose reconsider line the person answered `restart` names the build
        that restarts it, never ship or a patch round."""
        entry = _in_states({"stage": "test", "decision": "ESCALATE",
                            "needs": ["restart it: /sdlc-factory:build 016"]})  # fmt: skip
        assert board.next_action(entry) == "/sdlc-factory:build 016 restarts it from its spec"


    @pytest.mark.portable
    def test_a_card_with_a_problem_and_a_decision_names_both(repo) -> None:

### Call 24

Command:
    sed -n 3040,3070p tests/test_board.py; grep -n "deploy" tests/test_board.py | head -60
Exit: 0
Output:
    6147:    assert got["attrs"]["class"] == f"card deploy {column}", got["attrs"]
    6148:    assert got["attrs"]["data-deploy"] == d["change"]
    6153:    assert "const landingDeploys = deploys.filter((d) => d.running);" in render
    6154:    assert "const yourDeploys = deploys.filter((d) => !d.running);" in render
    6156:    assert "[...seeds.map(seedCard), ...going.map(deployCard), ...cards.map(card)]" in render
    6164:def test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on() -> None:
    6165:    """488 R10: a stopped deploy's drawer shows its command and how it ended (`exited <n>`, `never
    6167:    `sdlc.py deployed <NNN>` to copy and `/sdlc-factory:land` while a train holds it; a crashed
    6171:    view = _run_cards("deployView(input)", stopped)
    6173:    assert "make deploy 291" in said and "exited 77" in said, said
    6177:    assert _copies(view) == ["sdlc.py deployed 291"]
    6179:    trained = _run_cards("deployView(input)", {**stopped, "train": True})
    6180:    assert _copies(trained) == ["sdlc.py deployed 291", "/sdlc-factory:land"]
    6181:    never = _text(_run_cards("deployView(input)", DEPLOYS["never"]))
    6182:    assert "never ran: the push was refused" in never and "make deploy 292" in never, never
    6183:    assert "timed out" in _text(_run_cards("deployView(input)", DEPLOYS["timed out"]))
    6184:    crashed = _run_cards("deployView(input)", DEPLOYS["crashed"])
    6187:    running = _run_cards("deployView(input)", DEPLOYS["running"])
    6188:    assert "make deploy 290" in _text(running) and _copies(running) == []
    6189:    assert "exit 77" in _text(_run_cards("deployMeta(input)", stopped))

### Call 25

Command:
    sed -n 6040,6230p tests/test_board.py
Exit: 0
Output:
            body = re.search(rf"^function {name}\([^)]*\) \{{(.*?)^\}}", script, re.S | re.M)
            assert "h(" in body.group(1), name
        assert "openDeploy(b.dataset.deploy)" in script
        assert "if (open && open.deploy) paintDeploy();" in script
        # 501: its entry gone, the drawer names no cause, since a rerun's exit 0 clears it too.
        assert "`No open deploy for ${open.deploy} now.`" in script
        assert "deployed cleared it" not in script
        close = re.search(r"^function closeDrawer\(\) \{(.*?)^\}", script, re.S | re.M).group(1)
        assert "data-deploy" in close


    @pytest.mark.portable
    def test_icons_are_built_never_parsed() -> None:
        """455 R14: one SVG builder makes every SVG node by name in the SVG namespace and sets each
        attribute alone; every icon comes through `icon()` with a label; no sink is used."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        _, script = _page_parts()
        builder = re.search(r"^function svgEl\(tag, attrs, \.\.\.children\) \{.*?^\}$", script,
                            re.S | re.M).group(0)  # fmt: skip
        assert "document.createElementNS(SVG_NS, tag)" in builder and "setAttribute" in builder

### Call 26

Command:
    grep -n "^function deploy\|^function roundRows\|^function progressNotes\|now-line\|^function nowLine\|^function card(\|^function h(\|^function copyBtn\|^function copy\|data-copy" scripts/board.html | head -40
Exit: 0
Output:
    268:.now-line { font-size: 12px; color: var(--accent); font-weight: 600; }
    545:function h(tag, attrs, ...children) {
    867:function roundRows(c) {
    889:    parts.push(h("div", { class: "now-line" }, `→ now: ${land ? `landing${p.round ? ` L${p.round}` : ""} · ` : ""}${said}`));
    897:function progressNotes(p) {
    1055:function card(c) {
    1144:function deployWords(d) {
    1147:function deployCard(d) {
    1157:function deployMeta(d) {
    1166:function deployEnded(d) {
    1181:function deployView(d) {
    1211:function copyable(command) {
    1213:    h("button", { type: "button", class: "copy", "data-copy": command, "aria-label": "Copy command",
    1968:  const copy = e.target.closest("[data-copy]");

### Call 27

Command:
    sed -n 780,935p scripts/board.html; sed -n 1140,1220p scripts/board.html
Exit: 0
Output:
    // A seed's kind (455 R25): a tinted pill with its icon, a bug's severity beside its word.
    const KIND_ICONS = { bug: "bug", idea: "bulb", nit: "sparkle" };
    function kindPill(r) {
      const words = r.kind === "bug" && r.severity ? `bug · ${r.severity}` : r.kind;
      return h("span", { class: `kind ${r.kind}` }, icon(KIND_ICONS[r.kind] || "bulb", r.kind), words);
    }

    // A command the person can copy (455 R27): marked as one, then its button, an icon its only
    // content, so its feedback goes to its label, never its text.
    function copyable(command) {
      return h("div", { class: "next cmd" }, h("code", {}, command),
        h("button", { type: "button", class: "copy", "data-copy": command, "aria-label": "Copy command",
          title: "Copy command" }, icon("copy", "copy")));
    }

    // One seed in the register's view: what `status --all` prints of it and the lines it carries.
    // The one `status` recommends next is marked, in its text and for assistive tech. A waiting row
    // has no command, so nothing to copy.
    function seedRow(r, next) {

### Call 28

Command:
    grep -n "deploys_of\|\"deploys\"\|d\[\"said\"\]\|deploy\[\"said\"\]\|\[\"tail\"\]" scripts/sdlc.py | head -20; grep -rn "deploy_record\|DEPLOY_RECORD\|\"stopped\"" plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    4918:def deploys_of(home: Path) -> list[dict]:
    14061:    running = [d for d in a.get("deploys") or [] if d.get("running")]
    14281:    deploys = [d for d in a.get("deploys") or [] if not d.get("running")]
    14366:                          "deploys": deploys_of(home)}))  # fmt: skip
    14369:    a["deploys"] = deploys_of(home)
    plugins/factory/scripts/landing.py:1358:    if state and state["state"] == "stopped":

### Call 29

Command:
    sed -n 14275,14305p scripts/sdlc.py; grep -rn "deploy" plugins/factory/scripts/landing.py | grep -v "^.*#" | head -20
Exit: 0
Output:
    plugins/factory/scripts/landing.py:43:The host's deploy, the base branch's `[commands] land_deploy`, is never one of the factory's: `land
    plugins/factory/scripts/landing.py:45:is only named: a `deploy` signal on every change (`base_deploy()`), so no batch that deploys
    plugins/factory/scripts/landing.py:47:deploy stopped, in any state but done, the change landed (`train.py`'s `_deploy_stop()`, 488),
    plugins/factory/scripts/landing.py:48:with each close's deploy in the exit JSON's `deploys`.
    plugins/factory/scripts/landing.py:860:    the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's cleanup (448
    plugins/factory/scripts/landing.py:895:        if c.get("deploy"):
    plugins/factory/scripts/landing.py:896:            lines.append(f"  Deploy after its close: {c['deploy']}")
    plugins/factory/scripts/landing.py:1031:    "person", "shown", "cases", "probe", "deploy", "commands", "nits", "held", "unread",
    plugins/factory/scripts/landing.py:1035:def base_deploy(root: Path) -> str | None:
    plugins/factory/scripts/landing.py:1036:    """The base branch's `[commands] land_deploy` (448 R12), its leading `!` dropped, `{id}` left
    plugins/factory/scripts/landing.py:1040:    command = factory._base_command(root, base, "land_deploy") if base else None
    plugins/factory/scripts/landing.py:1072:    ("commands", "land_deploy"), ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    plugins/factory/scripts/landing.py:1508:    if deploy := base_deploy(worktree):
    plugins/factory/scripts/landing.py:1509:        add("deploy", f"its deploy runs after its close: {_deploy_for(deploy, folder.name)}")
    plugins/factory/scripts/landing.py:1555:def _deploy_for(command: str, change: str) -> str:
    plugins/factory/scripts/landing.py:1556:    """A base command (its deploy or cleanup) as close runs it for `change`: `{id}` its number."""
    plugins/factory/scripts/landing.py:1565:    deploy: str | None = None,
    plugins/factory/scripts/landing.py:1588:    not gated, and why, in place of the gate's clause (217 R7). With `deploy` (the base branch's
    plugins/factory/scripts/landing.py:1589:    `land_deploy`, `base_deploy()`), a clause names each change's deploy, run by its close (448
    plugins/factory/scripts/landing.py:1648:    if deploy:

### Call 30

Command:
    grep -n "deploy_said\|deploy_line" tests/*.py | grep -v "test_deploy.py\|test_board.py" | head -20
Exit: 0
Output:
    tests/test_modules.py:214:    "deploy_said",

### Call 31

Command:
    sed -n 195,240p tests/test_modules.py; grep -n "deploy" tests/test_train.py | head -40
Exit: 0
Output:
    5961:def test_train_run_stops_after_a_close_whose_deploy_stopped(
    5962:    tmp_path, capsys, monkeypatch, deploy, said
    5964:    """488 R13: a `land --close` whose `deploy.state` is anything but `done` stops the loop with
    5966:    what its output says, `sdlc.py deployed`, then the landing again; and the exit JSON lists
    5967:    each close's deploy."""
    5968:    result = {"out": {"done": ["merge"], "deploy": deploy}}
    5975:        "do what its output says (sdlc.py status shows its last lines); then sdlc.py deployed "
    5980:    assert out["deploys"] == [{"change": "002-bb", **deploy}]
    5984:def test_a_refused_push_and_a_stopped_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
    5986:    deploy = {"state": "stopped", "exit": None, "command": "make deploy 002",
    5988:    result = {"out": {"done": ["merge"], "push_failed": "rejected", "deploy": deploy}}
    5992:        "002-bb landed, but its push was refused and its deploy stopped (never ran: the push was "
    5997:        f"deployed 002; then {factory.train.RERUN}"
    6002:def test_a_ran_false_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    6003:    """488 R13: a close that ran no deploy (`ran: false`, no state) is no deploy stop."""
    6004:    why = "its record holds no deploy to run"
    6005:    deploy = {"command": "make deploy 002", "ran": False, "why": why}
    6006:    result = {"out": {"done": ["merge"], "deploy": deploy}}
    6012:def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    6013:    result = {"out": {"done": ["merge", "deploy"], "deploy": {"state": "done"}}}

### Call 32

Command:
    sed -n 5920,6025p tests/test_train.py; grep -n "deploy" tests/test_autopilot.py | head -30
Exit: 0
Output:
    3504:    """448 R14: a train stopped on a landed change's owed or failed deploy is a `deploy_stop`
    3510:    batch = [{"change": name, "signal_kinds": ["deploy"], "signals": ["x"]}]
    3511:    stopped = {"next": "close", "change": name, "reason": "008-one landed, but its deploy stopped"}
    3512:    deploys = [{"change": name, "state": "stopped", "exit": 77, "command": "make deploy 8",
    3515:            "train": {"landed": [name], "stopped": stopped, "deploys": deploys}}  # fmt: skip
    3522:    assert got["deploy_stop"] == f'{name}\'s deploy stopped (exit 77): {{"run": "./admin.sh 8"}}'
    3525:    assert state["deploy_stop"] == got["deploy_stop"]
    3526:    assert ap.end_reason(state).endswith(got["deploy_stop"]) and "deploy" in ap.end_reason(state)
    3529:    outs["train"] = {"landed": [name], "stopped": stopped, "deploys": never}
    3530:    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
    3531:        f"{name}'s deploy stopped (never ran: the push was refused)"
    3534:    outs["train"] = {"landed": [name], "stopped": stopped, "deploys": older}
    3535:    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
    3536:        f"{name}'s deploy stopped (exit 4): it broke"
    3538:    outs["train"] = {"landed": [name], "deploys": [{"change": name, "state": "done"}]}
    3539:    assert "deploy_stop" not in ap.land_batch(tmp_path, state, [name])
    3542:def test_a_deploy_stop_ends_the_run_and_begins_no_train_after(
    3545:    """448 R14: a landing whose train stopped on a deploy ends the run once the steps in flight
    3546:    are done, its reason naming the deploy, and no train begins after it."""
    3559:                "stopped": {"next": "close", "change": name, "reason": "deploy stopped"},

### Call 33

Command:
    grep -n "deploy" tests/test_status.py | head -30; grep -n "land_deploy\|def test_a_host_with_nothing_gets_null_commands" tests/test_config_resolution.py | head
Exit: 0
Output:
    319:    said = ("293-open-five's deploy stopped (no exit); once you've done what it says, "
    320:            "sdlc.py deployed 293")  # fmt: skip
    321:    [d] = data["deploys"]
    328:def test_a_stopped_deploy_shows_its_last_lines(tmp_path, capsys, monkeypatch) -> None:
    329:    """488 R9: a stopped deploy is a Needs you line followed by its kept tail, indented and
    333:    _deploys(root)
    335:    said = ('291-open-three\'s deploy stopped (exit 77): {"run": "./admin.sh 291"}; once you\'ve '
    336:            "done what it says, sdlc.py deployed 291")  # fmt: skip
    341:    never = ("292-open-four's deploy stopped (never ran: the push was refused); once you've done "
    342:             "what it says, sdlc.py deployed 292")  # fmt: skip
    347:def test_status_names_the_landing_when_a_train_holds_the_deploy(
    350:    """463 R8: with the factory's train state naming the change in its `order`, its deploy's way
    353:    _deploys(root)
    37:def test_a_host_with_nothing_gets_null_commands_and_the_plugins_files(tmp_path: Path, capsys):
    204:def test_land_deploy_is_a_known_key_unset_by_default(tmp_path: Path, capsys):
    205:    """448 R1: `[commands] land_deploy`, the deploy close runs after a change lands, is null until a
    208:    assert out["commands"]["land_deploy"] is None
    211:    (host / "config.toml").write_text('[commands]\nland_deploy = "make deploy {id}"\n')
    213:    assert out["commands"]["land_deploy"] == "make deploy {id}"
    214:    assert not any("land_deploy" in w for w in out["warnings"])

### Call 34

Command:
    sed -n 1,70p tests/test_config_resolution.py; sed -n 195,220p tests/test_config_resolution.py; sed -n 240,345p tests/test_status.py
Exit: 0
Output:
        assert needs[0] == "■ Needs you: 1" and f"  ⧗ {said}" in needs, needs


    def test_a_stopped_deploy_shows_its_last_lines(tmp_path, capsys, monkeypatch) -> None:
        """488 R9: a stopped deploy is a Needs you line followed by its kept tail, indented and
        exactly as kept, stdout's then stderr's, each under its stream's name; one that never ran
        has no tail to show."""
        root = _repo(tmp_path)
        _deploys(root)
        needs = _section(_status(root, capsys, monkeypatch), "Needs you")
        said = ('291-open-three\'s deploy stopped (exit 77): {"run": "./admin.sh 291"}; once you\'ve '
                "done what it says, sdlc.py deployed 291")  # fmt: skip
        at = needs.index(f"  ⧗ {said}")
        shown = ["      stdout:", *(f"        {ln}" for ln in TAIL["stdout"]),
                 "      stderr:", *(f"        {ln}" for ln in TAIL["stderr"])]  # fmt: skip
        assert needs[at + 1 : at + 1 + len(shown)] == shown, needs
        never = ("292-open-four's deploy stopped (never ran: the push was refused); once you've done "
                 "what it says, sdlc.py deployed 292")  # fmt: skip
        after = needs[needs.index(f"  ⧗ {never}") + 1 :]
        assert not after or not after[0].startswith("      "), needs

### Call 35

Command:
    grep -rn "land_deploy" --include=*.md --include=*.toml --include=*.json . 2>/dev/null | grep -v "^./.sdlc/work/\|^./.claude/" | head -30
Exit: 0
Output:
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read
    .sdlc/setup.json:14:    "commands.land_deploy",
    .sdlc/work/inbox.md:68:When a host's `[commands] land_deploy` runs the session's own steps and hands the rest to the
    .sdlc/work/inbox.md:73:bug. A host lists its handover exit codes beside `land_deploy` in core config, `[commands]
    .sdlc/work/inbox.md:74:land_deploy_handover = [77]` (core, since close runs `land_deploy`); a deploy exiting with one shows
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:20:R1. `[commands] land_deploy_handover` is a known core key whose default is `[]`. `sdlc.py config` shows `[]` when it's unset and keeps a list like `[77]`. A value that isn't a l
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:34:R5. Close reads the codes from the base branch's config as it was before the merge, the same `cfg` that `_deploy_plan()` reads `land_deploy` from. A test fails if a change whose
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:56:R10. With `land_deploy_handover` unset, every deploy reads as it does today. `test_the_marker_is_only_a_line` and `test_the_record_holds_only_deploying_or_stopped` pass with the
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:90:R17. `checks.md` section *The docs name the handover*: a `sh` block that exits 0 only when each of these names `land_deploy_handover` and `waiting`:
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:91:   - `docs/REFERENCE.md` (the configuration sample, the `land_deploy` paragraph, the deploy record's states and the board's words);
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:112:1. **Config.** `CONFIG_KEYS["commands"]["land_deploy_handover"] = []`. `_apply_config()` gets one more branch for a list of exit codes, whole numbers from 2 to 125, not bools.
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:158:- **A change can't turn on its own close behaviour.** The codes come from the same pre-merge `cfg` as `land_deploy` (R5).
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:182:- `uv run --quiet --script scripts/sdlc.py drift`: reports nothing. `sdlc.py config` shows `"land_deploy_handover": []`.
    .sdlc/work/516-cards-say-whats-happening/runs/spec-draft.md:185:  - On a scratch host, set `land_deploy = "sh deploy.sh {id}"` with a script that prints `{"command": "! make deploy -- {id}"}` and exits 77, and `land_deploy_handover = [77]`.
    .sdlc/work/516-cards-say-whats-happening/spec.md:20:R1. `[commands] land_deploy_handover` is a known core key whose default is `[]`. `sdlc.py config` shows `[]` when it's unset and keeps a list like `[77]`. A value that isn't a list of whol
    .sdlc/work/516-cards-say-whats-happening/spec.md:34:R5. Close reads the codes from the base branch's config as it was before the merge, the same `cfg` that `_deploy_plan()` reads `land_deploy` from. A test fails if a change whose own commit
    .sdlc/work/516-cards-say-whats-happening/spec.md:56:R10. With `land_deploy_handover` unset, every deploy reads as it does today. `test_the_marker_is_only_a_line` and `test_the_record_holds_only_deploying_or_stopped` pass with their parametr
    .sdlc/work/516-cards-say-whats-happening/spec.md:90:R17. `checks.md` section *The docs name the handover*: a `sh` block that exits 0 only when each of these names `land_deploy_handover` and `waiting`:
    .sdlc/work/516-cards-say-whats-happening/spec.md:91:   - `docs/REFERENCE.md` (the configuration sample, the `land_deploy` paragraph, the deploy record's states and the board's words);
    .sdlc/work/516-cards-say-whats-happening/spec.md:112:1. **Config.** `CONFIG_KEYS["commands"]["land_deploy_handover"] = []`. `_apply_config()` gets one more branch for a list of exit codes, whole numbers from 2 to 125, not bools. Anything el

### Call 36

Command:
    grep -rn 'CONFIG_KEYS\["commands"\]\|\["commands"\]\.items\|cfg\["commands"\]\.values\|for .* in .*\["commands"\]' scripts plugins tests | head -20; sed -n 1060,1080p plugins/factory/scripts/landing.py; grep -n "LIST_KEYS\s*=\|COMMAND_LISTS\s*=\|INT_KEYS\s*=" scripts/sdlc.py
Exit: 0
Output:
    # The close keys (452): what decides the host commands `sdlc.py close` runs for a landed change,
    # its deploy and cleanup (read from the base branch before its merge) and its archive, push and
    # the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), so an
    # earlier change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
    # names, pinned by a test.
    CLOSE_KEYS = (
        ("commands", "land_deploy"), ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
        ("archive", "target"), ("archive", "command"), ("git", "push"), ("release", "remote"),
    )  # fmt: skip
    CLOSE_UNSET = "unset"
    CLOSE_SAID = "sets what a close runs: "


    # The Unicode categories a close key's value shows escaped: format characters, line and paragraph
    # separators, and controls, of which `json.dumps` escapes only those below U+0020 (456 R25).
    438:COMMAND_LISTS = ("evidence", "indicators", "test_times")
    441:LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)
    443:INT_KEYS = (

### Call 37

Command:
    sed -n 1400,1440p tests/test_board.py; grep -n "def _vouch\b\|def _vouch(\|def _write(\|def _cards(\|def _run_cards\|def _page_parts\|def _text(\|^CARD = \|def _factory_change\|def _folder" tests/test_board.py; grep -rn "patch_reading\|patch_state" tests/*.py | head
Exit: 0
Output:
        pending decision the person has moved past leaves Needs you for the column that answer leads
        to."""
        _escalated(repo, "020-esc-shipped", "shipped", commit=["src/a.py"])
    74:def _write(path: Path, text: str) -> None:
    132:def _cards(root: Path) -> dict[str, dict]:
    1353:def _page_parts() -> tuple[str, str]:
    2479:def _text(tree) -> str:
    5373:def _run_cards(call: str, given: object) -> object:
    5394:CARD = {
    6605:def _vouch(repo: Path, folder: Path, rel: str, text: str) -> None:
    tests/test_modules.py:235:    "patch_path", "patch_rounds", "read_patch_ask", "patch_asks", "patch_state", "done_patches",
    tests/test_modules.py:3033:    done patch round counts, erring towards Needs you; `patch_reading()` agrees with
    tests/test_modules.py:3034:    `patch_state()`, and with no ledger reads no patch round."""
    tests/test_modules.py:3064:    assert records.patch_reading(folder, ledger) is factory.patch_state(root, folder) is None
    tests/test_modules.py:3066:    assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
    tests/test_modules.py:3067:    assert factory.patch_state(root, folder)["state"] == "running"
    tests/test_modules.py:3068:    assert records.patch_reading(folder) is None, "no ledger: no patch round counts"
    tests/test_modules.py:3072:    assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
    tests/test_modules.py:3073:    assert factory.patch_state(root, folder) == {"round": 1, "state": "stopped", "why": "red"}
    tests/test_patch_round.py:334:    assert factory.patch_state(root, folder) == {"round": 1, "state": "done", "why": None}

### Call 38

Command:
    sed -n 3000,3085p tests/test_modules.py; sed -n 6600,6620p tests/test_board.py; sed -n 5370,5440p tests/test_board.py
Exit: 0
Output:
        assert "findings 2 fixed, 1 open" in texts[3], texts[3]


    @needs_node
    def test_a_board_that_wont_reload_says_so_on_the_page() -> None:
        """502 R5: the status line, built by `statusLine()` and run under node, says `stale` and the
        error while `board.py` won't reload, whatever needs the person; else `live`, with how many
        changes need them. The poll shows what it builds."""
        need = [{"column": "needs-you"}, {"column": "needs-you"}, {"column": "building"}]
        states = [
            {"reload_error": "SyntaxError: board.py line 3", "changes": need},
            {"reload_error": None, "changes": need},
            {"reload_error": None, "changes": need[1:]},
            {"changes": need[2:]},
        ]
        assert _run_cards("input.map(statusLine)", states) == [
            {"text": "stale · SyntaxError: board.py line 3", "stale": True},
            {"text": "live · 2 need you", "stale": False},
            {"text": "live · 1 needs you", "stale": False},
            {"text": "live", "stale": False},

### Call 39

Command:
    sed -n 1055,1140p scripts/board.html; grep -n "roundRows(" scripts/board.html
Exit: 0
Output:
    const SEED_STATE = {
      intent: "drafting its intent",
      specifying: "the spec-writer is running",
      waits: "its draft waits for your yes",
      undrafted: "no spec draft yet",
    };
    function seedCard(d) {
      const running = d.state === "specifying" && d.elapsed !== null && d.elapsed !== undefined;
      return h("div", { class: "card seed", "data-seed": d.seed },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, d.ids.join(", ") || d.seed),
          h("span", { class: "badge seed" }, "seed"),
          d.tier ? h("span", { class: "badge" }, `T${d.tier}`) : null),
        h("div", { class: "title" }, d.title || d.seed),
        h("div", { class: "state" }, SEED_STATE[d.state] || d.state, running ? ` · ${dur(d.elapsed)} so far` : null),
        d.problems.length ? fold(`seed ${d.seed}`, plural(d.problems.length, "problem"), d.problems) : null);
    }

    867:function roundRows(c) {
    1091:    factory ? roundRows(c) : null,

### Call 40

Command:
    grep -rn "patching it\|\"patch\":" tests/*.py | head -20; grep -n "^CLOSED" scripts/board.py
Exit: 0
Output:
    tests/test_board.py:6650:    assert card["next"].startswith("the factory is patching it, in patch round 1"), card["next"]
    tests/test_board.py:6764:             "patch": {"state": "running", "round": 1}},
    tests/test_factory_loop.py:72:        "patch": {"review_lines": 200},  # 456 R13
    tests/test_patch_round.py:250:    assert purposes == {"patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework",
    tests/test_patch_round.py:303:    assert due(root, {"patch": {"review_lines": 0}}, ["src/a.py"], 1)[0] is True
    tests/test_prompts.py:587:    "patch": lambda c: _patch(c, "patch", "builder"),
    tests/test_retro.py:485:    assert out["impacts"] == {"patch": 1}
    tests/test_retro.py:725:    assert out["impacts"] == {"patch": 1, "minor": 2}
    tests/test_short_questions.py:121:    "patch": lambda: _patch(PATCH),
    87:CLOSED = ("shipped", "dropped")

### Call 41

Command:
    sed -n 6625,6660p tests/test_board.py; sed -n 6750,6780p tests/test_board.py; grep -n "def _worktree" tests/test_board.py
Exit: 0
Output:
                {"stopped": {**STOP, "way": "mend"}, "mending": MEND, "now": "2026-12-19T10:00:00Z"},
                {"stage": "test", "decision": "READY", "unbuilt": UNBUILT,
                 "patch": {"state": "running", "round": 1}},
            ],
            "landing": [{"stage": "shipped"}, {"stage": "test", "decision": "READY",
                                               "in_flight": True}],
        }  # fmt: skip
        for column, cards in quiet.items():
            for fields in cards:
                card = _decided(**fields)
                assert card["column"] == column, (column, fields, card["column"])
                assert card["yours"] is None, (column, fields, card["yours"])
        for _, fields, _, _ in ROW_STATES:
            card = _decided(**fields)
            assert card["column"] in ("needs-you", "stalled", "ready"), (fields, card["column"])
            assert set(card["yours"]) == {
                "state", "icon", "words", "path", "why", "detail", "problems", "command",
            }, card["yours"]  # fmt: skip

    197:def _worktree(

### Call 42

Command:
    sed -n 425,470p scripts/sdlc.py
Exit: 0
Output:
    PUSH_POINTS = ("close", "release")
    # A `[cases]` table naming one command of its two, which reads as none (313 R2).
    CASES_HALF = "cases.scope and cases.run go together: neither is read"
    # What one `[[release.unit]]` may hold, each key's kind: a list of paths, or a string. The strings
    # but `name` are the ones it takes from `[release]` when it leaves them out (`UNIT_INHERITS`).
    UNIT_KEYS = {
        "name": str, "paths": list, "version_files": list, "tag": str, "changelog": str,
        "after_bump": str, "prepare": str, "publish": str,
    }  # fmt: skip
    UNIT_INHERITS = ("tag", "changelog", "after_bump", "prepare", "publish")
    UNIT_NAME_RE = re.compile(r"^[A-Za-z0-9._-]+$")
    # The placeholders a unit's tag may hold, and the versions R3's overlap check renders each at.
    TAG_FIELDS = ("version", "name")
    TAG_SAMPLES = ("0.0.0", "10.20.30")


    def _unit_config(value: object) -> tuple[list[dict], list[str]]:
        """`[[release.unit]]` as `_apply_config()` keeps it: each table's keys of the right kind, and a
        warning naming the unit and the key for each other one."""
        if not isinstance(value, list) or not all(isinstance(t, dict) for t in value):

### Call 43

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "handover or null_commands" 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none[[255]]
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none[["77"]]
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none[[true]]
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none[77]
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none[[77, 1]]
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none["77"]
    FAILED tests/test_config_resolution.py::test_land_deploy_handover_is_a_list_of_exit_codes
    11 failed, 37 deselected in 0.85s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py 2>&1 | tail -3
Exit: 0
Output:
    ................................................                         [100%]
    48 passed in 2.24s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k handover 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none[[126]]
    FAILED tests/test_config_resolution.py::test_a_bad_handover_list_warns_and_reads_as_none[[255]]
    2 failed, 8 passed, 38 deselected in 0.45s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "handover_exit or only_a_waiting" 2>&1 | tail -8
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_deploy.py::test_a_handover_exit_is_waiting[exit 77-handover0-waiting]
    FAILED tests/test_deploy.py::test_a_handover_exit_is_waiting[exit 3-handover1-stopped]
    FAILED tests/test_deploy.py::test_a_handover_exit_is_waiting[exit 0-handover2-done]
    FAILED tests/test_deploy.py::test_a_handover_exit_is_waiting[exit 77-handover3-stopped]
    FAILED tests/test_deploy.py::test_a_handover_exit_is_waiting[sleep 5; exit 77-handover4-stopped]
    FAILED tests/test_deploy.py::test_only_a_waiting_deploy_reads_its_command - T...
    6 failed, 50 deselected in 0.30s

### Call 47

Command:
    sed -n 1,60p scripts/closing.py | grep -n "^import\|^from"
Exit: 0
Output:
    39:from __future__ import annotations
    41:import json
    42:import os
    43:import platform
    44:import re
    45:import secrets
    46:import subprocess
    47:import sys
    48:import threading
    49:from collections.abc import Iterator
    50:from contextlib import ExitStack, contextmanager, suppress
    51:from datetime import UTC, date, datetime, timedelta
    52:from datetime import time as dtime
    53:from pathlib import Path
    55:import frontmatter

### Call 48

Command:
    uv run --group dev pytest -q tests/test_deploy.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................                 [100%]
    56 passed in 19.82s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "handover_exit" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       assert 'stopped' == 'waiting'
    FAILED tests/test_deploy.py::test_a_handover_exit_is_waiting[exit 77-handover0-waiting]
    1 failed, 4 passed, 51 deselected in 1.15s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "only_a_waiting" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert 'old' == 'new'
    FAILED tests/test_deploy.py::test_only_a_waiting_deploy_reads_its_command - A...
    1 failed, 55 deselected in 0.08s

### Call 51

Command:
    sed -n 520,600p tests/test_deploy.py; grep -n "def _repo\|def _status\|def _common" tests/test_status.py
Exit: 0
Output:
        monkeypatch.setattr(sdlc.closing, "_hold_deploy", raced)
        code, out = _close(root, capsys, monkeypatch)
        assert code == 0, out
        assert out["deploy"] == {
            "command": f'sh "{tmp_path}/deploy.sh" 001',
            "ran": False,
            "why": "another close started its deploy",
        }
        assert _log(tmp_path) == [] and "deploy" not in out["done"]
        entry = _record(root)[branch]
        assert (entry["state"], entry["started"]) == ("deploying", AT), entry


    def test_a_rerun_beside_a_running_deploy_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
        """488 R6: with another process holding the change's deploy lock, a rerun reports `ran:
        false` and why, writes nothing and runs nothing."""
    57:def _repo(tmp_path: Path) -> Path:
    84:def _common(root: Path) -> dict[str, bytes]:
    89:def _status(root: Path, capsys, monkeypatch, *flags: str) -> str:

### Call 52

Command:
    sed -n 55,100p tests/test_status.py; grep -n "^board = \|def _load_board\|board.py\"" tests/test_board.py | head -5
Exit: 0
Output:
        return {p.name: p.read_bytes() for p in common.iterdir() if p.name.startswith("sdlc")}


    def _status(root: Path, capsys, monkeypatch, *flags: str) -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr(sys, "argv", ["sdlc.py", "status", *flags])
        capsys.readouterr()
        sdlc.main()
        return capsys.readouterr().out


    def test_status_lists_the_open_instructions(tmp_path, capsys, monkeypatch) -> None:
        """R8: *Your instructions* lists each open line with its id, words, names, condition and
        pointers, after Next up and before the gate queue; a line closed by `--close` or by landing
        is absent; and status writes nothing to the git common dir."""
    41:board = sdlc._load_board()
    1820:    source = scripts / "board.py"
    1837:        assert "board.py" in st["reload_error"] and "restart" in st["reload_error"]
    1867:            scripts / "board.py", (scripts / "board.py").read_text(encoding="utf-8") + CALLS
    1889:            scripts / "board.py", (scripts / "board.py").read_text(encoding="utf-8") + CALLS

### Call 53

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "holds_the_next_close or own_handover" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: {'state': 'waiting', 'exit': 77, 'line': 'make: *** [deploy] Error 77', 'tail': {'stdout': ['set up', '{"command": "to...-of-jafaeldon/pytest-3728/test_a_waiting_deploy_lands_an0/made\\""}'], 'stderr': ['make: *** [d
    E       assert {'at', 'comma... 'state', ...} == {'at', 'comma...started', ...}
    E
    E         Extra items in the right set:
    E         'started'
    E         Use -v to get more diff
    FAILED tests/test_deploy.py::test_a_waiting_deploy_lands_and_holds_the_next_close
    1 failed, 1 passed, 56 deselected in 1.89s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "holds_the_next_close or own_handover" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -12
Exit: 0
Output:
    E       assert "001-thing's deploy is waiting on you" in '<tmp>/pytest-of-<user>/pytest-3730/test_a_waiting_deploy_lands_...-<user>/pytest-3730/test_a_waiting_deploy_lands_an0/made\\"
    E        +  where '<tmp>/pytest-of-<user>/pytest-3730/test_a_waiting_deploy_lands_...-<user>/pytest-3730/test_a_waiting_deploy_lands_an0/made\\""}\n      stderr:\n        make: *** [d
    E        +    where CaptureResult(out='<tmp>/pytest-of-<user>/pytest-3730/test_a_wai...n/pytest-3730/test_a_waiting_deploy_lands_an0/made\\""}\n      stderr:\n        make: *** [deploy]
    E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x1096e4980>.readouterr
    FAILED tests/test_deploy.py::test_a_waiting_deploy_lands_and_holds_the_next_close
    1 failed, 1 passed, 56 deselected in 1.87s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "own_handover" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    1 passed, 57 deselected in 1.21s

### Call 56

Command:
    grep -n "^def load_config" scripts/sdlc.py
Exit: 0
Output:
    609:def load_config(root: Path) -> tuple[dict, list[str], bool]:

### Call 57

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "own_handover" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       assert (0 == 0 and 'waiting' == 'stopped'
    FAILED tests/test_deploy.py::test_a_change_cannot_turn_on_its_own_handover - ...
    1 failed, 57 deselected in 0.75s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py -k "waiting or says_only_what" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Output:
    FAILED tests/test_deploy.py::test_a_waiting_deploy_lands_and_holds_the_next_close
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry6-False-009-other's deploy is waiting on you (exit 77): ! make deploy -- 9; once you've done it, sdlc.py deployed 009]
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry7-False-009-other's deploy is waiting on you (exit 77): make: *** Error 77; once you've done it, sdlc.py deployed 009]
    FAILED tests/test_status.py::test_a_waiting_deploy_is_needs_you - KeyError: '...
    4 failed, 12 passed, 55 deselected in 2.36s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -12
Exit: 0
Output:
    71 passed in 25.96s

### Call 60

Command:
    grep -n "^COMMANDS\b\|^COMMANDS:\|^COMMANDS =" scripts/sdlc.py; grep -n "COMMANDS\[\"" tests/*.py | head -3
Exit: 0
Output:
    94:COMMANDS: dict[str, Command] = {}
    tests/test_modules.py:653:    patch, verdicts = factory.COMMANDS["patch"], factory.COMMANDS["patch-verdicts"]
    tests/test_modules.py:917:    park, ready = factory.COMMANDS["park"], factory.COMMANDS["ready"]
    tests/test_modules.py:985:    hold = factory.COMMANDS["hold"]

### Call 61

Command:
    sed -n 80,100p scripts/sdlc.py
Exit: 0
Output:
    # in; a command it doesn't name follows, in the order it registered. A copy of these is in each of
    # `sdlc.py` and `factory.py`, which never imports the other, pinned by a test.
    class UsageError(Exception):
        """A command line the parser took but an adapter refuses: `main` prints it as the parser's own
        usage error, and exits 2."""


    class Command:
        """One registered command: the adapter `main` runs, its help line, and its arguments."""

        def __init__(self, run, about: str, specs: tuple) -> None:
            self.run, self.about, self.specs = run, about, specs


    COMMANDS: dict[str, Command] = {}


    def arg(*names: str, **kwargs) -> tuple:
        """One `add_argument` call, recorded for `_parser()` to make."""
        return ("arg", names, kwargs)

### Call 62

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "holds_the_next_close" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       assert ('waiting' == 'waiting'
    FAILED tests/test_deploy.py::test_a_waiting_deploy_lands_and_holds_the_next_close
    1 failed, 59 deselected in 0.94s

### Call 63

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "holds_the_next_close" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert (1 == 1 and not True)
    FAILED tests/test_deploy.py::test_a_waiting_deploy_lands_and_holds_the_next_close
    1 failed, 59 deselected in 1.36s

### Call 64

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py -k "says_only_what or waiting_deploy_is_needs" 2>&1 | grep -E "^FAILED|passed|failed" | head -6
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 65

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py -k "says_only_what or waiting_deploy_is_needs" 2>&1 | grep -E "^FAILED|passed|failed" | head -6
Exit: 0
Output:
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry6-False-009-other's deploy is waiting on you (exit 77): ! make deploy -- 9; once you've done it, sdlc.py deployed 009]
    FAILED tests/test_status.py::test_a_waiting_deploy_is_needs_you - AssertionEr...
    2 failed, 7 passed, 62 deselected in 0.49s

### Call 66

Command:
    sed -n 1,40p tests/test_train.py | grep -n "import\|sdlc\b\|^sdlc\|factory ="; sed -n 3500,3540p tests/test_autopilot.py
Exit: 0
Output:
        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [name])
        assert got["deploy_stop"] == f'{name}\'s deploy stopped (exit 77): {{"run": "./admin.sh 8"}}'
        assert got["landed"] == [name], got
        ap.apply_landing(tmp_path, state, got)
        assert state["deploy_stop"] == got["deploy_stop"]
        assert ap.end_reason(state).endswith(got["deploy_stop"]) and "deploy" in ap.end_reason(state)
        # 488 R14: one that never ran names why; an older close's report still ends the run.
        never = [{"change": name, "state": "stopped", "exit": None, "why": "the push was refused"}]
        outs["train"] = {"landed": [name], "stopped": stopped, "deploys": never}
        assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
            f"{name}'s deploy stopped (never ran: the push was refused)"
        )
        older = [{"change": name, "state": "failed", "exit": 4, "line": "it broke"}]
        outs["train"] = {"landed": [name], "stopped": stopped, "deploys": older}
        assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
            f"{name}'s deploy stopped (exit 4): it broke"
        )
        outs["train"] = {"landed": [name], "deploys": [{"change": name, "state": "done"}]}
        assert "deploy_stop" not in ap.land_batch(tmp_path, state, [name])

### Call 67

Command:
    sed -n 36,80p tests/test_train.py | grep -n "sdlc\|factory = \|^def _load"
Exit: 0
Output:
    4:def _load(name: str, path: Path):
    11:sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
    12:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    20:    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    22:        in_process.in_process(monkeypatch, factory, sdlc)
    28:    loop step and an `sdlc.py` call run in this process, and a script process is refused."""
    29:    assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
    32:    with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
    33:        subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])
    43:INBOX = ".sdlc/work/inbox.md"

### Call 68

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "waiting or agrees_with_deploy_line" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Output:
    FAILED tests/test_train.py::test_train_run_stops_at_a_waiting_deploy[deploy0-002-bb landed, but its deploy is waiting on you (exit 77): ! make deploy -- 2]
    FAILED tests/test_train.py::test_train_run_stops_at_a_waiting_deploy[deploy1-002-bb landed, but its deploy is waiting on you (exit 77): make: Error 77]
    FAILED tests/test_train.py::test_deploy_said_agrees_with_deploy_line[deploy0]
    FAILED tests/test_train.py::test_deploy_said_agrees_with_deploy_line[deploy1]
    FAILED tests/test_autopilot.py::test_a_waiting_deploy_ends_the_run - Assertio...
    5 failed, 8 passed, 458 deselected in 7.76s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "deploy" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Output:
    20 passed, 451 deselected in 0.96s

### Call 70

Command:
    uv run --group dev pytest -q tests/test_train.py -k "stops_at_a_waiting" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       assert (0 == 1)
    E       assert (0 == 1)
    FAILED tests/test_train.py::test_train_run_stops_at_a_waiting_deploy[deploy0-002-bb landed, but its deploy is waiting on you (exit 77): ! make deploy -- 2]
    FAILED tests/test_train.py::test_train_run_stops_at_a_waiting_deploy[deploy1-002-bb landed, but its deploy is waiting on you (exit 77): make: Error 77]
    2 failed, 328 deselected in 0.34s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_board.py -k "waiting_deploy_card" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert 'deploy · waiting' == 'deploy · waiting on you'
    FAILED tests/test_board.py::test_a_waiting_deploy_card_and_drawer_say_its_yours
    1 failed, 629 deselected in 0.83s

### Call 72

Command:
    uv run --group dev pytest -q tests/test_board.py -k "deploy" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 73

Command:
    uv run --group dev pytest -q tests/test_board.py -k "deploy" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    8 passed, 622 deselected in 29.66s

### Call 74

Command:
    uv run --group dev pytest -q tests/test_board.py -k "waiting_deploy_card" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       assert 'handed to you (exited 77)' in 'The commandmake deploy 294 · exited 77Its output\'s last linesstdout{"command": "! make deploy -- 294"}stderrmake: Error 77The way onYour step, as the deploy printed it:! make deploy -- 294Once
    FAILED tests/test_board.py::test_a_waiting_deploy_card_and_drawer_say_its_yours
    1 failed, 629 deselected in 0.28s

### Call 75

Command:
    grep -rn "PATCH_BASE_RE\|PATCH_UNTRACKED_RE\|PATCH_ANSWER_RE\|PATCH_KEPT_RE\|PATCH_DIRECTION_RE" scripts plugins tests docs AGENTS.md | grep -v "^.*\.sdlc/work"
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4081:PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")
    plugins/factory/scripts/factory.py:4082:PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
    plugins/factory/scripts/factory.py:4083:PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    plugins/factory/scripts/factory.py:4084:PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")
    plugins/factory/scripts/factory.py:4085:PATCH_UNTRACKED_RE = re.compile(r"^UNTRACKED: (.+?)\s*$")
    plugins/factory/scripts/factory.py:4112:        if m := PATCH_ANSWER_RE.match(line):
    plugins/factory/scripts/factory.py:4114:        elif m := PATCH_KEPT_RE.match(line):
    plugins/factory/scripts/factory.py:4116:        elif m := PATCH_DIRECTION_RE.match(line):
    plugins/factory/scripts/factory.py:4118:        elif m := PATCH_BASE_RE.match(line):
    plugins/factory/scripts/factory.py:4122:        elif m := PATCH_UNTRACKED_RE.match(line):

### Call 76

Command:
    grep -n "gate.md\", \"" tests/test_board.py | head -5; grep -n "def read_gate_attempts" -A 25 scripts/run_records.py | head -40
Exit: 0
Output:
    2675-    none), read by line as `factory.py`'s `read_gate_file()` reads one: the output is indented,
    2676-    so a line of it never reads as the record's."""
    2677-    attempts: list[dict] = []
    2678-    in_tail = False
    2679-    for line in text.splitlines():
    2680-        if line.startswith("## Attempt "):
    2681-            attempts.append(
    2682-                {"verdict": None, "build": None, "exit": None, "seconds": None, "waited": None,
    2683-                 "command": None, "scope": "full", "tail": []}
    2684-            )  # fmt: skip
    2685-            in_tail = False
    2686-        elif in_tail and line.startswith("    "):
    2687-            attempts[-1]["tail"].append(line[4:])
    2688-        elif attempts and line.startswith("Command: "):
    2689-            attempts[-1]["command"] = line[len("Command: ") :].strip()
    2690-        elif attempts and (m := SCOPE_RE.match(line)):
    2691-            attempts[-1]["scope"] = m.group(1)
    2692-        elif attempts and TAIL_RE.match(line):
    2693-            in_tail = True
    2694-        elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):

### Call 77

Command:
    sed -n 1,40p tests/test_modules.py | grep -n "^import\|^from"; uv run --group dev pytest -q tests/test_modules.py -k "ask_record_as_the_factory" 2>&1 | grep -E "^FAILED|^E  .*|passed|failed" | head -6
Exit: 0
Output:
    7:from __future__ import annotations
    9:import ast
    10:import importlib.util
    11:import json
    12:import re
    13:import shutil
    14:import subprocess
    15:import sys
    16:from pathlib import Path
    18:import pytest
    E           AssertionError: PATCH_ANSWER_RE
    E           assert (False)
    E            +  where False = hasattr(<module 'run_records_patch_asks' from '<path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/scripts/run_records.py'>, 'PATCH_ANSWER_RE')
    FAILED tests/test_modules.py::test_core_reads_an_ask_record_as_the_factory_does
    1 failed, 183 deselected in 0.38s

### Call 78

Command:
    sed -n 1,80p scripts/run_records.py | grep -n "patch\|card_reading"; uv run --group dev pytest -q tests/test_modules.py -k "ask_record_as_the_factory or unbuilt_answers_as or defines" 2>&1 | grep -E "^FAILED|^E  .*|passed|failed" | head -8
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 79

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "ask_record_as_the_factory or unbuilt_answers_as or defines" 2>&1 | grep -E "^FAILED|^E  .*|passed|failed" | head -8
Exit: 0
Output:
    7 passed, 177 deselected in 0.86s

### Call 80

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "ask_record_as_the_factory" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E           assert None == {'answers': ['D2', 'D3'], 'directions': [], 'kept': []}
    FAILED tests/test_modules.py::test_core_reads_an_ask_record_as_the_factory_does
    1 failed, 183 deselected in 29.14s

### Call 81

Command:
    sed -n 132,145p tests/test_board.py; sed -n 197,240p tests/test_board.py
Exit: 0
Output:
        """Nothing moves `stage:` on a change built by hand between `plan` and `shipped` (080), so the
        board reads how far it has got from what it touched and whether ship's review has run."""
        _worktree(repo, "006-draft-tags", 1, "plan", commit=["src/tags.py"])
        _worktree(repo, "007-draft-notes", 1, "plan", commit=[".sdlc/work/inbox.md", ".sdlc/last-id"])
        _worktree(repo, "008-draft-sort", 1, "plan", dirty=["src/sort.py"])
        folder = _worktree(repo, "009-draft-share", 1, "plan", commit=["src/share.py"])
        _write(folder / "findings.md", "# Findings\n")
        _worktree(repo, "010-draft-sync", 2, "plan", commit=["src/sync.py"])
        _worktree(repo, "011-draft-lock", 1, "build", commit=["src/lock.py"], factory=True)
        cards = _cards(repo)
        seen = {n: (c["column"], c["seen"]) for n, c in cards.items() if n >= "006"}
        assert seen == {
            "006-draft-tags": ("building", "build"),
            "007-draft-notes": ("planned", None),  # only its folder, the register and the counter
            "008-draft-sort": ("building", "build"),  # uncommitted, in its own worktree
            "009-draft-share": ("ready", "ready"),
            "010-draft-sync": ("planned", None),  # a Tier 2 with no spec yet
            "011-draft-lock": ("building", None),  # the factory moves its own stage line
        }
        assert cards["006-draft-tags"]["next"] == "build it, then /sdlc:ship"

### Call 82

Command:
    tail -20 tests/test_board.py
Exit: 0
Output:
        assert re.search(r"\.m-culprit\.stale \{[^}]*var\(--muted\)[^}]*italic", css)


    @pytest.mark.portable
    def test_an_agent_park_reads_as_memory_held_outside(repo) -> None:
        """468 R10: an agent's park says `memory held outside the factory` on the card and in
        `status`, never a host's resource nor a gate's wait."""
        when = {"retry": "2998-12-31T23:35:00Z", "deadline": "2999-01-01T00:00:00Z"}
        outside = {**sdlc.run_records.OUTSIDE_BUSY, **when}
        assert sdlc.park_line(outside) == (
            "memory held outside the factory; retry 2998-12-31T23:35:00Z, deadline 2999-01-01T00:00:00Z"
        )
        assert sdlc.run_records.PARKED_RE.match("PARKED: agent")
        folder = _run_at(repo, "parked")
        fields = {"step": "agent", "round": 1, "since": PARK_SINCE, "attempts": 1,
                  "resource": "memory", "holder": "a process outside the factory", **when}  # fmt: skip
        _write(folder / factory.run_records.PARKED, factory.parking.park_text(fields, []))
        card = _cards(repo)["016-draft-tags"]
        labels = [s.get("label") or "" for s in card["progress"]["steps"]]
        assert any(lb.startswith("memory held outside the factory;") for lb in labels), labels

### Call 83

Command:
    cat >> tests/test_board.py <<'EOF'


    # ---------------------------------------------------------------- 516: the patch round on the card

    PATCH_BASE = "BASE-TREE: " + "a" * 40 + "\n"
    PATCH_ASK = "ANSWER: D6\nDIRECTION: R1\nKEPT: land-1: code: say it louder\n" + PATCH_BASE
    PATCH_BUILDS = {"answers": ["D6"], "directions": ["R1"], "kept": ["land-1 code"]}
    GREEN = "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"
    RED = "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\n"


    def _patch_at(repo: Path, folder: Path, k: int, report=False, gate=None, vouch_gate=True,
                  reviews=(), end=None, vouch_ask=True) -> None:  # fmt: skip
        """Patch round `k` of `folder` as far as its records say: its ask record (vouched or not), a
        builder report, a gate record (vouched or not), reviewers' replies, and an end record."""
        ask = f"build/patch-{k}.ask.md"
        _vouch(repo, folder, ask, PATCH_ASK) if vouch_ask else _write(folder / ask, PATCH_ASK)
        if report:
            _write(folder / "build" / f"patch-{k}.md", "Patched.\n- BUILT: D6: built\n")
        if gate:
            rel = f"build/patch-{k}.gate.md"
            _vouch(repo, folder, rel, gate) if vouch_gate else _write(folder / rel, gate)
        for role in reviews:
            _write(folder / "reviews" / f"patch-{k}" / f"{role}.md", "VERDICT: PASS\n")
        if end == "done":
            _vouch(repo, folder, f"build/patch-{k}.done.md", "DONE\nREVIEWED: yes\n")
        elif end == "stop":
            _vouch(repo, folder, f"build/patch-{k}.stop.md", "STOP\nWHY: the gate was red three times\n")


    def _row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
        replies = {role: {"verdict": "PASS", "changes": 0} for role in reviews}
        return {"round": k, "built": built, "reviews": replies, "verified": None, "gate": gate,
                "state": state, "why": why, "builds": PATCH_BUILDS}  # fmt: skip


    @pytest.mark.portable
    def test_patch_round_rows_read_each_state(repo) -> None:
        """516 R11: a card's `patch_rounds` is one row per patch round whose ask record the ledger
        vouches for, in round order, each its build report, vouched gate and replies read as a build
        round's, its state and why by `patch_reading()`'s rule, and the ids its ask record builds: done
        (reviewed and not), stopped, running at each step (a gate the ledger doesn't vouch for is no
        gate); an unvouched ask record gives no row. The newest running round is the card's
        `patching`."""
        folder = _worktree(repo, "060-patch-rows", 2, "test", factory=True)
        _patch_at(repo, folder, 1, report=True, gate=GREEN, reviews=["code", "docs"], end="done")
        _patch_at(repo, folder, 2, report=True, gate=GREEN, end="done")
        _patch_at(repo, folder, 3, report=True, gate=RED, end="stop")
        _patch_at(repo, folder, 4, report=True, vouch_ask=False)
        _patch_at(repo, folder, 5, report=True, gate=RED)
        _patch_at(repo, folder, 6, report=True, gate=GREEN, reviews=["code"])
        _patch_at(repo, folder, 7, report=True, gate=GREEN, vouch_gate=False)
        _patch_at(repo, folder, 8)
        card = _cards(repo)["060-patch-rows"]
        assert card["patch_rounds"] == [
            _row(1, True, "PASS", "done", ["code", "docs"]),
            _row(2, True, "PASS", "done"),
            _row(3, True, "FAIL", "stopped", why="the gate was red three times"),
            _row(5, True, "FAIL", "running"),
            _row(6, True, "PASS", "running", ["code"]),
            _row(7, True, None, "running"),
            _row(8, False, None, "running"),
        ], card["patch_rounds"]
        assert card["patch"] == {"round": 8, "state": "running", "why": None}
        assert (card["patching"]["round"], card["patching"]["step"]) == (8, "build"), card["patching"]
        # A ledger that won't read vouches for nothing: no rows at all.
        assert sdlc.run_records.patch_round_rows(folder, None) == []


    def _patching_of(row: dict, stage: str = "test", put_back: bool = False) -> dict | None:
        return board._patching({"stage": stage, "put_back": put_back, "patch_rounds": [
            _row(1, True, "PASS", "done"), row]})  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("row", "step", "label"),
        [
            (_row(2, False, None, "running"), "build", "build"),
            (_row(2, True, None, "running"), "gate", "gate"),
            (_row(2, True, "FAIL", "running"), "gate", "fixing"),
            (_row(2, True, "PASS", "running"), "review", "reviews 0"),
            (_row(2, True, "PASS", "running", ["code", "ux"]), "review", "reviews 2"),
        ],
    )  # fmt: skip
    def test_the_patching_step_follows_the_records(row, step, label) -> None:
        """516 R14: while the newest patch round runs, at `test` or on a put-back change at `shipped`,
        the card's `patching` reading takes its live step from the round's records alone: no report
        is `build`, a report and no vouched gate `gate`, a red gate `gate` labelled `fixing`, a green
        one `review` labelled `reviews <n>`; each step before it done, each after it to do."""
        for stage, put_back in (("test", False), ("shipped", True)):
            got = _patching_of(row, stage, put_back)
            assert (got["round"], got["step"], got["label"]) == (2, step, label), got
            assert got["builds"] == PATCH_BUILDS
            names = [s["name"] for s in got["steps"]]
            assert names == ["build", "gate", "review"], got["steps"]
            at = names.index(step)
            assert [s["state"] for s in got["steps"]] == (
                ["done"] * at + ["current"] + ["todo"] * (2 - at)
            ), got["steps"]
            assert got["steps"][at]["label"] == label


    @pytest.mark.portable
    def test_a_round_that_ended_or_a_stage_past_it_is_no_patching() -> None:
        """516 R14: a done or stopped newest round gives no `patching` reading, nor does a running one
        at any stage but `test`, or at `shipped` on a change no train put back."""
        running = _row(2, True, "FAIL", "running")
        assert _patching_of(_row(2, True, "PASS", "done")) is None
        assert _patching_of(_row(2, True, "FAIL", "stopped", why="red")) is None
        assert _patching_of(running, "build") is None
        assert _patching_of(running, "shipped") is None
        assert board._patching({"stage": "test", "put_back": False, "patch_rounds": []}) is None
        assert board._patching({"stage": "test"}) is None
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 84

Command:
    uv run --group dev pytest -q tests/test_board.py -k "patch_round_rows_read or patching_step or no_patching" 2>&1 | grep -E "^FAILED|^E  .*|passed|failed" | head -12
Exit: 0
Output:
    E       KeyError: 'patching'
    E       AttributeError: module 'sdlc_board' has no attribute '_patching'
    E       AttributeError: module 'sdlc_board' has no attribute '_patching'
    E       AttributeError: module 'sdlc_board' has no attribute '_patching'
    E       AttributeError: module 'sdlc_board' has no attribute '_patching'
    E       AttributeError: module 'sdlc_board' has no attribute '_patching'
    E       AttributeError: module 'sdlc_board' has no attribute '_patching'
    FAILED tests/test_board.py::test_patch_round_rows_read_each_state - KeyError:...
    FAILED tests/test_board.py::test_the_patching_step_follows_the_records[row0-build-build]
    FAILED tests/test_board.py::test_the_patching_step_follows_the_records[row1-gate-gate]
    FAILED tests/test_board.py::test_the_patching_step_follows_the_records[row2-gate-fixing]
    FAILED tests/test_board.py::test_the_patching_step_follows_the_records[row3-review-reviews 0]

### Call 85

Command:
    uv run --group dev pytest -q tests/test_board.py -k "two_states" 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching-landing stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching-landing loop idle]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching-landing]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching-stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching-escalation pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching-defaults to confirm]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching-look pending]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-patching put back]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-landing stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-landing loop idle]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-landing]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-closed]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-red gate]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-held]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-its stage's step]
    16 failed, 248 passed, 87 skipped, 337 deselected in 3.11s

### Call 86

Command:
    uv run --group dev pytest -q tests/test_board.py -k "two_states or patch_round_rows_read or patching_step or no_patching or unbuilt_answers_send" 2>&1 | grep -E "^FAILED|^E  .*|passed|failed" | head -12
Exit: 0
Output:
    272 passed, 87 skipped, 329 deselected in 2.50s

### Call 87

Command:
    grep -n "a ship by hand under way (at its question" -A 2 scripts/board.py
Exit: 0
Output:
    1276:    a decision that still waits named before it), a ship by hand under way (at its question, the
    1277-    question), a stopped landing, a train landing no loop runs (`loop_idle`, 401), a landing
    1278-    under way, shipped or dropped, a factory stop, a decision

### Call 88

Command:
    uv run --group dev pytest -q tests/test_board.py -k "patch_round_rows_read" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -4
Exit: 0
Output:
    E       assert [{'round': 1,...ne, ...}, ...] == [{'round': 1,...ne, ...}, ...]
    FAILED tests/test_board.py::test_patch_round_rows_read_each_state - Assertion...
    1 failed, 687 deselected in 0.63s

### Call 89

Command:
    uv run --group dev pytest -q tests/test_board.py -k "patching_step" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -4
Exit: 0
Output:
    E           assert (2, 'gate', 'gate') == (2, 'gate', 'fixing')
    FAILED tests/test_board.py::test_the_patching_step_follows_the_records[row2-gate-fixing]
    1 failed, 4 passed, 683 deselected in 4.44s

### Call 90

Command:
    uv run --group dev pytest -q tests/test_board.py -k "two_states and patching" 2>&1 | grep -E "^FAILED|passed|failed" | head -4
Exit: 0
Output:
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-patching put back]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-landing stopped]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-landing loop idle]
    FAILED tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step[patching put back-landing]

### Call 91

Command:
    grep -n "^// ---- " scripts/board.html
Exit: 0
Output:
    574:// ---- markdown: a change's .md file, as the drawer shows it. Every node is made by h(), its text
    736:// ---- end markdown
    738:// ---- cards: what the page builds from the state, each node by h(), none reading the page.
    1529:// ---- end cards
    1673:// ---- collapse and theme: the two switches the browser keeps (450 R8, R9). Each localStorage
    1716:// ---- end collapse and theme

### Call 92

Command:
    cat >> tests/test_board.py <<'EOF'


    def _cells(row) -> tuple[str, list[str]]:
        """A round row's label and each step cell's text, in order."""
        spans = [n for n in row["children"] if n.get("tag") == "span"]
        return _text(spans[0]), [_text(s) for s in spans[1:]]


    @needs_node
    def test_a_patch_row_says_each_step() -> None:
        """516 R13: a patch round's row is `P<k>` and four cells, build, gate, review and its end,
        each its state in words: `reviews <n>`, or `no review` for a done round with none; the end
        `done`, `stopped` with its why as the title, or nothing yet while it runs; the card's
        `patching` reading marks its live step on the running round's row alone."""
        done = _row(1, True, "PASS", "done", ["code", "docs"])
        quiet = _row(2, True, "PASS", "done")
        stopped = _row(3, True, "FAIL", "stopped", why="the gate was red three times")
        running = _row(4, True, "FAIL", "running")
        live = _patching_of(running)
        rows = _run_cards(
            "input.rows.map((r) => patchRow(r, `P${r.round}`, input.live))",
            {"rows": [done, quiet, stopped, running], "live": live},
        )
        assert [_cells(r) for r in rows] == [
            ("P1", ["✓ build", "✓ gate", "✓ reviews 2", "✓ done"]),
            ("P2", ["✓ build", "✓ gate", "✓ no review", "✓ done"]),
            ("P3", ["✓ build", "gate FAIL", "reviews 0", "stopped"]),
            ("P4", ["✓ build", "now: fixing", "reviews 0", ""]),
        ], [_cells(r) for r in rows]
        [end] = [n for n in _nodes(rows[2], "span") if _text(n) == "stopped"]
        assert end["attrs"]["title"] == "the gate was red three times", end
        unmarked = _run_cards("patchRow(input, 'P4', null)", running)
        assert _cells(unmarked)[1] == ["✓ build", "gate FAIL", "reviews 0", ""]


    PATCH_CARD = {**CARD, "stage": "test", "column": "building",
                  "rounds": [{"round": 1, "built": True, "reviews": {}, "verified": None,
                              "gate": "PASS"}],
                  "land_rounds": [{"round": 1, "built": False, "reviews": {}, "verified": None,
                                   "gate": "FAIL"}],
                  "progress": {"kind": "land", "stopped": True, "round": 1, "step": "gate",
                               "steps": [{"name": "gate", "state": "stopped", "label": "gate"}],
                               "elapsed": 30, "after": "gate", "problems": ["red"]}}  # fmt: skip


    @needs_node
    def test_a_patching_card_says_patching_now() -> None:
        """516 R13, R14, R15: a card in a patch round has its rows B, then P, then L; its `→ now:`
        line is `patching · <label>` in place of the landing's, with none of the landing's notes; and
        under the rows one line names what the round builds, by id alone."""
        row = _row(2, True, "FAIL", "running")
        c = {**PATCH_CARD, "patch_rounds": [_row(1, True, "PASS", "done"), row],
             "patching": _patching_of(row)}  # fmt: skip
        got = _run_cards("roundRows(input)", c)
        labels = [_text(n) for n in _nodes(got, "span") if n["attrs"].get("class") == "r"]
        assert labels == ["B1", "P1", "P2", "L1"], labels
        [now] = [n for n in _nodes(got, "div") if n["attrs"].get("class") == "now-line"]
        assert _text(now) == "→ now: patching · fixing", _text(now)
        said = _text(got)
        assert "P2 builds: D6, R1, land-1 code" in said, said
        assert "30s so far" not in said, "the landing's notes stay out"
        # With no patch round under way, the landing's line is as it was.
        plain = _run_cards("roundRows(input)", {**c, "patching": None})
        [now] = [n for n in _nodes(plain, "div") if n["attrs"].get("class") == "now-line"]
        assert _text(now).startswith("→ now: landing L1 · "), _text(now)
        assert "builds:" not in _text(plain)


    @needs_node
    def test_the_builds_line_names_ids_alone(repo) -> None:
        """516 R15: the card names what its patch round builds by id alone: none of the words the
        ledger gives D6 or the kept change appears on the card."""
        folder = _worktree(repo, "061-patch-ids", 2, "test", factory=True)
        _write(folder / "decisions.md", "# Decisions\n\n- [x] D6 (code round 1, default): Page the "
               "drafts list at fifty? → decided: a hundred and twenty\n")  # fmt: skip
        _patch_at(repo, folder, 1, report=True, gate=RED)
        card = _cards(repo)["061-patch-ids"]
        assert card["patching"]["label"] == "fixing", card["patching"]
        text = _text(_run_cards("card(input)", card))
        assert "P1 builds: D6, R1, land-1 code" in text, text
        assert "patching · fixing" in text, text
        for words in ("Page the drafts", "hundred and twenty", "say it louder"):
            assert words not in text, words
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "patch_row_says or patching_card_says or builds_line_names or labelled_b_and" 2>&1 | grep -E "^FAILED|^E  .{0,160}|passed|failed" | head -12
Exit: 0
Output:
    <persisted-output>
    Output too large (50.6KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-516-cards-say-whats-happening/b24dac60-2db4-4fdf-b5e5-29f021c28ed8/tool-results/b74sznjhv.txt

    Preview (first 2KB):
    E       AssertionError: 516 R13: a patch round's row is P<k>
    E       assert '`P${r.round}`' in '\n  const p = c.progress;\n  const build = p && p.kind === "build" ? p : null;\n  const now = build && build.round ? ...));\n    parts.push(...progressNotes(p));\n  }\n  return parts.length ? h("div", { cl
    E               subprocess.CalledProcessError: Command '['node', '-e', '"use strict";\n\nclass Node {}\nclass Text extends Node {\n  constructor(t) { super(); this.text = String(t); }\n  toJSON() { return this.text; }\n}\nclass El extends N
    ...
    </persisted-output>

### Call 93

Command:
    uv run --group dev pytest -q tests/test_board.py -k "patch_row_says or patching_card_says or builds_line_names or labelled_b_and" 2>&1 | grep -E "^FAILED|^E  .{0,200}|passed|failed" | head -12
Exit: 0
Output:
    4 passed, 687 deselected in 4.65s

### Call 94

Command:
    uv run --group dev pytest -q tests/test_board.py -k "builds_line_names" 2>&1 | grep -E "^FAILED|^E  .{0,200}|passed|failed" | head -6
Exit: 0
Output:
    1 passed, 690 deselected in 26.06s

### Call 95

Command:
    uv run --group dev pytest -q tests/test_board.py -k "patch_row_says" 2>&1 | grep -E "^FAILED|^E  .{0,160}|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: [('P1', ['✓ build', '✓ gate', '✓ reviews 2', '✓ done']), ('P2', ['✓ build', '✓ gate', '✓ reviews 0', '✓ done']), ('P3', ['✓ build', 'gate FAIL', 'reviews 0', 'stopped']), ('P4', ['✓ build', 'now: fixing', 'reviews 0'
    E       assert [('P1', ['✓ b...iews 0', ''])] == [('P1', ['✓ b...iews 0', ''])]
    E
    E         At index 1 diff: ('P2', ['✓ build', '✓ gate', '✓ reviews 0', '✓ done']) != ('P2', ['✓ build', '✓ gate', '✓ no review', '✓ done'])

### Call 96

Command:
    uv run --group dev pytest -q tests/test_board.py -k "patching_card_says" 2>&1 | grep -E "^FAILED|^E  .{0,160}|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: → now: landing L1 · stopped: gate
    E       assert '→ now: landi...stopped: gate' == '→ now: patching · fixing'
    E
    E         - → now: patching · fixing

### Call 97

Command:
    uv run --group dev pytest -q tests/test_board.py -k "builds_line_names" 2>&1 | grep -E "^FAILED|^E  .{0,120}|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: 061factorypatch-idsT2–––patching · fixingopened 34d · run 0s1 open question(s)B1now: buildgatereviewarbitratereworkP1✓ buildnow: fixingreviews 0→ now: patching · fixingopened 34d · run 0s▾
    E       assert 'P1 builds: D6, R1, land-1 code' in '061factorypatch-idsT2–––patching · fixingopened 34d · run 0s1 open question(s)B1now: buildgatereviewarbitratereworkP1✓ buildnow: fixingreviews 0→ now: patching · fixingopened 34d · run 0s▾
    FAILED tests/test_board.py::test_the_builds_line_names_ids_alone - AssertionE...
    1 failed, 690 deselected in 0.55s

### Call 98

Command:
    grep -n "^def _progress" -A 45 scripts/board.py | head -70
Exit: 0
Output:
    909-    elif path.is_file():
    910-        rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8", errors="replace"))
    911-        if rec is None:
    912-            problems.append(f"{sdlc.run_records.STEP.as_posix()} doesn't open with STEP:")
    913-            return None
    914-    elif (mtime := sdlc.run_records.builder_started(folder)) is not None and not entry.get("built"):
    915-        rec = {**blank, "step": "build", "round": 1, "at": mtime}
    916-    else:
    917-        return None
    918-    renamed = sdlc.run_records.RENAMED
    919-    step = renamed.get(rec["step"], rec["step"])
    920-    if step == "stop":
    921-        return None
    922-    paused = step in sdlc.run_records.PAUSES
    923-    after = renamed.get(rec.get("after") or "", rec.get("after") or "")
    924-    at = AT.get(after) if paused else AT.get(step)
    925-    if step in ("handback", "done"):
    926-        at = len(TRACK)
    927-    if at is None:
    928-        return None

### Call 99

Command:
    sed -n 36,44p docs/REFERENCE.md; echo ----; sed -n 145,175p docs/REFERENCE.md; echo ----; grep -n "deploy" docs/REFERENCE.md | sed -n 1,60p | cut -c1-160
Exit: 0
Output:
    166:  `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `status` and the board try it read-only,
    167:  never creating it: held is a deploy still running; free, with no outcome written, is a close
    168:  that stopped before its deploy finished, and the way on is to rerun `/sdlc:close <NNN>`. No
    171:  when there is none: a timeout, or a deploy that never ran), its last line (`line`: the last
    177:Exit 0 removes the entry, and close reports `deploy: {state: done}`. Either way the change has
    178:landed and close exits 0. A deploy past thirty minutes is killed with its whole process group,
    181:Close never retries a deploy, a rerun of close included: a deploy has effects outside the repo.
    182:Close writes `started` just before it starts the command, and a rerun runs the deploy only when
    183:it takes the lock itself and finds the entry `deploying` with no `started`. An entry with
    184:`started` and its lock free is a close that ended mid-deploy: the rerun records it as stopped,
    188:`status` and the board show it among what needs you, and `sdlc.py deployed <NNN>` removes it.
    192:happened. `status` shows a running deploy under Landing, with its command and since when, and
    194:stderr's. Once the person has done what a stopped deploy's output says, `sdlc.py deployed <NNN>`,
    195:their word that it is done, removes the entry and runs nothing; it refuses while the deploy
    197:board a running deploy is a card in Landing (`deploy · deploying`), and every other is a card in
    200:train stops after a close whose deploy stopped, with that change landed (*The factory*,
    439:deployment, a database object, an environment) can tell the factory to wait for it rather than
    1036:open deploy its close isn't running comes first, a line of its own and not a change, in close's
    1037:words for it (`land_deploy`, in *Configuration*), a stopped one followed by its kept lines, and
    1120:Stalled 1`, holding the deploys waiting on the person, then Needs you cards, then Stalled cards, and only that heading,

### Call 100

Command:
    sed -n 175,205p docs/REFERENCE.md; echo ----; sed -n 1032,1040p docs/REFERENCE.md
Exit: 0
Output:
    runs. `/sdlc-factory:land` follows it in the line while a landing train holds the change. On the
    board a running deploy is a card in Landing (`deploy · deploying`), and every other is a card in
    the attention band, whose drawer shows the command, how it ended (`exited <n>`, `never ran:
    <why>` or `timed out`), each stream's last lines, and the way on to copy. The factory's landing
    train stops after a close whose deploy stopped, with that change landed (*The factory*,
    `plugins/factory/README.md`).

    A version line is `"version": "1.2.0"` (JSON) or `version = "1.2.0"` (TOML). A file with none,
    or more than one, is refused rather than guessed at.

    ----

    `status` ends with `■ Needs you`, which on the board leads the attention band at the top of the
    page: each change waiting on the person, its
    line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. Each
    open deploy its close isn't running comes first, a line of its own and not a change, in close's
    words for it (`land_deploy`, in *Configuration*), a stopped one followed by its kept lines, and
    counts in the section's total; one still running is under Landing instead. The
    texts are the board's (below), read by the same rules: `fix:` and
    each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and

### Call 101

Command:
    git grep -n "B<n>\|\`L<n>\`\|L<n>\b\|patching it\|patch round" -- docs README.md plugins/factory/README.md AGENTS.md | cut -c1-220 | head -30
Exit: 0
Output:
    plugins/factory/README.md:208:  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
    plugins/factory/README.md:237:  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
    plugins/factory/README.md:238:  never clear until a patch round opened since names them (an `unbuilt` signal). The same holds
    plugins/factory/README.md:240:  (`runs/land-fix-carried`), and a patch round that stopped. A train that ejects or stops a
    plugins/factory/README.md:242:  folder; a done patch round on it is amended into that commit (`Patched (patch-<k>): …`) when
    plugins/factory/README.md:245:  its reading stops, naming it, and `train --stop` carries it for a patch round. A
    plugins/factory/README.md:259:  landing review kept, a carried fix, a stopped patch round), acceptance checks not already
    plugins/factory/README.md:667:  doesn't follow, so it asks for no patch round; one answered in your own words is built as a
    plugins/factory/README.md:762:### The patch round
    plugins/factory/README.md:768:in the loop), a kept landing line no patch round has named since, a carried fix no done patch round
    plugins/factory/README.md:773:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    plugins/factory/README.md:785:steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    plugins/factory/README.md:1178:                                patch round's direction, and the landing's unbuilt signal
    plugins/factory/README.md:1179:                                names it until a done patch round does; read only while the
    plugins/factory/README.md:1181:  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
    plugins/factory/README.md:1295:[patch]                                    # a patch round's review, read from the base branch
    plugins/factory/README.md:1481:answer, kept change, carried fix or stopped patch round the build doesn't follow yet), held as
    plugins/factory/README.md:1482:`an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the
    plugins/factory/README.md:1483:person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a
    plugins/factory/README.md:1570:`land-verdicts`), a patch round (`patch`, `gate --patch`, `patch-verdicts`, and `agent`'s

### Call 102

Command:
    sed -n 1190,1215p docs/REFERENCE.md; grep -n "patching it" docs/REFERENCE.md
Exit: 0
Output:
    `L<n>`, a row's cells its build, gate, `reviews <k>/<n>` (each reviewer's verdict on hover),
    arbitrate and rework, each said `✓`, `now:` or nothing, and a `→ now: <step>` line under them;
    its drawer adds a table of the rounds against the gate, each reviewer and the arbiter. The round
    under way (build, gate, reviews *n/m*, arbitrate, rework, approve) is read from the
    `runs/step.md` its supervisor's `verdicts --record` writes (and `agent --task mend` as it starts:
    a stop being mended stays under Building, its step `mending <role>`, until its reply, or Needs
    you past the agent's 3-hour timeout). A stop says what it needs in one line: one being mended a
    line not in red, `mending the <role>: asking it again for round <n>'s reply`, and any other its
    action row, its problems and its way on in the drawer's Yours section. Red is kept for what needs
    the person. A run that stopped early
    reads `approve (stuck)` or `(untestable)` there, and, since the approver weighs it first, a line not
    in red: one reason in full, more counted (`stopped early, for the approver: 2 reasons`) and folded
    under the card. The current step shows how long it has
    run against the median time that step took at that tier, and at that review depth when 3 or more
    of them had it, in the last 20 closed factory changes (`12m · ~20m typical`, the median's basis on
    hover), over a bar that never fills past 95%, or its elapsed time alone with fewer than 3 of
    them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
    has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
    is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    resolving, stacking or waiting, gate or slow gate, acceptance run again after the commit, review,

### Call 103

Command:
    grep -n "put back\|patching" docs/REFERENCE.md | cut -c1-200 | head -20
Exit: 0
Output:
    1026:/sdlc:close NNN` line, but `→ /sdlc-factory:land NNN` for one a stopped train put back (its
    1152:decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
    1200:While the newest one runs, at `test` or on a change a train put back, its step under way is read
    1202:one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it
    1683:(one it changes is put back and the release refused), and the end of whose output is kept on the

### Call 104

Command:
    sed -n 1020,1030p docs/REFERENCE.md
Exit: 0
Output:
    `memory held outside the factory`, with the retry and deadline.

    `status` groups the open changes by the board's columns (below), in its order, by the same rule
    (`column()` in `sdlc.py`, which the board calls): `■ Planned`, `■ Designing`, `■ Building`, `■
    Ready` and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing`
    lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    /sdlc:close NNN` line, but `→ /sdlc-factory:land NNN` for one a stopped train put back (its
    landing commit on its branch, no `Close` commit for it on the base), which lands again through the
    train's gate, and a factory landing in flight on its change's line. The board's next step says the
    same.

### Call 105

Command:
    sed -n 150,175p AGENTS.md; echo ----; sed -n 205,230p plugins/factory/README.md
Exit: 0
Output:
      build, checks changed since your yes that the script's read-only list and the approver haven't
      both cleared, a refused push, a deploy that stopped, a command or agent that fails), naming
      why and the way on. When the base branch names `[commands] land_deploy`, each change's
      `sdlc.py close` runs its deploy after its close (the factory runs none of its own), every
      change carries a `deploy` signal so the batch never passes itself, and the question's details name
      the command. A deploy that stopped (any exit but 0, a timeout, or one that never ran) stops the
      train with that change landed, never an ejection or an undo: the stop names how it ended and
      its own last line, `sdlc.py status` shows its kept lines, and nothing is read into them. Do
      what its output says, then `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` again. Autopilot
      ends its run there. With the base
      branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close
      runs as its last step too (`Cleanup after its close:`), beside the deploy and never a signal.
      Since a close reads what it runs from the config an earlier change in the batch already landed,
      a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`, `close_cleanup`,
      `close_cleanup_runs`, `archive.target`, `archive.command`, `git.push` or `release.remote` (where
      a close pushes) carries a `commands` signal naming each key with its value on the base and once
      it lands (`What a close runs, as it sets it:` under the change), measured against where the
      change forked, so a key only the base moved is never its; a config that won't parse is the same
      signal, never an exclusion. The
      question then says your yes covers what its changes set taking effect, so such a batch never

### Call 106

Command:
    grep -n "land_deploy_handover\` lists" -A 6 AGENTS.md
Exit: 0
Output:
    166:`land_deploy_handover` lists, until it is done or the person's `deployed`; close holds `DEPLOY_LOCK` for the deploy's
    167-life, which `status` and the board try read-only (`deploy_running()`), and a rerun runs it only
    168-holding that lock with no `started` (`_step_deploy()`). Close refuses another change while the
    169-record holds one (`_open_deploys()`). In this repo, close hands itself to
    170-`main`'s script and then to the merged one (`_handoff()`), and the commands ship runs from a
    171-change's worktree to the change's own script (`_own_script()`): CONTRIBUTING.md, *When a change
    172-lands*.

### Call 107

Command:
    grep -n "In this repo, close hands itself" -A 3 AGENTS.md
Exit: 0
Output:
    170:In this repo, close hands itself to `main`'s script and then to the merged one (`_handoff()`), and the commands ship runs from a
    171-change's worktree to the change's own script (`_own_script()`): CONTRIBUTING.md, *When a change
    172-lands*.
    173-

### Call 108

Command:
    grep -n "deploy" skills/close/SKILL.md | cut -c1-220; echo ----; grep -n "deploy\|pick 1\|pick 2\|^1\. \|^2\. \|\*\*1\|\*\*2" plugins/factory/prompts/orienting.md | cut -c1-220 | head -30
Exit: 0
Output:
    120:`deploy`, put `, then run its deploy <deploy.command> from the main checkout` after the push and
    122:and what a deploy does is outside the repo.
    181:`deploy` in `done` (`deploy.state` `done`), say the deploy ran and exited 0. With `deploy.state`
    182:`stopped`, say the change has landed all the same and close never runs its deploy again; say how
    183:it ended, its exit (`deploy.exit`), or with none, `deploy.why` (it never ran: a refused push, a
    184:command that can't start) or a timeout (`deploy.line`); then show `deploy.tail`'s lines exactly as
    185:printed, stdout's and stderr's apart, reading nothing into them: the deploy's own output says
    186:what it means. Then end with `sdlc.py deployed <NNN>`, for the person to run once they've done
    187:what it says; no other change closes until then. With `deploy.ran` false, say the deploy didn't
    188:run and `deploy.why`: its record holds no deploy to run, or another close is running it. With
    189:`deploy_record_failed`, say the record couldn't be written, so the deploy didn't run. With
    ----
    23:  any deploy owed, and the person's instructions, ranked first.
    57:1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
    59:2. A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or
    98:  person that waits on their word) is part of pick 2, and each update's *Next for you* names it
    124:- The host's deploy and cleanup: each close runs the deploy once, and an owed or failed deploy
    125:  stops a train, so a host with deploy steps tends to land one change at a time.
    139:the change, the deploy and cleanup settings, risk signals, overlaps, the gate's measured time, the
    196:deploying the docs site: S1", and never listed in every update. The board and `instruct --list`

### Call 109

Command:
    sed -n 55,62p plugins/factory/prompts/orienting.md; echo ----; sed -n 72,82p skills/close/SKILL.md; sed -n 178,192p skills/close/SKILL.md
Exit: 0
Output:
    the merge, so a change never turns on its own deploy. A dropped change has none. While another
    change's deploy is open, `deploying` (running, or its close stopped before it finished) or
    `stopped`, close refuses, with that deploy's line: what happened and the way on, a rerun of its
    close or `sdlc.py deployed <NNN>`, the person's word that it is done.

    fixed, from its `Sdlc-Fixes:` line. When the report has `ran`, say which code ran the close:
    `main's code` (the session's own copy of the plugin wasn't the main checkout's) or `merged code`
    (the change brought the plugin's scripts, so its own code ran the steps after the merge). With
    `deploy` in `done` (`deploy.state` `done`), say the deploy ran and exited 0. With `deploy.state`
    `stopped`, say the change has landed all the same and close never runs its deploy again; say how
    it ended, its exit (`deploy.exit`), or with none, `deploy.why` (it never ran: a refused push, a
    command that can't start) or a timeout (`deploy.line`); then show `deploy.tail`'s lines exactly as
    printed, stdout's and stderr's apart, reading nothing into them: the deploy's own output says
    what it means. Then end with `sdlc.py deployed <NNN>`, for the person to run once they've done
    what it says; no other change closes until then. With `deploy.ran` false, say the deploy didn't
    run and `deploy.why`: its record holds no deploy to run, or another close is running it. With
    `deploy_record_failed`, say the record couldn't be written, so the deploy didn't run. With
    `cleanup` in `done`, say close ran `cleanup.command` and it exited 0. With `cleanup_failed`, say
    why, that the change has landed all the same, and end with `! <cleanup.command>` for the human
    to run once the cause is fixed: close won't run it again, since the change is gone. With

### Call 110

Command:
    grep -n "once they've done it. With \`deploy.ran\` false" -A 3 skills/close/SKILL.md
Exit: 0
Output:
    193:one, and end with `sdlc.py deployed <NNN>` once they've done it. With `deploy.ran` false, say the deploy didn't
    194-run and `deploy.why`: its record holds no deploy to run, or another close is running it. With
    195-`deploy_record_failed`, say the record couldn't be written, so the deploy didn't run. With
    196-`cleanup` in `done`, say close ran `cleanup.command` and it exited 0. With `cleanup_failed`, say

### Call 111

Command:
    sed -n 120,127p plugins/factory/prompts/orienting.md; grep -rn "orienting" tests/*.py | grep -i "line\|len\|words" | head -5
Exit: 0
Output:
    Whether to land a ready change now, alone, or wait for others to land with it is a judgment, never
    arithmetic. The supervisor recommends one, with its reasons, at handback and before the landing's
    question, and the person decides. It weighs:

    - The host's deploy and cleanup: each close runs the deploy once, and an owed or failed deploy
      stops a train, so a host with deploy steps tends to land one change at a time.
    - The change's nature: a sensitive or irreversible path, a migration, anything hard to undo tends
    tests/test_supervisor.py:620:def test_the_hook_prints_orienting_and_is_silent_in_an_agents_session(
    tests/test_supervisor.py:624:    `orienting.md` in the running plugin, then the file's text whole, then the open lines in rank

### Call 112

Command:
    grep -n "CONFIG_KEYS\|config key\|land_deploy" tests/test_feature_map.py | head; grep -n "land_deploy\|close_cleanup_runs" docs/FEATURES.md docs/PROCESS.md | cut -c1-160
Exit: 0
Output:
    172:    assert "docs.reviewed" in entries and "reviewed" in sdlc.CONFIG_KEYS["docs"]
    399:    "READS_CONFIG": "tests/test_skills.py's, the config keys each skill must name; AGENTS.md's "
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main

### Call 113

Command:
    sed -n 160,180p tests/test_feature_map.py
Exit: 0
Output:
    # Each term the vocabulary defines once, saying what it means now and what it never means.
    VOCABULARY = ("gate", "slow gate", "approval", "WAIT", "acceptance checks", "vet", "arbiter",
                  "verification", "validation", "parked")  # fmt: skip


    def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
        """227 R12.4: each of ship's passes (`PASS_NAMES`) has its `ship-<name>` entry, and the docs
        review's list key `docs.reviewed` one too."""
        entries = _entries()
        assert [n for n in sdlc.PASS_NAMES if f"ship-{n}" not in entries] == []
        assert "`sdlc:docs`" in entries["ship-docs"]
        assert "docs.reviewed" in entries and "reviewed" in sdlc.CONFIG_KEYS["docs"]


    def test_every_vocabulary_term_has_an_entry() -> None:
        """187 R6: each term has its entry, and `gate` no longer says it is a person's approval."""
        entries = _entries()
        assert [t for t in VOCABULARY if t not in entries] == []
        assert "approval at a WAIT" not in entries["gate"]
        for term in ("stop", "Sdlc-Stage", "Sdlc-AfterGate", "Sdlc-Landed"):

### Call 114

Command:
    grep -n "land deploy" docs/FEATURES.md | cut -c1-80; grep -c "" docs/FEATURES.md
Exit: 0
Output:
    58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_dep
    243

### Call 115

Command:
    sed -n 58p docs/FEATURES.md | cut -c400-1400
Exit: 0
Output:
    ` on the person for an exit `[commands] land_deploy_handover` lists, the one outcome that reads its output, for the person's command in one JSON line, shown and never run. Kept in `sdlc-deploy.json` in the git common dir until it is done or

### Call 116

Command:
    git grep -n -i "nothing read into\|reads nothing into\|read nothing into\|in either state\|either state" -- scripts plugins docs README.md AGENTS.md skills | cut -c1-200
Exit: 0
Output:
    AGENTS.md:162:the push and before the cleanup, never retried, nothing read into what it prints but a handover
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the
    docs/REFERENCE.md:160:dropped change lands nothing, so it deploys nothing. Close reads nothing into what the deploy
    plugins/factory/scripts/train.py:1718:    else `no exit`; then `: <line>` when it printed one. Reads nothing into either. One that
    scripts/closing.py:1149:    the deploy record that isn't this change's, in either state, a running one included."""
    scripts/sdlc.py:4973:    `DEPLOY_RECORD`, in either state, under `_main_lock()` so it never races a close's write. It

### Call 117

Command:
    sed -i '' 's/the deploy record that isn'"'"'t this change'"'"'s, in either state, a running one included."""/the deploy record that isn'"'"'t this change'"'"'s, in any state, a running one included."""/' scripts/closing.py 2>/dev/null; git diff --stat scripts/closing.py | tail -1
Exit: 0
Output:
     1 file changed, 39 insertions(+), 12 deletions(-)
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 118

Command:
    git status --short; grep -n "in any state, a running one included" scripts/closing.py
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/train.py
     M scripts/board.html
     M scripts/board.py
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_config_resolution.py
     M tests/test_deploy.py
     M tests/test_modules.py
     M tests/test_status.py
     M tests/test_train.py
    ?? .sdlc/work/516-cards-say-whats-happening/
    1149:    the deploy record that isn't this change's, in any state, a running one included."""

### Call 119

Command:
    git ls-files .sdlc/work/516-cards-say-whats-happening | head; git log --oneline -3
Exit: 0
Output:
    aab61523 Close 512-product-doc-horizon
    86dd32d8 A Horizon section in the product doc for long-term ideas
    eef812fe Close 511-checks-know-their-base

### Call 120

Command:
    grep -n "read into\|deploy" scripts/closing.py | head -20; sed -n 1,8p tests/test_deploy.py
Exit: 0
Output:
    1136:    command = (cfg or fallback)["commands"]["land_deploy"]
    1142:    elif handover := cfg["commands"].get("land_deploy_handover"):
    1147:def _open_deploys(c: _Close) -> list[str]:
    1148:    """Close's refusals for another change's open deploy (448 R9, 488 R11): one for each entry in
    1149:    the deploy record that isn't this change's, in any state, a running one included."""
    1150:    found = sdlc.deploy_record(c.main)
    1152:        f"{sdlc.deploy_line(name, entry, running=_running(c, name, entry))}; "
    1160:    """Whether another change's `deploying` entry is running now, its lock tried read-only."""
    1161:    return entry.get("state") == "deploying" and sdlc.deploy_running(c.main, name)
    1208:        self.deploy: dict | None = None  # the deploy plan (448)
    1209:        self.unrecorded: str | None = None  # why its `deploying` entry couldn't be written
    1210:        self.deploy_fd: int | None = None  # its deploy lock's descriptor, while held (488 R5)
    1211:        self.unheld = False  # its deploy lock couldn't be taken at its `Close` commit
    """A host's deploy after a landing (448, 488): `commands.land_deploy`, run by close from the main
    checkout once a shipped change has landed, after the push and before the cleanup. Read from the
    base branch's config before the merge, so a change can't turn on its own. Nothing is read into
    what it prints: `sdlc-deploy.json` in the git common dir holds it `deploying` from the `Close`
    commit, under close's lock for its life, and `stopped`, with its exit and last lines, if it ends
    any way but exit 0; never retried. Close refuses another change while one is open, until
    `sdlc.py deployed <NNN>`."""

### Call 121

Command:
    sed -n 56,66p plugins/factory/prompts/orienting.md
Exit: 0
Output:
    1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
       refused push.
    2. A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or
       a drafted spec or build question awaiting its yes; a design conversation still open, which
       waits on their word too; and a deploy waiting on the person, one whose exit the base's
       `land_deploy_handover` lists, handing them its step: theirs to do, not a broken pipeline.

    **To finish**

    3. Land what is ready, now or with others (*Landing now or waiting*, below), the defaults,

### Call 122

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -30
Exit: 0
Output:
          "what": "config",
          "where": "commands.land_deploy_handover",
          "class": "new",
          "default": [],
          "detail": "new since 2.1.0; docs/REFERENCE.md says what it does"
        }
      ],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",

### Call 123

Command:
    uv run --quiet --script scripts/sdlc.py record --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py record [-h] [--created [CREATED ...]] [--gitignore-line]

    options:
      -h, --help            show this help message and exit
      --created [CREATED ...]
                            the paths setup created
      --gitignore-line      setup added .claude/worktrees/ to .gitignore

### Call 124

Command:
    uv run --quiet --script scripts/sdlc.py record
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 2.1.0, 3 doc(s))

### Call 125

Command:
    git diff .sdlc/setup.json
Exit: 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 570905a2..d5bad766 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -12,6 +12,7 @@
         "commands.close_cleanup_runs",
         "commands.close_list",
         "commands.land_deploy",
    +    "commands.land_deploy_handover",
         "commands.land_rest",
         "commands.round_check",
         "commands.scan",

### Call 126

Command:
    uv run --quiet --script scripts/sdlc.py accept 516
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The supervisor reads a handover as the person's",
          "command": "f=plugins/factory/prompts/orienting.md; one=$(awk '/^1\\. /{p=1} /^2\\. /{p=0} p' \"$f\" | tr -s '[:space:]' ' '); two=$(awk '/^2\\. /{p=1} /^\\*\\*To finish/{p=0} p' \"$f\" | tr -s '[:space:]' ' '); printf '%s\\n' \"$one\
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "aab61523a9867ee139726d9a36cf616879f76683",
      "problems": [],
      "warnings": []
    }

### Call 127

Command:
    for f in docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; do echo "$f: $(git show HEAD:$f | grep -c '`waiting`') before, $(grep -c '`waiting`' $f) now"; done
Exit: 0
Output:
    docs/REFERENCE.md: 1 before, 3 now
    AGENTS.md: 0 before, 1 now
    plugins/factory/README.md: 0 before, 1 now
    skills/close/SKILL.md: 0 before, 2 now

### Call 128

Command:
    uv run --quiet --script scripts/sdlc.py accept 516
Exit: 0
Output:
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        },
        {
          "name": "The supervisor reads a handover as the person's",
          "command": "f=plugins/factory/prompts/orienting.md; one=$(awk '/^1\\. /{p=1} /^2\\. /{p=0} p' \"$f\" | tr -s '[:space:]' ' '); two=$(awk '/^2\\. /{p=1} /^\\*\\*To finish/{p=0} p' \"$f\" | tr -s '[:space:]' ' '); printf '%s\\n' \"$one\
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "aab61523a9867ee139726d9a36cf616879f76683",
      "problems": [],
      "warnings": []
    }

### Call 129

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> tests/test_board.py:6239:101
         |
    6237 |     assert _copies(_run_cards("deployView(input)", bare)) == ["sdlc.py deployed 294"]
    6238 |     trained = _run_cards("deployView(input)", {**d, "train": True})
    6239 |     assert _copies(trained) == ["! make deploy -- 294", "sdlc.py deployed 294", "/sdlc-factory:land"]
         |                                                                                                     ^
    6240 |     meta = _run_cards("deployMeta(input)", d)
    6241 |     assert "deploy · waiting on you" in _text(meta) and "exit 77" in _text(meta)
         |

    E501 Line too long (101 > 100)
        --> tests/test_board.py:7159:101
         |
    7157 |         _vouch(repo, folder, f"build/patch-{k}.done.md", "DONE\nREVIEWED: yes\n")
    7158 |     elif end == "stop":
    7159 |         _vouch(repo, folder, f"build/patch-{k}.stop.md", "STOP\nWHY: the gate was red three times\n")
         |                                                                                                     ^

    Found 2 errors.

### Call 130

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_deploy.py:247:28
        |
    246 |     assert got == {
        -         "state": "waiting", "exit": 77, "line": "make: *** [deploy] Error 77",
    247 +         "state": "waiting",
    248 +         "exit": 77,
    249 +         "line": "make: *** [deploy] Error 77",
    250 |         "tail": {"stdout": ["set up", said], "stderr": ["make: *** [deploy] Error 77"]},
        |

    1 file would be reformatted, 253 files already formatted

### Call 131

Command:
    uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    254 files already formatted

### Call 132

Command:
    git grep -n "two states\|in either state\|deploying\` or \`stopped\|\`deploying\` or \`stopped\`\|deploying or stopped" -- docs README.md AGENTS.md plugins skills scripts | cut -c1-200; echo ----; git grep -ln "close_cleanup_runs" -- docs README.md skills plugins guide defaults templates
Exit: 0
Output:
    ----
    docs/REFERENCE.md
    plugins/factory/README.md
    plugins/factory/scripts/landing.py
    plugins/factory/skills/autopilot/SKILL.md
    plugins/factory/skills/land/SKILL.md
    skills/close/SKILL.md

### Call 133

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 134

Command:
    grep -ln "def test_agents_md_architecture_stays_a_map\|def test_this_repos_setup_record_is_current" tests/*.py; echo "cpus=${SDLC_CPUS:-unset}"
Exit: 0
Output:
    tests/test_defaults.py
    tests/test_feature_map.py
    cpus=1

### Call 135

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 516
Exit: 1
Output:
            """455 R23: each sample is keyed by its change's review depth, its `runs/step.md`'s `DEPTH:`
            at the `Close` commit's parent, None without one; `<step>/<tier>` takes every sample and
            `<step>/<tier>/<depth>` that depth's alone, each from `MIN_CHANGES` changes or more, and a
            depthless sample never counts as light."""
    >       rows = [_row("builder", 60), _row("code", 30), _row("approver", 10)]
                    ^^^^^^^^^^^^^^^^^^^
    E       TypeError: _row() missing 2 required positional arguments: 'gate' and 'state'

    tests/test_board.py:5973: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[main]
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[master]
    FAILED tests/test_deploy.py::test_a_waiting_deploy_lands_and_holds_the_next_close
    FAILED tests/test_board.py::test_landing_typical_times_come_from_closed_factory_runs
    FAILED tests/test_board.py::test_an_old_verifier_row_counts_as_arbitrate - Ty...
    FAILED tests/test_board.py::test_typical_times_come_from_closed_factory_runs
    FAILED tests/test_board.py::test_the_estimate_is_capped_and_absent_without_history
    FAILED tests/test_board.py::test_history_is_read_once_per_base_branch_tip - T...
    FAILED tests/test_board.py::test_typical_times_split_by_depth - TypeError: _r...
    9 failed, 7673 passed, 88 skipped in 461.18s (0:07:41)

### Call 136

Command:
    grep -n "_row(" tests/test_board.py | grep -v "_patch_row\|def _row(k" | sed -n 1,3p; grep -n "^def _row" tests/test_board.py
Exit: 0
Output:
    1168:def _row(role: str, seconds: float | None) -> tuple[str, dict]:
    1175:    _row("spec-writer", 300), _row("builder", 100), _row("code", 30), _row("test", 50),
    1176:    _row("arbiter", 20), _row("builder", 40), _row("code", 10), _row("builder", None),
    1168:def _row(role: str, seconds: float | None) -> tuple[str, dict]:
    7165:def _row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:

### Call 137

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_board.py")
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    start = next(i for i, ln in enumerate(lines) if ln.startswith("# ---------------------------------------------------------------- 516: the patch round"))
    n = 0
    for i in range(start, len(lines)):
        new, k = re.subn(r"(?<![\w.])_row\(", "_patch_row(", lines[i])
        lines[i], n = new, n + k
    p.write_text("".join(lines), encoding="utf-8", newline="\n")
    print(start + 1, n)
    EOF
    grep -n "^def _row\|^def _patch_row" tests/test_board.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 10, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    1168:def _row(role: str, seconds: float | None) -> tuple[str, dict]:
    7165:def _row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:

### Call 138

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_board.py")
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    start = next(i for i, ln in enumerate(lines) if ln.startswith("# ---------------------------------------------------------------- 516: the patch round"))
    n = 0
    for i in range(start, len(lines)):
        new, k = re.subn(r"(?<![\w.])_row\(", "_patch_row(", lines[i])
        lines[i], n = new, n + k
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write("".join(lines))
    print(start + 1, n)
    EOF
    grep -n "^def _row\|^def _patch_row" tests/test_board.py; git status --short tests/
Exit: 0
Output:
    7136 23
    1168:def _row(role: str, seconds: float | None) -> tuple[str, dict]:
    7165:def _patch_row(k: int, built: bool, gate, state: str, reviews=(), why=None) -> dict:
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_config_resolution.py
     M tests/test_deploy.py
     M tests/test_modules.py
     M tests/test_status.py
     M tests/test_train.py

### Call 139

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "holds_the_next_close" 2>&1 | grep -E "^E  .{0,300}|passed|failed" | head -12
Exit: 0
Output:
    1 passed, 59 deselected in 1.19s

### Call 140

Command:
    uv run --group dev pytest -q -n 1 tests/test_deploy.py tests/test_adoption.py 2>&1 | grep -E "^E  .{0,300}|^FAILED|passed|failed" | head -30
Exit: 0
Output:
    E       KeyError: 'person_command'
    E       assert False
    E        +  where False = all(<generator object test_a_bare_repo_runs_a_change_from_new_to_close.<locals>.<genexpr> at 0x107242670>)
    E       assert False
    E        +  where False = all(<generator object test_a_bare_repo_runs_a_change_from_new_to_close.<locals>.<genexpr> at 0x107243370>)
    FAILED tests/test_deploy.py::test_a_waiting_deploy_lands_and_holds_the_next_close
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[main]
    FAILED tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[master]
    3 failed, 79 passed in 59.86s

### Call 141

Command:
    uv run --group dev pytest -q -n 1 tests/test_adoption.py 2>&1 | grep -B 30 "^E       assert False" | head -50
Exit: 0
Output:
    E       assert False
    E        +  where False = all(<generator object test_a_bare_repo_runs_a_change_from_new_to_close.<locals>.<genexpr> at 0x106b25b10>)

    tests/test_adoption.py:182: AssertionError
    ___________ test_a_bare_repo_runs_a_change_from_new_to_close[master] ___________
    [gw0] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/.venv/bin/python

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-3959/popen-gw0/test_a_bare_repo_runs_a_change1')
    trunk = 'master'

        @TRUNKS
        def test_a_bare_repo_runs_a_change_from_new_to_close(tmp_path: Path, trunk: str) -> None:
            root = tmp_path / "bare"
            root.mkdir()
            (root / "README.md").write_text("a repo with nothing set up\n", encoding="utf-8")
            (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
            _git(root, "init", "-q", "-b", trunk)
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", "init")
            if trunk != "main":

### Call 142

Command:
    uv run --group dev pytest -q -n 1 tests/test_deploy.py 2>&1 | grep -B 12 "KeyError" | head -40
Exit: 0
Output:
            nothing, the deploy's log one line."""
            config, made = _handover(tmp_path)
            root = _repo(tmp_path, config)
            _, branch = _shipped(root)
            ran = f'sh "{tmp_path}/deploy.sh" 001'
            code, out = _close(root, capsys, monkeypatch)
            assert code == 0 and out["refusals"] == [], out
            assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {branch}"
            deploy = out["deploy"]
            assert deploy["state"] == "waiting" and "deploy" not in out["done"], out
    >       assert deploy["person_command"] == f'touch "{made}"', deploy
                   ^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'person_command'

    <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/tests/test_deploy.py:342: KeyError

### Call 143

Command:
    sed -n 176,184p tests/test_adoption.py
Exit: 0
Output:
        cfg = _run(root, "config")
        assert cfg.returncode == 0, cfg.stderr
        out = json.loads(cfg.stdout)
        assert out["config_file"] is None
        commands = dict(out["commands"])
        assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
        assert all(v is None for v in commands.values())
        assert out["docs"]["review"]["source"] == "plugin"
        assert out["work"] == {

### Call 144

Command:
    uv run --group dev pytest -q -n 1 tests/test_deploy.py tests/test_adoption.py 2>&1 | grep -E "^E  .{0,200}|^FAILED|passed|failed" | head -10
Exit: 0
Output:
    82 passed in 78.81s (0:01:18)

### Call 145

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 516
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 146

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 516
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 147

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }

### Call 148

Command:
    ! git grep -n "in either state" -- docs AGENTS.md README.md scripts plugins skills
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: b24dac60-2db4-4fdf-b5e5-29f021c28ed8
Task: mend
Replaced: 9b1eef851a3b65c6

### Call 1

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py
Exit: 0
Output:
    ................................................                         [100%]
    48 passed in 36.45s

