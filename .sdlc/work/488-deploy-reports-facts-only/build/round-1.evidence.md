# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b9bc0020-b2ea-48cb-8771-5a8602f48dae
Task: build

### Call 1

Command:
    ls .sdlc/work/488-deploy-reports-facts-only/ && cat .sdlc/work/488-deploy-reports-facts-only/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - A host deploy that hands over to the person in its own words (exit 77 and a JSON line naming
      the person's command) reads as `failed`. Its board card says to fix it and run it by hand when
      nothing needed fixing, followed by `OWED_HINT`, a paragraph meant for the deploy's author, not
      the person reading the card.
    - `pending` says the close stopped before its deploy ran, and advises a rerun or a run by hand,
      while the deploy is still running. Following that advice starts a second deploy beside the
      first.

    Seen in another repo: an exit-77 handoff read as failed, and the pending card was shown while the
    deploy ran. No host is known to print the `SDLC-OWED:` marker: the one host whose deploy hands
    over says so in its own output.

    ## Outcome

    The deploy record says only what happened, in two states, and the host's own output says what it
    means:

    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/488-deploy-reports-facts-only/intent.md
Exit: 0
Output:
      contract this retires; the Windows rules (no `os.killpg` at the top of a script, a process
      group made portably).

    ## Constraints

    - A deploy runs at most once per close, rerun included; nothing here may make a rerun deploy.
    - A crashed close stays visible: free lock and no outcome is never read as done.
    - The lock is held by close alone; `status` and the board only try it, read-only, never creating
      it, as `train_run_held()` does.
    - The host's lines are shown verbatim, never interpreted.
    - Runs on Windows: killing the process group has a Windows form or a stated fallback.

    ## Open questions

    - ~~Where the lock lives and how its holder is known: one lock per deploy (keyed by change) or one
      for close's deploy step, and whether `_main_lock()` already held through the deploy serves.~~ Resolved: one lock per deploy, `sdlc-deploy.<NNN-slug>.lock` in the git common dir, its holder known by holding it; `_main_lock()` is let go bef
    - ~~How many last lines a stopped card shows, and whether stderr and stdout are both kept.~~ Resolved: the last 20 non-empty lines of each stream, kept apart, each cut to 300 characters (spec R2)
    - ~~Whether a record written by an older plugin (`owed` with `steps`, `failed`, `pending`) is read
      as stopped, with its lines, so an upgrade mid-deploy leaves nothing unreadable.~~ Resolved: `owed` and `failed` read as stopped, `pending` as deploying and started, never rerun, through one listed shim (spec R15, R16)
    - ~~How "never run" reads on a refused push, now that there are no `steps`: its command and why.~~ Resolved: stopped, with `exit: null`, its command and `why` (spec R4)

### Call 3

Command:
    cat .sdlc/work/488-deploy-reports-facts-only/spec.md
Exit: 0
Output:
    ## Alternatives rejected

    - **Remove the record (the subtraction):** the record is what keeps a crashed close visible, stops a rerun deploying twice, and holds the next close behind an unfinished deploy. Without it, all three go.
    - **Keep the marker beside the two states:** no host is known to print it, and the one host whose deploy hands over says so in its own words. Keeping it would leave two ways to say one thing, plus a hint on every card teaching a format no o
    - **A config key for the exits that mean "the rest is yours" (`land_deploy_handoff_exit = 77`):** it's still the plugin reading meaning into an exit, now with a setting to keep in step. The host's output already says what the exit means.
    - **A clock (call `deploying` older than `DEPLOY_TIMEOUT` crashed):** a suspended laptop or a slow host misreads, and the intent rules it out.
    - **Hold `_main_lock()` through the deploy, and read it as deploying:** that lock also guards number claims, `inbox-commit`, `setup-commit` and every close. Holding it for up to thirty minutes would block them all, and a held main lock does
    - **A pid in the record, checked for liveness:** pids get reused, checking one differs on Windows, and a live pid doesn't prove it's the close.
    - **One lock for every deploy:** a held lock couldn't say which entry it vouches for. Close allows only one open deploy, but a rerun of the same change and an entry left from before the refusal rule still make the name matter.
    - **Rerun a deploy whose start was recorded:** this was today's behaviour for a `pending` left by a close killed mid-deploy, and it can deploy twice. The design writes `started` and never reruns one.
    - **Read an older `pending` as not yet started:** it could run a deploy an older close is still running during an upgrade. Reading it as started costs at most one `deployed` by hand.

    ## Verification

    - `./check.sh`. Healthy output: ruff and the formatter check are clean; pytest passes with no failures and a non-zero count, `tests/test_deploy.py`, `tests/test_status.py`, `tests/test_board.py`, `tests/test_train.py` and `tests/test_autopi
    - `uv run --group dev pytest -q -m portable`. It passes, including `test_the_deploy_starts_in_a_group_of_its_own`. CI's Windows job runs the same set.
    - `uv run --group dev pytest tests/test_deploy.py -q`. Every R1 to R8, R11, R12 and R15 test passes. Revert R6's `started` check and `test_a_rerun_never_runs_a_started_deploy` goes red.
    - This change's `checks.md`, its sections **The marker's reader is gone** and **The docs say two states**, run through `/sdlc:ship`'s `accept`, or the factory's `accept`. Each `sh` block exits 0.
    - `uv run --quiet --script scripts/sdlc.py status`. In this repo, which sets no `land_deploy`, it prints no deploy line, and `status --json` has `"deploys": []`.
    - The person's, not a requirement's check: on a host repo that sets `land_deploy`, close a change and keep the board open while the deploy runs. The card should sit in Landing as `deploy · deploying` with its command and start time. On a de

### Call 4

Command:
    cat .sdlc/work/488-deploy-reports-facts-only/plan.md; ls -R .sdlc/work/488-deploy-reports-facts-only/runs; git status --short; git log --oneline -3
Exit: 0
Output:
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
    ?? .sdlc/work/488-deploy-reports-facts-only/
    78020df2 Close 484-landing-reuses-a-green-build-gate
    a3cbb494 A landing reuses a change's green build gate when the base moved by the register alone
    368ac72e File 2026-12-20-30

### Call 5

Command:
    grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS|DEPLOY_RECORD|deploy_record|deploy_line|deploys_of|_open_deploys|_step_deploy|_run_deploy|DEPLOY_TIMEOUT|DEPLOY_TAIL|DEPLOY_LINE|cmd_deployed|_deploy_stop|deploy_stop|DEPLOY_STOPPED|_own_group|_communicate_whole|_kill_group|_try_lock|_ticket_alive|train_run_held|_unlock\b' --include='*.py' --include='*.html' --include='*.md' --include='*.toml' . | grep -v '^./.sdlc/work/488-deploy-reports-facts-only' | grep -v '^./.sdlc/retros\|^./.sdlc/reports\|CHANGELOG' | cut -c1-220
Exit: 0
Output:
    AGENTS.md:155:the push and before the cleanup, never retried: owed (`SDLC-OWED:`) or failed is a report key,
    AGENTS.md:156:never a failed close. Its record, `DEPLOY_RECORD` in the git common dir, holds it `pending` from
    AGENTS.md:158:refuses another change while it holds one (`_open_deploys()`). In this repo, close hands itself to
    AGENTS.md:221:`status` reads it (`train_run_held()`, which both ask). Its docstring; REFERENCE.md,
    AGENTS.md:366:the train's run lock, for the board and `status` (`train_run_held()`), the train state
    AGENTS.md:368:(`deploys_of()`, 463), the train log in the git common dir (`TRAIN_LOG`), for
    AGENTS.md:399:close whose deploy is owed or failed (`_deploy_stop()`): a batch lands as a train
    plugins/factory/README.md:205:  command. A deploy that is owed (its last lines `SDLC-OWED: <command>`, one a step) or failed
    plugins/factory/scripts/autopilot.py:164:        held = factory._try_lock(fd)
    plugins/factory/scripts/autopilot.py:169:                factory._unlock(fd)
    plugins/factory/scripts/autopilot.py:1398:    if stopped and (why := deploy_stop(run_out.get("deploys") or [], landed)):
    plugins/factory/scripts/autopilot.py:1399:        got["deploy_stop"] = why
    plugins/factory/scripts/autopilot.py:1403:def deploy_stop(deploys: list[dict], landed: list[str]) -> str | None:
    plugins/factory/scripts/autopilot.py:1588:    if got.get("deploy_stop") and not state.get("deploy_stop"):
    plugins/factory/scripts/autopilot.py:1589:        state["deploy_stop"] = got["deploy_stop"]
    plugins/factory/scripts/autopilot.py:1674:            ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
    plugins/factory/scripts/autopilot.py:1702:    if why := state.get("deploy_stop"):
    plugins/factory/scripts/autopilot.py:1703:        return f"{DEPLOY_STOPPED}: {why}"
    ...
    </persisted-output>

### Call 6

Command:
    cut -c1-200 <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-488-deploy-reports-facts-only/b9bc0020-b2ea-48cb-8771-5a8602f48dae/tool-results/bpjhwf6f1.txt | grep -v '^tests/' | grep -v '_try_lock\|_unlock\|_ticket_alive\|train_run_held' 
Exit: 0
Output:
    scripts/sdlc.py:4873:        if err := _write_deploy_record(main, found[0], None):
    scripts/sdlc.py:4886:    return cmd_deployed(root, args.id)
    scripts/sdlc.py:4989:                    env={**host_env(), SDLC_CPUS: str(cpus)}, **_own_group(),
    scripts/sdlc.py:4991:                stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
    scripts/sdlc.py:5584:def _kill_group(proc: subprocess.Popen) -> tuple | None:
    scripts/sdlc.py:5617:def _own_group() -> dict:
    scripts/sdlc.py:5619:    `_kill_group()` can end everything it starts: a new session on POSIX, a new process group on
    scripts/sdlc.py:5626:def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:
    scripts/sdlc.py:5627:    """`proc.communicate(timeout=timeout)` for a host's command started with `_own_group()`: on a
    scripts/sdlc.py:5629:    (`_kill_group()`), not only the `sh` (458), and the exception raised on, a timeout carrying the
    scripts/sdlc.py:5635:        read = _kill_group(proc)
    scripts/sdlc.py:5640:        _kill_group(proc)
    scripts/sdlc.py:5647:    that a timeout kills whole (`_kill_group()`) after `CASE_SCOPE_TIMEOUT`, and read what it
    scripts/sdlc.py:5660:            **_own_group(),
    scripts/sdlc.py:5667:        _kill_group(proc)
    scripts/sdlc.py:5672:        _kill_group(proc)
    scripts/sdlc.py:14194:                          "deploys": deploys_of(home)}))  # fmt: skip
    scripts/sdlc.py:14197:    a["deploys"] = deploys_of(home)
    skills/close/SKILL.md:188:say so next time by ending its output with an `SDLC-OWED: <command>` line per step. With
    skills/close/SKILL.md:189:`deploy_record_failed`, say the record couldn't be written, so the deploy didn't run. With

### Call 7

Command:
    sed -n 1070,1150p scripts/closing.py && echo ---- && sed -n 1340,1390p scripts/closing.py && echo ---- && sed -n 1480,1730p scripts/closing.py
Exit: 0
Output:
                sdlc._sh(command), cwd=main, capture_output=True, encoding="utf-8",
                errors="replace", timeout=DEPLOY_TIMEOUT, stdin=subprocess.DEVNULL,
                env=sdlc.host_env(),
            )  # fmt: skip
        except subprocess.TimeoutExpired as e:
            tail = {"stdout": _tail(_said(e.stdout)), "stderr": _tail(_said(e.stderr))}
            line = f"timed out after {DEPLOY_TIMEOUT}s"
            return {"state": "failed", "exit": None, "line": line, "tail": tail}
        except OSError as e:
            line = f"didn't run: {e}"[:DEPLOY_LINE]
            return {"state": "failed", "exit": None, "line": line, "tail": {"stdout": [], "stderr": []}}
        return deploy_outcome(ran.returncode, ran.stdout or "", ran.stderr or "")


    def _said(captured: bytes | str | None) -> str:
        """What a timed-out run captured, as text: `TimeoutExpired` holds bytes whatever the text
        mode, so they are decoded as UTF-8 with `errors="replace"`."""
        if isinstance(captured, bytes):
            return captured.decode("utf-8", errors="replace")
        return captured or ""

### Call 8

Command:
    sed -n 260,275p scripts/sdlc.py && echo ---- && sed -n 4740,4890p scripts/sdlc.py && echo ---- && sed -n 5580,5680p scripts/sdlc.py
Exit: 0
Output:
            )  # fmt: skip
        except OSError as e:
            return unread(f"didn't run: {e}")
        try:
            stdout, stderr = proc.communicate(timeout=CASE_SCOPE_TIMEOUT)
        except subprocess.TimeoutExpired:
            _kill_group(proc)
            return unread(f"timed out after {CASE_SCOPE_TIMEOUT}s")
        except BaseException:
            # In a session of its own, a Ctrl-C never reaches the scope: end it here, as
            # `subprocess.run` would, before `_base_tree()` removes its working directory.
            _kill_group(proc)
            raise
        if proc.returncode != 0:
            said = ((stderr or "").strip() or (stdout or "").strip()).splitlines()
            return unread(
                f"exit {proc.returncode}"
                + (f", the scope said: {_their_words(said[-1])}" if said else "")
            )
        try:

### Call 9

Command:
    grep -n 'def _try_lock\|def _ticket_alive\|def train_run_held\|def _unlock\|def _main_lock\|^class _Close\|def cmd_close\|def _run_close_steps\|def _hand_back\|def _handoff\|c.deploy =\|c.unrecorded\|deploy\b' scripts/sdlc.py scripts/closing.py | grep -v '^scripts/sdlc.py:4[78]' | head -60
Exit: 0
Output:
    scripts/closing.py:1524:        _step_deploy(c)
    scripts/closing.py:1531:    # Under `_main_lock()`: a deploy another close recorded since `_close_refusals()` read it
    scripts/closing.py:1598:    if err is None and tracked and c.deploy:
    scripts/closing.py:1599:        # This run made the `Close` commit: the deploy is owed from now, inside the same hold of
    scripts/closing.py:1601:        entry = {"state": "pending", "command": c.deploy["command"], "at": sdlc._checked_now()}
    scripts/closing.py:1602:        c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
    scripts/closing.py:1603:        if c.unrecorded:
    scripts/closing.py:1604:            c.report["deploy_record_failed"] = c.unrecorded
    scripts/closing.py:1666:def _step_deploy(c: _Close) -> None:
    scripts/closing.py:1670:    plan, report = c.deploy, c.report
    scripts/closing.py:1673:    if c.unrecorded:
    scripts/closing.py:1674:        owed = "the deploy record couldn't be written"
    scripts/closing.py:1680:        # Never run: its one step is the deploy itself (463 R6).
    scripts/closing.py:1685:        report["deploy"] = {**plan, "ran": False, "why": "its record holds no pending deploy"}
    scripts/closing.py:1688:        outcome = _run_deploy(c.main, plan["command"])
    scripts/closing.py:1693:    report["deploy"] = outcome
    scripts/closing.py:1695:        report["done"].append("deploy")
    scripts/closing.py:1696:    if c.unrecorded:
    scripts/closing.py:1704:def _run_deploy(main: Path, command: str) -> dict:
    scripts/closing.py:1705:    """Run the host's deploy once from the main checkout and read its outcome

### Call 10

Command:
    sed -n 4250,4330p scripts/sdlc.py && echo ---- && sed -n 140,240p scripts/closing.py && echo ---- && sed -n 1160,1300p scripts/closing.py && sed -n 1420,1480p scripts/closing.py
Exit: 0
Output:
        if c.kind == "dropped":
            landing = [("verify", _step_verify), ("measure", _step_measure), ("archive", _step_archive)]
            landing.append(("record", _step_record))
        else:
            landing = [("merge", _step_merge), ("verify", _step_verify), ("measure", _step_measure)]
            landing += [("archive", _step_archive), ("remove folder", _step_remove_folder)]
        return [
            *landing,
            ("remove worktree", _step_remove_worktree),
            ("delete branch", _step_delete_branch),
        ]


    def _run_close_steps(c: _Close, steps: list[tuple[str, object]]) -> int:
        """Run the steps in order, under `_main_lock()` from the first until the `Close` or `Drop`
        commit; then the push, or the nudge, and the cleanup. A step that fails stops the close with
        what's left skipped (exit 1), a close run from inside the worktree stops before removing it
        (exit 3), and a merge that brings new scripts hands the rest to them (`_handoff()`), its hold
        let go when the child says its `Close` commit is made (`LOCK_RELEASE_ENV`), or when it exits.
        A close that was handed off says so itself once its own hold is closed (`_hand_back()`)."""

### Call 11

Command:
    grep -n 'def _unlock\|def _lock\b\|def _lock(' scripts/closing.py && wc -l tests/test_deploy.py && grep -n '^def \|^@pytest\|^@' tests/test_deploy.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    grep -n '_unlock\b\|^def _lock\|_unlock =' scripts/closing.py | head; ls tests | grep -i deploy; grep -ln 'deploy_record\|land_deploy\|deploy_line\|deploys_of\|SDLC-OWED' tests/*.py
Exit: 0
Output:
    81:def _msvcrt_unlock(fd: int) -> None:
    94:def _flock_unlock(fd: int) -> None:
    96:    `factory.py`'s `_unlock()` does: a lock held past its use is the trap 309 hit."""
    103:_lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)
    106:def _lock_path(home: Path) -> Path:
    133:def _lock_depth() -> dict[str, int]:
    174:            _unlock(fd)
    test_deploy.py
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_config_resolution.py
    tests/test_deploy.py
    tests/test_land.py
    tests/test_skills.py
    tests/test_train.py

### Call 13

Command:
    wc -l tests/test_deploy.py && grep -n '^def \|^@pytest\|^@' tests/test_deploy.py; grep -n 'deploy\|OWED' tests/test_land.py tests/test_skills.py tests/test_config_resolution.py tests/test_status.py | cut -c1-200
Exit: 0
Output:
    tests/test_status.py:132:def _deploys(root: Path) -> None:
    tests/test_status.py:133:    """Three open deploys in the record: 290's owed, written before steps were kept (463 R7),
    tests/test_status.py:139:                          "tail": {"stdout": [], "stderr": []}, "deploy_command": "make deploy",
    tests/test_status.py:146:def test_status_shows_each_open_deploy_under_needs_you(tmp_path, capsys, monkeypatch) -> None:
    tests/test_status.py:147:    """448 R11: each entry in the deploy record is a Needs you line with its change, its state,
    tests/test_status.py:148:    the command or the line, and the way on; `--json` carries them as `deploys`, [] with none."""
    tests/test_status.py:151:    assert data["deploys"] == []
    tests/test_status.py:152:    _deploys(root)
    tests/test_status.py:155:    got = {d["change"]: d for d in data["deploys"]}
    tests/test_status.py:162:    # 463 R8: every step, in order, with the deploy command that ran; no train names any.
    tests/test_status.py:164:    assert got["292-open-four"]["deploy_command"] == "make deploy"
    tests/test_status.py:169:    assert "owed" in owed and "./admin.sh 290" in owed and "sdlc.py deployed 290" in owed
    tests/test_status.py:171:    assert "failed" in failed and "it broke" in failed and "sdlc.py deployed 291" in failed
    tests/test_status.py:173:    at = [steps.index(s) for s in [*STEPS, "sdlc.py deployed 292"]]
    tests/test_status.py:179:def test_status_names_the_landing_when_a_train_holds_the_deploy(
    tests/test_status.py:182:    """463 R8: with the factory's train state naming the change in its `order`, its deploy's way
    tests/test_status.py:185:    _deploys(root)
    tests/test_status.py:190:    got = {d["change"]: d for d in data["deploys"]}
    tests/test_status.py:195:    assert line.endswith("then sdlc.py deployed 292, then /sdlc-factory:land"), line
    tests/test_status.py:198:    got = json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"]

### Call 14

Command:
    sed -n 14100,14130p scripts/sdlc.py; sed -n 14185,14200p scripts/sdlc.py; grep -n 'deploys\|Landing\|def print_status\|Needs you' scripts/sdlc.py | sed -n 1,80p | grep -n '' | head -80
Exit: 0
Output:
                              "deploys": deploys_of(home)}))  # fmt: skip
            return 0
        a["ready"] = ready_to_close(root) + held_by_rebase(home)
        a["deploys"] = deploys_of(home)
        # Unconfigured, status shows only a count, so the intents behind it aren't read.
        cfg = load_config(home)[0]
        a["trunk"] = cfg["git"]["base"]
    1:4841:def deploys_of(home: Path) -> list[dict]:
    2:7828:    """The board's column, by the state of the work, checked in this order: Needs you for a file
    3:7833:    Landing for a change committed and on its way (shipped or dropped and waiting on close,
    4:13793:    ("ready", "Ready"), ("landing", "Landing"),
    5:13897:def print_status(a: dict) -> None:
    6:14064:    # keeps, never a step waiting on the person, so a section of their own, not Needs you.
    7:14100:    # most of the time, and just above Needs you, since the person may have to take it.
    8:14115:    deploys = a.get("deploys") or []
    9:14116:    print(f"\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")
    10:14117:    if not recs and not closing and not deploys:
    11:14119:    for d in deploys:
    12:14194:                          "deploys": deploys_of(home)}))  # fmt: skip
    13:14197:    a["deploys"] = deploys_of(home)

### Call 15

Command:
    sed -n 13897,14100p scripts/sdlc.py
Exit: 0
Output:
            print(f"\n■ Skill evals: {nudge}")
        rdue = (rel or {}).get("due")
        if rdue and rdue["due"]:
            print(f"\n■ Release due: {'; '.join(rdue['why'])}  /sdlc:release")
        dues = [u for u in (rel or {}).get("units") or [] if (u.get("due") or {}).get("due")]
        if dues:
            why = "; ".join(f"{u['name']}: {', '.join(u['due']['why'])}" for u in dues)
            print(f"\n■ Release due: {why}  /sdlc:release")
        due = a.get("retro_due")
        if due and due["due"]:
            print(f"\n■ Retro due: {'; '.join(due['why'])}  /sdlc:retro")

        print(f"\n■ Problems: {len(a['problems'])}")
        if not a["problems"]:
            print("    none ✅")
        for pr in a["problems"]:
            print(f"    ⚠  {pr['dir']}: {pr['detail']}")

        # A factory change idle at a step its supervisor owes (435 R11): left out with none, which is
        # most of the time, and just above Needs you, since the person may have to take it.

### Call 16

Command:
    sed -n 1,60p tests/test_status.py | head -70; sed -n 125,205p tests/test_status.py; grep -n 'STATUS_STATES =' -A6 scripts/sdlc.py
Exit: 0
Output:
        state.write_text(json.dumps({"order": ["292-open-four"], "changes": {}}), encoding="utf-8")
        before = _common(root)
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        got = {d["change"]: d for d in data["deploys"]}
        assert got["292-open-four"]["train"] is True and got["290-open-two"]["train"] is False
        assert got["292-open-four"]["said"].endswith(", then /sdlc-factory:land")
        out = _status(root, capsys, monkeypatch)
        line = next(ln for ln in out.splitlines() if "292-open-four" in ln)
        assert line.endswith("then sdlc.py deployed 292, then /sdlc-factory:land"), line
        assert _common(root) == before
        state.write_text('{"order": ["292-open-four"]}', encoding="utf-8")
        got = json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"]
        assert not any(d["train"] for d in got)
    13791:STATUS_STATES = (
    13792-    ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
    13793-    ("ready", "Ready"), ("landing", "Landing"),
    13794-)  # fmt: skip
    13795-STATUS_TILDE = "    ~ = scaffolded from the template, not written yet"
    13796-
    13797-

### Call 17

Command:
    grep -n 'deploy\|inColumn' scripts/board.html | head -60; sed -n 1125,1200p scripts/board.html
Exit: 0
Output:
      out.push(h("h4", {}, "What ran"),
        h("p", {}, ran ? h("code", {}, ran) : "the deploy command wasn't kept", exit ? ` · ${exit}` : null));
      if (d.tail) {
        out.push(h("h4", {}, "Its output's last lines"),
          ...tailBlock("stdout", d.tail.stdout || []), ...tailBlock("stderr", d.tail.stderr || []));
      }
      const before = d.state === "failed" ? "Fix the deploy and run it by hand, then:"
        : d.state === "pending" ? `Rerun /sdlc:close ${number}, or run the deploy by hand, then:`
        : "Once your steps are done:";
      out.push(h("h4", {}, "The way on"), h("p", {}, before), copyable(`sdlc.py deployed ${number}`));
      if (d.train) out.push(copyable("/sdlc-factory:land"));
      return out;
    }

    // A seed's kind (455 R25): a tinted pill with its icon, a bug's severity beside its word.
    const KIND_ICONS = { bug: "bug", idea: "bulb", nit: "sparkle" };
    function kindPill(r) {
      const words = r.kind === "bug" && r.severity ? `bug · ${r.severity}` : r.kind;
      return h("span", { class: `kind ${r.kind}` }, icon(KIND_ICONS[r.kind] || "bulb", r.kind), words);
    }

### Call 18

Command:
    sed -n 1545,1625p scripts/board.html; grep -n 'deploy' tests/test_board.py | head -60
Exit: 0
Output:
    6037:    assert "make deploy 290" in said and "77" in said
    6042:    trained = _run_cards("deployView(input)", {**owed, "train": True})
    6043:    assert _copies(trained) == [*STEPS, "sdlc.py deployed 290", "/sdlc-factory:land"]
    6044:    assert "your steps" in _text(_run_cards("deployMeta(input)", owed))
    6045:    failed = _run_cards("deployView(input)", DEPLOYS["failed"])
    6047:    assert _copies(failed) == ["sdlc.py deployed 291"]
    6048:    pending = _text(_run_cards("deployView(input)", DEPLOYS["pending"]))
    6049:    assert "make deploy 292" in pending and "not run yet" in pending
    6050:    # A record from before 463 (no tail, no deploy command) still opens.
    6052:           "deploy_command": None, "train": False, "said": "x"}  # fmt: skip
    6053:    assert _copies(_run_cards("deployView(input)", old)) == ["./a", "sdlc.py deployed 293"]
    6057:def test_the_deploy_drawer_is_built_by_h() -> None:
    6058:    """463 R13: the deploy card, its view and its drawer build every node with `h()`, never
    6059:    `innerHTML`, since a tail line is the host's raw output; a click on a deploy card opens it, a
    6062:    for name in ("deployCard", "deployView", "deployMeta", "openDeploy", "paintDeploy"):
    6066:    for name in ("deployCard", "deployView", "deployMeta", "paintDeploy"):
    6069:    assert "openDeploy(b.dataset.deploy)" in script
    6070:    assert "if (open && open.deploy) paintDeploy();" in script
    6071:    assert "sdlc.py deployed cleared it." in script
    6073:    assert "data-deploy" in close

### Call 19

Command:
    sed -n 1370,1400p tests/test_board.py; sed -n 5095,5125p tests/test_board.py; sed -n 5950,6080p tests/test_board.py
Exit: 0
Output:
        _, script = _page_parts()
        for name in ("deployCard", "deployView", "deployMeta", "openDeploy", "paintDeploy"):
            body = re.search(rf"^function {name}\([^)]*\) \{{(.*?)^\}}", script, re.S | re.M)
            assert body, name
            assert "innerHTML" not in body.group(1), name
        for name in ("deployCard", "deployView", "deployMeta", "paintDeploy"):
            body = re.search(rf"^function {name}\([^)]*\) \{{(.*?)^\}}", script, re.S | re.M)
            assert "h(" in body.group(1), name
        assert "openDeploy(b.dataset.deploy)" in script
        assert "if (open && open.deploy) paintDeploy();" in script
        assert "sdlc.py deployed cleared it." in script
        close = re.search(r"^function closeDrawer\(\) \{(.*?)^\}", script, re.S | re.M).group(1)
        assert "data-deploy" in close


    @pytest.mark.portable
    def test_icons_are_built_never_parsed() -> None:
        """455 R14: one SVG builder makes every SVG node by name in the SVG namespace and sets each
        attribute alone; every icon comes through `icon()` with a label; no sink is used."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")

### Call 20

Command:
    sed -n 35,50p plugins/factory/scripts/landing.py; sed -n 4925,4965p plugins/factory/scripts/landing.py; sed -n 5095,5125p plugins/factory/scripts/landing.py; sed -n 1390,1420p plugins/factory/scripts/autopilot.py; grep -n 'deploy' plugins/factory/scripts/autopilot.py | grep -v '^139[0-9]\|^140' 
Exit: 0
Output:
        """Whether change `name`'s `Close` commit is on its base branch's upstream: its close pushed."""
        base = factory._base(main)
        if not base:
    1412:            return f"{d['change']}'s deploy is owed: {'; '.join(map(str, steps))}"
    1413:        return f"{d['change']}'s deploy failed: {d.get('line')}"
    1588:    if got.get("deploy_stop") and not state.get("deploy_stop"):
    1589:        state["deploy_stop"] = got["deploy_stop"]
    1674:            ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
    1702:    if why := state.get("deploy_stop"):
    1886:# The run's end when a landing's deploy is owed or failed (448 R14).
    1887:DEPLOY_STOPPED = "a landing's deploy stopped the run"
    1891:    goal: dict, bounds: dict, cfg: dict, deploy: str | None = None, cleanup: str | None = None
    1894:    `deploy` (the base branch's `land_deploy`, 448 R14) the deploy each landing runs, and with
    1897:    deploying = (
    1898:        f", each landed change's deploy ({deploy}) run from the main checkout after its close, "
    1900:        if deploy
    1904:        deploying += (
    1915:        f"contract, and lands the rest in batches as by=autopilot{deploying}, pushed as git.push "
    1953:    deploy, cleanup = factory.landing.base_deploy(main), factory.landing.base_cleanup(main)
    1954:    question = None if goal is None else preview_question(goal, bounds, cfg, deploy, cleanup)

### Call 21

Command:
    sed -n 1885,1920p plugins/factory/scripts/autopilot.py; grep -n 'deploy' plugins/factory/skills/autopilot/SKILL.md plugins/factory/skills/land/SKILL.md skills/close/SKILL.md plugins/factory/README.md docs/FEATURES.md README.md | cut -c1-250
Exit: 0
Output:
    skills/close/SKILL.md:180:`deploy` in `done` (`deploy.state` `done`), say the deploy ran and exited 0. With `deploy.state`
    skills/close/SKILL.md:181:`owed`, say the change has landed and the person's steps are owed: show each of `deploy.steps`, in
    skills/close/SKILL.md:182:order, numbered, for the human to run (`deploy.command` alone when it has no `steps`), and
    skills/close/SKILL.md:183:`deploy.why` when set (a refused push never ran the deploy), then `sdlc.py deployed <NNN>` once
    skills/close/SKILL.md:184:they are done; no other change closes until then. With `deploy.state` `failed`, say the deploy
    skills/close/SKILL.md:185:failed (`deploy.exit`, `deploy.line`), show `deploy.tail`'s last lines, stdout's and stderr's
    skills/close/SKILL.md:187:and runs it, then `sdlc.py deployed <NNN>`. A deploy whose failure is really the person's turn can
    skills/close/SKILL.md:189:`deploy_record_failed`, say the record couldn't be written, so the deploy didn't run. With
    plugins/factory/README.md:201:  both cleared, a refused push, a deploy owed or failed, a command or agent that fails), naming
    plugins/factory/README.md:202:  why and the way on. When the base branch names `[commands] land_deploy`, each change's
    plugins/factory/README.md:203:  `sdlc.py close` runs its deploy after its close (the factory runs none of its own), every
    plugins/factory/README.md:204:  change carries a `deploy` signal so the batch never passes itself, and the question names the
    plugins/factory/README.md:205:  command. A deploy that is owed (its last lines `SDLC-OWED: <command>`, one a step) or failed
    plugins/factory/README.md:208:  deployed <NNN>`, then `/sdlc-factory:land` again. Autopilot ends its run there. With the base
    plugins/factory/README.md:210:  runs as its last step too (`Cleanup after its close:`), beside the deploy and never a signal.
    plugins/factory/README.md:212:  a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`, `close_cleanup`,
    plugins/factory/README.md:251:  that didn't read), your `[land] probe` refusing it or not reading, the base branch's deploy, a
    plugins/factory/README.md:560:  at a time may use (a shared deployment, a database object) can say so: set `[park] exit` on the
    plugins/factory/README.md:642:  build`) needs done before it runs, such as an admin-only deploy that makes the tables it reads,
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried: done, owed (its

### Call 22

Command:
    grep -n 'deploy' tests/test_train.py | cut -c1-200 | head -60
Exit: 0
Output:
    5816:    tmp_path, capsys, monkeypatch, deploy, said, way
    5818:    """448 R13: a `land --close` whose `deploy` is owed or failed stops the loop with the change
    5820:    `sdlc.py deployed`, then the landing again; and the exit JSON lists each close's deploy."""
    5821:    result = {"out": {"done": ["merge"], "deploy": deploy}}
    5827:    assert way in stopped["way_on"] and "sdlc.py deployed 002" in stopped["way_on"], stopped
    5829:    assert out["deploys"] == [{"change": "002-bb", **deploy}]
    5833:def test_a_refused_push_and_an_owed_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
    5835:    deploy = {"state": "owed", "command": "make deploy 002", "why": "the push was refused"}
    5836:    result = {"out": {"done": ["merge"], "push_failed": "rejected", "deploy": deploy}}
    5840:    assert "make deploy 002" in stopped["reason"], stopped
    5841:    assert "rejected" in stopped["way_on"] and "sdlc.py deployed 002" in stopped["way_on"]
    5846:    """463 R9: a deploy owing several steps is stopped on with each named, in order, in the reason
    5847:    and the way on, before `sdlc.py deployed` and the landing again."""
    5849:    deploy = {"state": "owed", "steps": steps, "command": steps[0], "exit": 77}
    5850:    result = {"out": {"done": ["merge"], "deploy": deploy}}
    5854:        "002-bb landed, but its deploy is owed: ./setup.sh 2; ./admin.sh 2; ./mark-done.sh"
    5858:        f"then sdlc.py deployed 002; then {factory.landing.RERUN}"
    5863:def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    5864:    result = {"out": {"done": ["merge", "deploy"], "deploy": {"state": "done"}}}
    5867:    assert out["deploys"] == [{"change": "002-bb", "state": "done"}]

### Call 23

Command:
    grep -n 'deploy' tests/test_autopilot.py | cut -c1-220 | head -60; cat .sdlc/deprecations.toml | head -60
Exit: 0
Output:
    3528:    are done, its reason naming the deploy, and no train begins after it."""
    3541:                "stopped": {"next": "close", "change": name, "reason": "deploy owed"},
    3542:                "deploys": [{"change": name, "state": "owed", "command": "./admin.sh"}],
    3549:    assert "deploy" in out["reason"] and "./admin.sh" in out["reason"], out
    3587:    right after `by=autopilot`, or after the deploy's clause when there is one; unset or off, it is
    3609:    both = asked(cleanup + "close_cleanup_runs = true\nland_deploy = 'make deploy {id}'\n")
    3619:    said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
    3622:         "commands": [{"key": "commands.land_deploy", "base": "unset",
    3623:                       "lands": '"make deploy {id}"'}]},
    # The plugin's shims: code kept working for something older, and the version that removes each.
    # `release.deprecations` names this file; `/sdlc:release` refuses to cut a version that would still
    # carry one, and `/sdlc:status` lists those due. A path kept for good is not a shim and has no
    # entry here: the no-manifest drift, and whatever reads what history holds, which never migrates.
    # A RETIRED_KEYS entry is a shim, its drift note removed with the rest.
    #
    # [[shim]]
    # name = "old-flag"                       # unique
    # remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
    # where = "scripts/sdlc.py load_config"   # where the shim is
    # test = "tests/test_sdlc.py::test_old_flag_still_reads"   # optional: the test that goes with it

### Call 24

Command:
    grep -n '"version"' .claude-plugin/plugin.json; git log --all --oneline -S'[[shim]]' -- .sdlc/deprecations.toml | head -5; grep -rn 'deprecations.toml' tests/*.py | head; grep -n 'def .*shim\|remove_in' scripts/sdlc.py | head -20
Exit: 0
Output:
    d5c39b00 Remove the work-folder-move and process-guide-split shims
    98c445a4 Build 032: keep the plugin's process guide in the plugin, and only a host's answers in .sdlc/
    4d171072 Steps 1-2: the register is inbox.md, every entry has an id, and migrate-inbox goes
    tests/test_config_resolution.py:331:        "deprecations": ".sdlc/deprecations.toml",
    tests/test_deprecations.py:86:    (root / ".sdlc" / "deprecations.toml").write_text(text, encoding="utf-8")
    tests/test_deprecations.py:122:    assert reg == {"path": ".sdlc/deprecations.toml", "exists": False, "shims": [], "problems": []}
    tests/test_deprecations.py:133:    assert sdlc.CONFIG_KEYS["release"]["deprecations"] == ".sdlc/deprecations.toml"
    tests/test_deprecations.py:347:    (root / ".sdlc" / "deprecations.toml").write_bytes(b"\xff\xfe[[shim]]\n")
    8490:SHIM_KEYS = ("name", "remove_in", "where", "test", "unit")
    8498:    a problem naming it, and is left out of `shims`. `remove_in` must be a quoted X.Y.Z, so TOML
    8526:                wrong.append(f"{k} must be a " + ("quoted X.Y.Z" if k == "remove_in" else "string"))
    8527:        if isinstance(entry.get("remove_in"), str) and not SEMVER_RE.match(entry["remove_in"]):
    8528:            wrong.append(f"remove_in {entry['remove_in']!r} isn't X.Y.Z")
    8546:def shims_due(shims: list[dict], current: str | None, nxt: str | None) -> tuple[list, list]:
    8547:    """(overdue, due): the shims a version already released still carries, `remove_in` at or
    8549:    overdue = [s for s in shims if current and not _older(current, s["remove_in"])]
    8550:    due = [s for s in shims if s not in overdue and nxt and not _older(nxt, s["remove_in"])]
    8779:def _unit_plan(out: dict, changes: list[dict], rel: dict, shims: list[dict]) -> None:
    9066:    # Against the version this release cuts, so a --version past a shim's remove_in is caught too.
    13985:                print(f"    ⚠  shim {s['name']}{state}: remove in {s['remove_in']} ({s['where']})")

### Call 25

Command:
    git show 7ba33d9e -- .sdlc/deprecations.toml | tail -15; git show 27765856 --stat | head; git tag --sort=-creatordate | head -5; sed -n 8546,8560p scripts/sdlc.py
Exit: 0
Output:
    v2.0.0
    v1.15.0
    v1.14.1
    v1.14.0
    v1.13.0
    def shims_due(shims: list[dict], current: str | None, nxt: str | None) -> tuple[list, list]:
        """(overdue, due): the shims a version already released still carries, `remove_in` at or
        below `current`, and those the next release, `nxt`, would carry."""
        overdue = [s for s in shims if current and not _older(current, s["remove_in"])]
        due = [s for s in shims if s not in overdue and nxt and not _older(nxt, s["remove_in"])]
        return overdue, due


    def next_version(version: str, impacts: list[str]) -> tuple[str | None, str | None]:
        """(the part bumped, the new version) for these impacts; (None, None) when none counts. Below
        1.0.0 a `major` is released as `minor`: 1.0.0 is its own decision, made with `--version`."""
        counted = [i for i in impacts if i in BUMPS]
        if not counted:
            return None, None
        part = max(counted, key=BUMPS.index)

### Call 26

Command:
    grep -n 'land_deploy\|deploy' docs/REFERENCE.md | head -30; sed -n 145,185p docs/REFERENCE.md
Exit: 0
Output:
      any other line after it isn't one, and a marker with nothing after its colon is a failure;
    - any other exit, a timeout or a command that can't start is `failed`, with its exit and its last
      line. A host whose exit means "the rest is yours" prints its steps as `SDLC-OWED:` lines before
      it exits, and its deploy then reads as owed, never failed.

    Either way the change has landed and close exits 0. Close never retries a deploy, a rerun of close
    included: a deploy has effects outside the repo. A refused push never runs the deploy: it is
    `owed`, its command the deploy itself, and `why` says the push was refused.

    Close keeps each deploy that isn't done in `sdlc-deploy.json` in the git common dir, state like the
    caches, in no checkout. It writes `pending` with the `Close` commit, under the same lock, so a close
    that stops before its deploy still leaves it seen, and runs the deploy only while that entry is
    `pending`. A `done` deploy leaves no entry; an `owed` or `failed` one keeps its `steps` (owed, in
    order; `command` is the first), its `line` (failed), the `deploy_command` close ran, its `exit`,
    and the tail of what it printed: the last 20 non-empty lines of stdout and of stderr, kept apart,
    each cut to 300 characters. So what ran can be shown after the session that ran it is gone. An
    entry written before steps were kept reads with its `command` as its one step. While any entry is
    there for another change, in any state, close refuses the next change (and `--check` says so),
    naming what to run, then `sdlc.py deployed <NNN>`: the person's word that the deploy is done,
    which removes the entry and runs nothing. `status` and the board show each entry under Needs you

### Call 27

Command:
    sed -n 185,195p docs/REFERENCE.md; sed -n 1012,1024p docs/REFERENCE.md; sed -n 1098,1104p docs/REFERENCE.md; sed -n 70,82p skills/close/SKILL.md; sed -n 115,122p skills/close/SKILL.md; sed -n 176,192p skills/close/SKILL.md; sed -n 340,350p plugins/factory/skills/land/SKILL.md; sed -n 118,130p plugins/factory/skills/autopilot/SKILL.md; sed -n 198,212p plugins/factory/README.md; sed -n 58p docs/FEATURES.md
Exit: 0
Output:
    `, each landed change's cleanup (<command>) run from the main checkout as its close's last step`
    after the deploy's clause, or after `by=autopilot` with no deploy: ask it as printed too.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
      base commit with the same changes in the same order (its build record says `build: reused from
      land-<n>`, and the loop's output says so), and stops only where you're needed (any other ejection, a train stop, a red
      build, checks changed since your yes that the script's read-only list and the approver haven't
      both cleared, a refused push, a deploy owed or failed, a command or agent that fails), naming
      why and the way on. When the base branch names `[commands] land_deploy`, each change's
      `sdlc.py close` runs its deploy after its close (the factory runs none of its own), every
      change carries a `deploy` signal so the batch never passes itself, and the question names the
      command. A deploy that is owed (its last lines `SDLC-OWED: <command>`, one a step) or failed
      stops the train with that change landed, never an ejection or an undo: run each step the stop
      names, in order, then `sdlc.py
      deployed <NNN>`, then `/sdlc-factory:land` again. Autopilot ends its run there. With the base
      branch's `close_cleanup_runs` true, the question and what it shows name the cleanup each close
      runs as its last step too (`Cleanup after its close:`), beside the deploy and never a signal.
      Since a close reads what it runs from the config an earlier change in the batch already landed,
      a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`, `close_cleanup`,
    - **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried: done, owed (its last lines `SDLC-OWE

### Call 28

Command:
    sed -n 290,372p tests/test_train.py; sed -n 600,620p tests/test_train.py; sed -n 5800,5870p tests/test_train.py
Exit: 0
Output:
        steps = ["./setup.sh 2", "./admin.sh 2", "./mark-done.sh"]
        deploy = {"state": "owed", "steps": steps, "command": steps[0], "exit": 77}
        result = {"out": {"done": ["merge"], "deploy": deploy}}
        code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
        stopped = out["stopped"]
        assert code == 1 and stopped["reason"] == (
            "002-bb landed, but its deploy is owed: ./setup.sh 2; ./admin.sh 2; ./mark-done.sh"
        ), stopped
        assert stopped["way_on"] == (
            "run ./setup.sh 2; then run ./admin.sh 2; then run ./mark-done.sh; "
            f"then sdlc.py deployed 002; then {factory.landing.RERUN}"
        ), stopped


    @pytest.mark.portable
    def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
        result = {"out": {"done": ["merge", "deploy"], "deploy": {"state": "done"}}}
        code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
        assert code == 0 and out["done"] is True, out
        assert out["deploys"] == [{"change": "002-bb", "state": "done"}]

### Call 29

Command:
    grep -n 'taskkill' tests/*.py | head; grep -n 'def _checked_now' -A8 scripts/sdlc.py; sed -n 75,104p scripts/closing.py; grep -n 'def _run_cards' -A25 tests/test_board.py | head -40; grep -n 'owed-hint\|deploy-steps' scripts/board.html
Exit: 0
Output:
    5310-        "const input = JSON.parse(require('fs').readFileSync(0, 'utf8'));",
    5311-        f"process.stdout.write(JSON.stringify({call}));",
    5312-    ])  # fmt: skip
    5313-    out = subprocess.run(
    5314-        ["node", "-e", program], input=json.dumps(given), capture_output=True,
    5315-        encoding="utf-8", check=True,
    5316-    )  # fmt: skip
    5317-    return json.loads(out.stdout)
    5318-
    5319-
    5320-CARD = {
    5321-    "change": "008-reopen-drafts", "id": "008", "slug": "reopen-drafts",
    5322-    "title": "008 — Reopen drafts", "tier": 1, "stage": "build", "column": "building",
    5323-    "mode": "factory", "artifacts": ["intent.md"], "unfilled": [], "open_questions": 0,
    5324-    "undone": [], "checks": 0, "accept": None, "behind": None, "touched_ago": 60, "problems": [],
    469:.card .owed-hint { font-size: 12px; color: var(--muted); margin-top: 6px; overflow-wrap: anywhere; }
    473:.deploy-view .deploy-steps { margin: 0; padding-left: 1.6em; }
    474:.deploy-view .deploy-steps li { margin: 0 0 4px; }
    1146:    d.state === "failed" ? h("div", { class: "owed-hint" }, OWED_HINT) : null);
    1178:      h("ol", { class: "deploy-steps" }, steps.map((s) => h("li", {}, copyable(s)))));

### Call 30

Command:
    sed -n 584,635p tests/test_host_cases.py
Exit: 0
Output:
            def kill(self):
                pass

        def run(argv, *a, **kw):
            killed.append(list(argv))
            return sdlc.subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(sdlc.os, "name", "nt")
        monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
        monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
        monkeypatch.setattr(sdlc.subprocess, "run", run)
        report = sdlc._host_scope(tmp_path, tmp_path, "abc123", "./cases scope {base} {checkout}")
        monkeypatch.undo()
        assert "timed out" in report["unread"], report
        flag = getattr(sdlc.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)
        assert started[0].get("creationflags") == flag and not started[0].get("start_new_session")
        assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]]
        assert waits == [sdlc.CASE_SCOPE_TIMEOUT, sdlc.CASE_KILL_GRACE]
        # A pipe a reader thread holds would block its close until the holder exits: never closed.
        assert closed == []

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_deploy.py")
    t = p.read_text()
    start = t.index("def _owed(code: int, *steps: str) -> dict:")
    end = t.index("def test_an_owed_deploy_lands_and_keeps_its_command")
    new = '''def _stopped(code: int | None, line: str, stdout=(), stderr=()) -> dict:
        tail = {"stdout": list(stdout), "stderr": list(stderr)}
        return {"state": "stopped", "exit": code, "line": line, "tail": tail}


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("code", "stdout", "stderr", "want"),
        [
            (0, "SDLC-OWED: ./admin.sh 7\\n", "", {"state": "done"}),
            (0, "ran\\nSDLC-OWED: ./a\\r\\nSDLC-OWED: ./b\\r\\n", "", {"state": "done"}),
            (0, "", "", {"state": "done"}),
            (3, "ran\\nSDLC-OWED: ./admin.sh 7\\n\\n\\n", "",
             _stopped(3, "SDLC-OWED: ./admin.sh 7", ["ran", "SDLC-OWED: ./admin.sh 7"])),
            (77, "SDLC-OWED:   \\n", "", _stopped(77, "SDLC-OWED:", ["SDLC-OWED:"])),
            (77, '{"run": "./admin.sh 7"}\\n', "", _stopped(77, '{"run": "./admin.sh 7"}',
                                                          ['{"run": "./admin.sh 7"}'])),
            (2, "out\\n", "first\\nlast \\n\\n", _stopped(2, "last", ["out"], ["first", "last"])),
            (2, "out only\\n", "", _stopped(2, "out only", ["out only"])),
            (1, "", "", _stopped(1, "no output")),
            (1, "", "x" * 400, _stopped(1, "x" * 300, [], ["x" * 300])),
        ],
    )  # fmt: skip
    def test_the_marker_is_only_a_line(code, stdout, stderr, want) -> None:
        """488 R2: exit 0 is done and any other exit stopped, whatever the output says; an
        `SDLC-OWED:` line is kept in the tail exactly as printed, never parsed or dropped; `line` is
        stderr's last non-empty line, else stdout's, cut to 300; no outcome holds `steps`."""
        got = sdlc.closing._stopped(code, stdout, stderr)
        assert got == want, got
        assert "steps" not in got


    @pytest.mark.portable
    def test_the_tail_is_kept_and_bounded() -> None:
        """463 R4, 488 R2: each stream's last `DEPLOY_TAIL` (20) non-empty lines, in order, trailing
        whitespace dropped, each cut to `DEPLOY_LINE` (300), the streams kept apart."""
        out = "".join(f"{i:04d}o{'x' * 395}  \\n\\n" for i in range(1000))
        err = "".join(f"{i:04d}e{'y' * 395}\\n" for i in range(1000))
        got = sdlc.closing._stopped(4, out, err)
        assert got["state"] == "stopped" and got["exit"] == 4
        tail = got["tail"]
        assert tail["stderr"] == [f"{i:04d}e{'y' * 295}" for i in range(980, 1000)]
        assert tail["stdout"] == [f"{i:04d}o{'x' * 295}" for i in range(980, 1000)]
        assert sdlc.closing.DEPLOY_TAIL == 20 and sdlc.closing.DEPLOY_LINE == 300


    '''
    t = t[:start] + new + t[end:]

    # the hung test and the cannot-start test
    start = t.index("def test_a_hung_deploy_times_out_and_the_close_stands")
    end = t.index("def test_a_refused_push_never_runs_the_deploy")
    new = '''@pytest.mark.skipif(not hasattr(os, "killpg"), reason="a process group is POSIX's")
    def test_a_hung_deploy_and_what_it_started_are_ended(tmp_path, capsys, monkeypatch) -> None:
        """488 R3: past `DEPLOY_TIMEOUT` the deploy's whole group is killed, a process it started in
        the background included, never its `sh` alone; it is stopped with no exit, `timed out after
        <N>s`, and what it printed before the kill."""
        pid = tmp_path / "pid"
        body = f'sleep 30 &\\necho $! > "{pid}"\\necho migrating the drafts\\nsleep 30\\n'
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
        started = int(pid.read_text(encoding="utf-8"))
        end = time.monotonic() + 10
        while time.monotonic() < end and _alive(started):
            time.sleep(0.05)
        assert not _alive(started), "the deploy's background process outlived the timeout"


    def _alive(pid: int) -> bool:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        # A zombie is gone but for its reaping, which its parent, now init, does.
        ps = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True)
        return bool(ps.stdout.strip()) and not ps.stdout.strip().startswith("Z")


    @pytest.mark.portable
    @pytest.mark.parametrize("name", ["posix", "nt"])
    def test_the_deploy_starts_in_a_group_of_its_own(tmp_path, monkeypatch, name) -> None:
        """488 R3: the deploy is started with `_own_group()`'s arguments, and a timeout ends its
        group: `killpg` on POSIX, `taskkill /T /F` on Windows."""
        started: list[dict] = []
        killed: list[list[str]] = []
        groups: list[int] = []

        class Proc:
            pid = 4321
            returncode = None
            stdout = stderr = None

            def __init__(self, argv, **kw):
                started.append(kw)
                self.calls = 0

            def communicate(self, timeout=None):
                self.calls += 1
                if self.calls == 1:
                    raise sdlc.subprocess.TimeoutExpired("sh", timeout)
                return "said before the kill\\n", ""

            def kill(self):
                pass

        def run(argv, *a, **kw):
            killed.append(list(argv))
            return sdlc.subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(sdlc.os, "name", name)
        monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
        monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
        monkeypatch.setattr(sdlc.subprocess, "run", run)
        if name == "posix":
            monkeypatch.setattr(sdlc.os, "killpg", lambda pid, sig: groups.append(pid), raising=False)
        want = sdlc._own_group()
        got = sdlc.closing._run_deploy(tmp_path, "./deploy.sh 1")
        monkeypatch.undo()
        assert [{k: kw.get(k) for k in want} for kw in started] == [want], started
        assert got == {
            "state": "stopped", "exit": None, "line": f"timed out after {sdlc.closing.DEPLOY_TIMEOUT}s",
            "tail": {"stdout": ["said before the kill"], "stderr": []},
        }  # fmt: skip
        if name == "nt":
            assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]]
        else:
            assert groups == [4321] and killed == []


    '''
    t = t[:start] + new + t[end:]
    t = t.replace("import json\nimport subprocess\n", "import json\nimport os\nimport subprocess\nimport time\n", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_deploy.py -k "marker_is_only or tail_is_kept or hung_deploy_and or group_of_its_own" 2>&1 | tail -15
Exit: 75
Output:
    488-deploy-reports-facts-only: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 32

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "marker_is_only or tail_is_kept or hung_deploy_and or group_of_its_own" 2>&1 | tail -15
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 22ms
    ..                                                                       [100%]
    2 passed, 34 deselected in 26.33s

### Call 33

Command:
    grep -c '_stopped\|test_the_marker_is_only_a_line' tests/test_deploy.py; git status --short
Exit: 0
Output:
    0
    ?? .sdlc/work/488-deploy-reports-facts-only/

### Call 34

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "marker_is_only or tail_is_kept or hung_deploy_and or group_of_its_own" 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[0-SDLC-OWED: ./admin.sh 7\n--want0]
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[0-ran\nSDLC-OWED: ./a\r\nSDLC-OWED: ./b\r\n--want1]
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[0---want2] - Attr...
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[3-ran\nSDLC-OWED: ./admin.sh 7\n\n\n--want3]
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[77-SDLC-OWED:   \n--want4]
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[77-{"run": "./admin.sh 7"}\n--want5]
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[2-out\n-first\nlast \n\n-want6]
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[2-out only\n--want7]
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[1---want8] - Attr...
    FAILED tests/test_deploy.py::test_the_marker_is_only_a_line[1--xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
    FAILED tests/test_deploy.py::test_the_tail_is_kept_and_bounded - AttributeErr...
    FAILED tests/test_deploy.py::test_a_hung_deploy_and_what_it_started_are_ended
    FAILED tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own[posix]
    FAILED tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own[nt]
    14 failed, 17 deselected in 3.24s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "marker_is_only or tail_is_kept or hung_deploy_and or group_of_its_own" 2>&1 | tail -15
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 17 deselected in 23.38s

### Call 36

Command:
    grep -n 'def test_a_refused_push_never_runs_the_deploy' -A30 tests/test_deploy.py | head -60
Exit: 75
Output:
    488-deploy-reports-facts-only: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 37

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "runs_once_from_main or only_deploying_or_stopped or refused_push or cannot_start_is_stopped or held_for_the_deploys_life or rerun" 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -25
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/tests/test_deploy.py:509: AssertionError
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...erun_with_no_deploying1/repo/.claude/worktrees/001-thing. Run /sdlc:close 001 from the main che
    <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/tests/test_deploy.py:509: AssertionError
    FAILED tests/test_deploy.py::test_runs_once_from_main_after_the_push_and_before_the_cleanup
    FAILED tests/test_deploy.py::test_the_record_holds_only_deploying_or_stopped[-0-None-stdout0]
    FAILED tests/test_deploy.py::test_the_record_holds_only_deploying_or_stopped[echo it broke >&2\nexit 3\n-3-it broke-stdout1]
    FAILED tests/test_deploy.py::test_the_record_holds_only_deploying_or_stopped[echo '{"run": "./admin.sh 7"}'\nexit 77\n-77-{"run": "./admin.sh 7"}-stdout2]
    FAILED tests/test_deploy.py::test_the_record_holds_only_deploying_or_stopped[echo "SDLC-OWED: ./admin.sh $1"\n-0-None-stdout3]
    FAILED tests/test_deploy.py::test_the_record_holds_only_deploying_or_stopped[echo "SDLC-OWED: ./admin.sh $1"\nexit 3\n-3-SDLC-OWED: ./admin.sh 001-stdout4]
    FAILED tests/test_deploy.py::test_a_refused_push_never_runs_the_deploy - asse...
    FAILED tests/test_deploy.py::test_a_deploy_that_cannot_start_is_stopped_with_why[cannot start]
    FAILED tests/test_deploy.py::test_a_deploy_that_cannot_start_is_stopped_with_why[config unreadable]
    FAILED tests/test_deploy.py::test_a_deploy_that_cannot_start_is_stopped_with_why[record unwritable]
    FAILED tests/test_deploy.py::test_the_lock_is_held_for_the_deploys_life - Ass...
    FAILED tests/test_deploy.py::test_a_rerun_after_a_stop_before_the_deploy_runs_it_once
    FAILED tests/test_deploy.py::test_a_rerun_never_runs_a_started_deploy - Asser...
    FAILED tests/test_deploy.py::test_a_rerun_beside_a_running_deploy_runs_nothing
    FAILED tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing[None]
    FAILED tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing[entry1]
    16 failed, 25 deselected in 47.86s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "runs_once_from_main or only_deploying_or_stopped or refused_push or cannot_start_is_stopped or held_for_the_deploys_life or rerun" 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -25
Exit: 0
Output:
    16 passed, 25 deselected in 11.33s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_deploy.py")
    t = p.read_text()
    old_drop = '_owe(root, "009-other", {"state": "owed", "command": "./admin.sh 9", "at": "t"})\n    tree, branch = _opened(root, "thing")'
    assert old_drop in t
    t = t.replace(old_drop, '_owe(root, "009-other", {**STOPPED, "at": "t"})\n    tree, branch = _opened(root, "thing")')
    start = t.index("@pytest.mark.parametrize(\n    (\"entry\", \"said\"),")
    t = t[:start] + open("/tmp/488-tail.py").read()
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 8, in <module>
    FileNotFoundError: [Errno 2] No such file or directory: '/tmp/488-tail.py'
    ok

### Call 40

Command:
    python3 /tmp/488-build/splice.py 2>&1 || true
Exit: 0
Output:
    python3: can't open file '/tmp/488-build/splice.py': [Errno 2] No such file or directory

### Call 41

Command:
    python3 /tmp/488-build/splice.py tests/test_deploy.py /tmp/488-build/tail.py
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/488-build/splice.py", line 17, in <module>
        p.write_text(t, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 42

Command:
    python3 /tmp/488-build/splice.py tests/test_deploy.py /tmp/488-build/tail.py
Exit: 0
Output:
    spliced

### Call 43

Command:
    uv run --group dev pytest -q tests/test_deploy.py -k "each_deploy_line or deploys_of_tries or from_before_reads or refuses_while or merge_checks_again or deployed_ or dropped_change" 2>&1 | grep -E 'passed|failed|FAILED' | tail -25
Exit: 0
Output:
            `deploying`, started at its `at`, and `owed` or `failed` → `stopped`, its command from
                "failed": {"state": "failed", "exit": 4, "line": "it broke", "tail": tail,
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry0-True-009-other's deploy is running since 04:41 UTC: make deploy 9]
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry1-False-009-other's close stopped before its deploy finished: rerun /sdlc:close 009]
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry2-False-009-other's deploy stopped (exit 77): {"run": "./admin.sh 9"}; once you've done what it says, sdlc.py deployed 009]
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry3-False-009-other's deploy stopped (timed out): timed out after 1800s; once you've done what it says, sdlc.py deployed 009]
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry4-False-009-other's deploy stopped (never ran: the push was refused); once you've done what it says, sdlc.py deployed 009]
    FAILED tests/test_deploy.py::test_each_deploy_line_says_only_what_happened[entry5-False-009-other's deploy stopped (its close ended before recording how the deploy ended); once you've done what it says, sdlc.py deployed 009]
    FAILED tests/test_deploy.py::test_deploys_of_tries_the_lock_and_never_makes_one
    FAILED tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped
    FAILED tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[running]
    FAILED tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[crashed]
    FAILED tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[stopped]
    FAILED tests/test_deploy.py::test_the_merge_checks_again_under_the_lock - Ass...
    FAILED tests/test_deploy.py::test_deployed_refuses_a_running_deploy - Asserti...
    13 failed, 2 passed, 32 deselected in 2.08s

### Call 44

Command:
    grep -n '"the person.s word that a landed change.s owed or failed deploy' -A3 scripts/sdlc.py
Exit: 0
Output:
    4932:    "the person's word that a landed change's owed or failed deploy is done: remove its entry "
    4933-    "from the deploy record, so the next close goes ahead; runs nothing",
    4934-    arg("id", help="the change, e.g. 023"),
    4935-)

### Call 45

Command:
    uv run --group dev pytest -q tests/test_deploy.py 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -25
Exit: 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>... 009-other's close stopped before its deploy finished: rerun /sdlc:close 009; no other change c
    <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/tests/test_deploy.py:704: AssertionError
    FAILED tests/test_deploy.py::test_the_merge_checks_again_under_the_lock - Ass...
    1 failed, 46 passed in 18.40s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_deploy.py 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -25
Exit: 0
Output:
    47 passed in 17.51s

### Call 47

Command:
    grep -n 'def _status\|def _common\|def _repo' -A14 tests/test_status.py | head -70
Exit: 0
Output:
    83:def _common(root: Path) -> dict[str, bytes]:
    84-    common = root / ".git"
    85-    return {p.name: p.read_bytes() for p in common.iterdir() if p.name.startswith("sdlc")}
    86-
    87-
    88:def _status(root: Path, capsys, monkeypatch, *flags: str) -> str:
    89-    monkeypatch.chdir(root)
    90-    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status", *flags])
    91-    capsys.readouterr()
    92-    sdlc.main()
    93-    return capsys.readouterr().out
    94-
    95-
    96-def test_status_lists_the_open_instructions(tmp_path, capsys, monkeypatch) -> None:
    97-    """R8: *Your instructions* lists each open line with its id, words, names, condition and
    98-    pointers, after Next up and before the gate queue; a line closed by `--close` or by landing
    99-    is absent; and status writes nothing to the git common dir."""
    100-    root = _repo(tmp_path)
    101-    before = _common(root)
    102-    out = _status(root, capsys, monkeypatch)

### Call 48

Command:
    python3 /tmp/488-build/splice_status.py tests/test_status.py /tmp/488-build/status_tail.py
Exit: 0
Output:
    spliced

### Call 49

Command:
    uv run --group dev pytest -q tests/test_status.py -k "deploy" 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -10
Exit: 0
Output:
    E       AssertionError: ['■ Landing: 0']
    <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/tests/test_status.py:182: AssertionError
    E       AssertionError: ['■ Needs you: 3', "  ⧗ 290-open-two's close stopped before its deploy finished: rerun /sdlc:close 290", '  ⧗ 291-open...292-open-four's deploy stopped (never ran: the push was refused); once you've done what it says
    <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/tests/test_status.py:203: AssertionError
    FAILED tests/test_status.py::test_a_running_deploy_is_landing_not_needs_you
    FAILED tests/test_status.py::test_a_stopped_deploy_shows_its_last_lines - Ass...
    2 failed, 1 passed, 2 deselected in 2.81s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_status.py 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -10
Exit: 0
Output:
    E       IndexError: list index out of range
    <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/tests/test_status.py:207: IndexError
    FAILED tests/test_status.py::test_a_stopped_deploy_shows_its_last_lines - Ind...
    1 failed, 4 passed in 1.65s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_status.py 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -10
Exit: 0
Output:
    5 passed in 1.53s

### Call 52

Command:
    python3 /tmp/488-build/splice_board.py tests/test_board.py /tmp/488-build/board_tests.py
Exit: 0
Output:
    spliced

### Call 53

Command:
    uv run --group dev pytest -q tests/test_board.py -k "deploy or needs_you_and_stalled_lead" 2>&1 | grep -E 'passed|failed|FAILED|skipped' | tail -12
Exit: 0
Output:
    FAILED tests/test_board.py::test_needs_you_and_stalled_lead_at_every_width - ...
    FAILED tests/test_board.py::test_the_state_and_page_carry_each_open_deploy - ...
    FAILED tests/test_board.py::test_a_running_deploy_card_is_in_landing[running-landing-deploy \xb7 deploying]
    FAILED tests/test_board.py::test_a_running_deploy_card_is_in_landing[crashed-needs-you-deploy \xb7 close stopped]
    FAILED tests/test_board.py::test_a_running_deploy_card_is_in_landing[stopped-needs-you-deploy \xb7 stopped]
    FAILED tests/test_board.py::test_a_running_deploy_card_is_in_landing[never-needs-you-deploy \xb7 stopped]
    FAILED tests/test_board.py::test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on
    7 failed, 1 passed, 619 deselected in 2.70s

### Call 54

Command:
    grep -n 'deploy-failed' scripts/board.html
Exit: 75
Output:
    488-deploy-reports-facts-only: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 55

Command:
    uv run --group dev pytest -q tests/test_board.py -k "deploy or needs_you_and_stalled_lead" 2>&1 | grep -E 'passed|failed|FAILED|skipped|Error' | tail -12
Exit: 0
Output:
    8 passed, 619 deselected in 1.39s

### Call 56

Command:
    grep -n '^RERUN' plugins/factory/scripts/landing.py; sed -n 3471,3560p tests/test_autopilot.py
Exit: 0
Output:
                    "stopped": {"next": "close", "change": name, "reason": "deploy owed"},
                    "deploys": [{"change": name, "state": "owed", "command": "./admin.sh"}],
                }
            return real_reply(argv, cwd)

        steps.reply = reply
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        assert "deploy" in out["reason"] and "./admin.sh" in out["reason"], out
        runs = [i for i, (_, a) in enumerate(steps.log) if a[:2] == ["train", "--run"]]
        assert len(runs) == 1, steps.log
        after = [a for _, a in steps.log[runs[0] + 1 :]]
        assert not any(a[:2] == ["train", "--begin"] for a in after), after


    def test_autopilot_never_answers_a_before_build_step(tmp_path, capsys, monkeypatch) -> None:
        """448 R17: a blocking line filed for a before-build step is the person's: `autopilot_answer()`
        gives `AUTOPILOT_PERSON`, `answer --by autopilot` refuses it and writes nothing, and the loop
        holds the change."""
        line = (

### Call 57

Command:
    python3 /tmp/488-build/splice_factory.py tests/test_train.py tests/test_autopilot.py /tmp/488-build/train_tests.py
Exit: 0
Output:
    spliced

### Call 58

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "deploy" 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -14
Exit: 0
Output:
            """448 R14: a train stopped on a landed change's owed or failed deploy is a `deploy_stop`
    E       KeyError: 'deploy_stop'
    tests/test_autopilot.py:3510: KeyError
    E       AssertionError: {'state': 'ended', 'reason': 'no candidate is left within the bounds', 'summary': '.sdlc/reports/autopilot/20261220T052730Z/summary.md', 'id': '20261220T052730Z', ...}
    tests/test_autopilot.py:3556: AssertionError
    FAILED tests/test_train.py::test_train_run_stops_after_a_close_whose_deploy_stopped[deploy0-002-bb landed, but its deploy stopped (exit 77): {"run": "./admin.sh 2"}]
    FAILED tests/test_train.py::test_train_run_stops_after_a_close_whose_deploy_stopped[deploy1-002-bb landed, but its deploy stopped (timed out): timed out after 1800s]
    FAILED tests/test_train.py::test_train_run_stops_after_a_close_whose_deploy_stopped[deploy2-002-bb landed, but its deploy stopped (never ran: didn't run: no such shell)]
    FAILED tests/test_train.py::test_train_run_stops_after_a_close_whose_deploy_stopped[deploy3-002-bb landed, but its deploy stopped (exit 4): it broke]
    FAILED tests/test_train.py::test_a_refused_push_and_a_stopped_deploy_are_both_named
    FAILED tests/test_autopilot.py::test_the_preview_question_names_the_deploy - ...
    FAILED tests/test_autopilot.py::test_land_batch_reads_a_deploy_stop - KeyErro...
    FAILED tests/test_autopilot.py::test_a_deploy_stop_ends_the_run_and_begins_no_train_after
    8 failed, 2 passed, 443 deselected in 2.59s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "deploy or quotes_the_preview" 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -14
Exit: 75
Output:
    488-deploy-reports-facts-only: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 60

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -k "deploy or quotes_the_preview" 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -14
Exit: 75
Output:
    488-deploy-reports-facts-only: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 61

Command:
    grep -nE "deploy[^.]*\b(owed|pending)\b|\b(owed|pending)\b[^.]*deploy" docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    docs/REFERENCE.md:1111:Stalled 1`, holding owed deploys, then Needs you cards, then Stalled cards, and only that heading,
    skills/close/SKILL.md:79:change's deploy is pending, owed or failed, close refuses, naming that change and `sdlc.py
    skills/close/SKILL.md:181:`owed`, say the change has landed and the person's steps are owed: show each of `deploy.steps`, in
    plugins/factory/skills/land/SKILL.md:178:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as
    plugins/factory/skills/land/SKILL.md:344:deploy owed or failed (the change has landed, and `sdlc.py close` ran its deploy once and never

### Call 62

Command:
    grep -rn "first owed or failed\|owed or failed\|owed\b" plugins/factory/scripts/*.py scripts/*.py | grep -v '^scripts/sdlc.py:4[78]' | cut -c1-220; grep -rn "first owed or failed" tests/*.py | cut -c1-200
Exit: 0
Output:
    scripts/factory_records.py:538:    """The owed record in `folder`, read by `read_owed()`; None without one that reads. Never
    scripts/factory_records.py:541:        return read_owed((folder / OWED).read_text(encoding="utf-8", errors="replace"))
    scripts/retro.py:590:def _followed(rows: list[dict]) -> dict:
    scripts/retro.py:628:    return _followed(rows)
    scripts/retro.py:670:    return _followed(rows)
    scripts/retro.py:736:    return _followed(rows)
    scripts/retro.py:1556:        followed = any(m is not None and abs(m) >= MIX_MOVE and (m > 0) == (pooled > 0)
    scripts/retro.py:1567:            "mix": (not followed) if compared else None,
    scripts/retro.py:2686:    """The *By way of building* table: one row a figure, one column a way, each figure followed
    scripts/retro.py:3555:    """The rating and the line in the person's answer (190 R4): a leading 1 to 4, not followed by
    scripts/retro.py:4050:    `x["section"]`, and through a parameter a section is handed to, followed from call to call.
    scripts/retro.py:4057:    site, followed the same way; `branch` for every other read, a function reached only by being
    scripts/retro.py:7002:    allowed = {
    scripts/retro.py:7007:        allowed.add(cfg["docs"]["product"])
    scripts/retro.py:7043:    stray = [p for p in changed if p not in allowed and p != report_at]
    scripts/retro.py:7046:            f"only {' and '.join(sorted(allowed))} may be uncommitted; also changed: "
    scripts/retro.py:7050:        refusals.append(f"nothing to record: {' and '.join(sorted(allowed))} are unchanged")
    tests/test_autopilot.py:3617:    assert "the run ending at the first owed or failed" + clause in both, both
    tests/test_land.py:7109:        "in order, stopping at the first owed or failed"
    tests/test_land.py:7312:    assert "stopping at the first owed or failed" + clause in out["question"], out["question"]

### Call 63

Command:
    grep -c 'stopping at the first owed or failed' plugins/factory/skills/land/SKILL.md && sed -n 338,350p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    1
    `cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    mend, acceptance checks failing as stacked; `refusal`: a landing command's own), a train `stop`
    (the base branch moved past `land.moves`, the first change at fault twice in a row, a worktree
    gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
    the yes, and the read-only list or the approver didn't clear it: the reason says which), a
    `commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    deploy owed or failed (the change has landed, and `sdlc.py close` ran its deploy once and never
    runs it again: report the stop's `reason` and `way_on` as they are, each owed step
    (`deploy.steps`) in the order the stop gives them or the failure's line, then `sdlc.py deployed
    <NNN>` for the person to run, then `/sdlc-factory:land` again; the JSON's `deploys` lists each
    close's deploy state), a
    command that refuses or an agent session that fails, a cancel, or the same step named twice with
    nothing changed.

### Call 64

Command:
    python3 - plugins/factory/skills/land/SKILL.md <<'EOF'
    import sys
    p = sys.argv[1]
    t = open(p, encoding="utf-8").read()
    old = "stopping at the first owed or failed"
    assert t.count(old) == 1
    t = t.replace(old, "stopping at the first deploy that stops")
    open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("ok")
    EOF
Exit: 0
Output:
    ok

### Call 65

Command:
    grep -n 'owed or failed\|SDLC-OWED\|pending' AGENTS.md README.md docs/FEATURES.md plugins/factory/README.md | grep -i 'deploy\|OWED' 
Exit: 0
Output:
    AGENTS.md:402:close whose deploy is owed or failed (`_deploy_stop()`): a batch lands as a train

### Call 66

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py tests/test_land.py -k "deploy or quotes_the_preview or cleanup" 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -14
Exit: 0
Output:
    14 passed, 734 deselected in 32.95s

### Call 67

Command:
    uv run --quiet --script scripts/sdlc.py accept 488
Exit: 0
Output:
          "command": "! grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills && test \"$(grep -c '^\\[\\[shim\\]\\]' .sdlc/deprecations.toml)\" -ge
          "exit": 0,
          "passed": true,
          "seconds": 0.3,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs say two states",
          "command": "! grep -n 'SDLC-OWED' AGENTS.md README.md docs/FEATURES.md plugins/factory/README.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/autopilot/SKILL.md && ! grep -n 'land_deploy' -A3 scrip
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 68

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_git_reads.py tests/test_modules.py tests/test_windows.py tests/test_feature_map.py tests/test_skills.py tests/test_deprecations.py tests/test_nothing_local.py tests/test_defaults.py 2>&1 | grep -E 'passed|failed|FAILED|Error' | tail -14
Exit: 0
Output:
    1232 passed in 50.61s

### Call 69

Command:
    uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py && uv run --group dev ruff format --check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py
Exit: 1
Output:
    557 |         (DEPLOYING, False,
    558 |          "009-other's close stopped before its deploy finished: rerun /sdlc:close 009"),
    559 |         (STOPPED, False, f'009-other\'s deploy stopped (exit 77): {{"run": "./admin.sh 9"}}; {WAY}'),
        |                                                                                                     ^
    560 |         ({**STOPPED, "exit": None, "line": "timed out after 1800s"}, False,
    561 |          f"009-other's deploy stopped (timed out): timed out after 1800s; {WAY}"),
        |

    E501 Line too long (101 > 100)
        --> tests/test_train.py:5866:101
         |
    5864 | def test_a_ran_false_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    5865 |     """488 R13: a close that ran no deploy (`ran: false`, no state) is no deploy stop."""
    5866 |     deploy = {"command": "make deploy 002", "ran": False, "why": "its record holds no deploy to run"}
         |                                                                                                     ^
    5867 |     result = {"out": {"done": ["merge"], "deploy": deploy}}
    5868 |     code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
         |

    Found 3 errors.

### Call 70

Command:
    uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py && uv run --group dev ruff format --check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_autopilot.py:3548:29
         |
    3547 |                 "stopped": {"next": "close", "change": name, "reason": "deploy stopped"},
         -                 "deploys": [{"change": name, "state": "stopped", "exit": 3,
         -                              "command": "make deploy", "line": "./admin.sh"}],
    3548 +                 "deploys": [
    3549 +                     {
    3550 +                         "change": name,
    3551 +                         "state": "stopped",
    3552 +                         "exit": 3,
    3553 +                         "command": "make deploy",
    3554 +                         "line": "./admin.sh",
    3555 +                     }
    3556 +                 ],
    3557 |             }
         |

    1 file would be reformatted, 10 files already formatted

### Call 71

Command:
    uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py && uv run --group dev ruff format --check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py
Exit: 0
Output:
    All checks passed!
    11 files already formatted

### Call 72

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit tests/test_deploy.py tests/test_autopilot.py::test_a_deploy_stop_ends_the_run_and_begins_no_train_after tests/test_train.py::test_a_ran_false_deploy_never_stops_the_train 2>&1 | grep -E 'passed|failed|FAILED|Error|skipped' | tail -10
Exit: 0
Output:
    50 passed in 22.91s

### Call 73

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 488 2>&1 | tail -30
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 74

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 488 > /tmp/488-build/check.log 2>&1; echo "exit $?"; grep -E '^[0-9]+ passed|failed|error' /tmp/488-build/check.log | head
Exit: 0
Output:
    exit 0
    7378 passed, 69 skipped in 413.64s (0:06:53)

### Call 75

Command:
    ls templates/ && cat templates/notes.md 2>/dev/null | head -20
Exit: 75
Output:
    488-deploy-reports-facts-only: the machine's slots stayed short for 302s, so the command didn't run

### Call 76

Command:
    uv run --group dev pytest -q -m portable tests/test_deploy.py
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed, 28 deselected in 30.63s

### Call 77

Command:
    uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py
Exit: 0
Output:
    ....................................................                     [100%]
    52 passed in 67.13s (0:01:07)

### Call 78

Command:
    uv run --group dev pytest -q tests/test_board.py -k "deploy or needs_you_and_stalled_lead"
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 619 deselected in 1.30s

### Call 79

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py tests/test_land.py -k "deploy or quotes_the_preview or cleanup"
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 734 deselected in 5.12s

### Call 80

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 4.87s

### Call 81

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 488
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/488-deploy-reports-facts-only/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 82

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/autopilot/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_deploy.py
     M tests/test_land.py
     M tests/test_status.py
     M tests/test_train.py
    ?? .sdlc/work/488-deploy-reports-facts-only/
    78020df2 Close 484-landing-reuses-a-green-build-gate

