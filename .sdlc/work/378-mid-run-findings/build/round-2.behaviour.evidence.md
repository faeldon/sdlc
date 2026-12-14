# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4c656fc0-f6f8-440f-8a77-b1526888cae8
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings/.sdlc/work/378-mid-run-findings; ls -R . ; cat intent.md spec.md
Exit: 0
Output:
    ## Alternatives rejected

    - **An inbox file the script moves into the ledger between sessions.** With parallel reviewers there is no "between": moving the inbox when one session ends changes `decisions.md` under another that is still running, and that is the same st
    - **The guard accepting any change that only appends `(person, direction)` lines.** An agent can append that line with `Edit` as easily as the skill can. It would turn the forgery the guard exists to stop into a direction the builder obeys.
    - **Vouching `decisions.md`'s whole text after each `tell`.** This would launder an agent's edit made before the `tell`, since `tell` reads and re-vouches whatever stands. The `from` → `sha256` chain anchored at the session's own `before` d
    - **A finding as a `- DECISION: [finding]` tag.** `RAISED_RE`'s readers, `reraise_of()` and the answer machinery all assume a decision asks for an answer. A line of its own keeps every one of them unchanged.
    - **A finding that stops the run, or names `decide`.** The intent's constraint is that only blocking decisions stop.
    - **An amendment that also rewrites a requirement.** That is an edit of what was approved, not an addition to it, and it has no record shape that `move`'s pattern covers. Left as a blocking decision, then a restart.
    - **The supervisor amending on its own reading of a direction.** The constraint says never.
    - **A board card change to show findings.** Not needed: the need text already reaches the card.

    ## Verification

    - `./check.sh`: ruff, the format check and pytest all pass, and `claude plugin validate --strict` is clean.
    - `uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_sdlc.py tests/test_board.py tests/test_factory_docs.py tes
    - `uv run --quiet --script scripts/sdlc.py accept NNN`: the `checks.md` sections for R17 and R18 pass.
    - The person's checks, each a paid run:
      - A real `/sdlc-factory:build` of a small Tier 2 change, with a direction given while a review round is running. Healthy: no stop, no `runs/edited.md`, and the builder's next step reports the direction.
      - A builder or reviewer writes a `- FINDING:` line. Healthy: the supervisor reports it at once, the card moves to Needs you, and `tell --to D<n>` clears it.
      - An `add a requirement:` answer. Healthy: `amend` adds one numbered line, and the next review names it.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; git log --oneline | head -12; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/decide/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/prompts/direct.txt
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_edits.py
     M tests/test_factory_loop.py
     M tests/test_feature_map.py
     M tests/test_machine.py
     M tests/test_retro.py
     M tests/test_sdlc.py
    ?? .sdlc/work/378-mid-run-findings/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings/.sdlc/work/378-mid-run-findings; cat checks.md decisions.md build/round-2.gate.md build/round-2.md reviews/round-1/behaviour.md
Exit: 0
Output:
    - **Records ledger:** it holds the two person's-write rows, each with `from` and `sha256`.

    **checks.md, read and not run.**

    - *Docs name directions, findings and the amendment:* I expect exit 0. The diffs of the factory README, `docs/REFERENCE.md` and `AGENTS.md` carry each phrase it looks for, some across line breaks, which its `tr -s` folds.
    - *REFERENCE drops the redundant version clause:* I expect exit 0. The "which no finding covers" clause is gone from the diff, and the line now reads "a `claude` older than 2.1.346, or one a session's …".

    **Gate.** `build/round-1.gate.md` records PASS with `Scope: round`. I didn't rerun it or the whole suite. I ran only the named tests below.

    **Not run.** The person's three live checks are paid runs: a direction given during a review round, a live `- FINDING:` report, and a live amendment. Autopilot's two holds and the mid-session guard chain rest on the named tests, not on a li

    **Already recorded.** `notes.md` says a builder could remove a direction written mid-session, restore the session's starting text, and not be stopped. It is filed there as a follow-up outside R3, and I didn't reproduce it.

    ## Evidence

    $ bash /private/tmp/bh378/e2e2.sh

    $ uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py -k "tell or finding or amend or amends or direction_told or told

    $ uv run --group dev pytest -q -n 1 "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait"

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; git diff plugins/factory/scripts/landing.py; grep -n '"open"\|land_signals\|def escalation_lines\|def raised_findings\|def cmd_tell\|def cmd_amend\|def amend_spec\|def person_chain\|def cmd_command_run\|def session_marker' plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3320:            | {"decided": False, "open": True, "answer": None, "superseded_by": None}
    plugins/factory/scripts/factory.py:3346:            | {"decided": False, "open": True, "answer": None, "current": True}
    plugins/factory/scripts/factory.py:3386:            | {"decided": False, "open": True, "answer": None, "current": True}
    plugins/factory/scripts/factory.py:3404:    pending = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]]
    plugins/factory/scripts/factory.py:3405:    assumed = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
    plugins/factory/scripts/factory.py:3536:        if d["open"]
    plugins/factory/scripts/factory.py:3640:    if entry is None or not entry["open"]:
    plugins/factory/scripts/factory.py:4496:def session_marker() -> dict[str, str]:
    plugins/factory/scripts/factory.py:4519:def person_chain(root: Path, folder: Path, before: bytes | None, now: bytes | None) -> bool:
    plugins/factory/scripts/factory.py:6816:def cmd_amend(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:6866:def cmd_tell(root: Path, ident: str, to: str) -> int:
    plugins/factory/scripts/factory.py:6914:        if entry is None or entry["kind"] != "finding" or not entry["open"]:
    plugins/factory/scripts/factory.py:8140:def cmd_command_run(
    plugins/factory/scripts/factory.py:10441:            for a in seed.get("after") or [] if a.get("open")
    plugins/factory/scripts/factory.py:10463:        for a in seed.get("after") or [] if a.get("open") and not a.get("change")
    plugins/factory/scripts/run_state.py:95:        if d["kind"] != "default" or not d["open"]:
    plugins/factory/scripts/run_state.py:121:    if any(d["open"] and d["kind"] in ("blocking", "default") for d in ledger):
    plugins/factory/scripts/run_state.py:195:    out["pending"] = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]]
    plugins/factory/scripts/run_state.py:196:    out["assumed"] = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
    plugins/factory/scripts/run_state.py:201:        if d["kind"] == "finding" and d["open"]

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; grep -n '"open"\|\["open"\]\|\.get("open")' plugins/factory/scripts/*.py scripts/*.py; sed -n 815,900p plugins/factory/scripts/autopilot.py; sed -n 8185,8240p plugins/factory/scripts/factory.py; sed -n 4490,4560p plugins/factory/scripts/factory.py; ls /private/tmp/bh378 2>/dev/null
Exit: 0
Output:
    def watched_texts(folder: Path) -> dict[str, bytes | None]:
        """Each of `WATCHED` as it stands in change `folder`, its bytes, or None when it isn't there."""
        out: dict[str, bytes | None] = {}
        for rel in WATCHED:
            try:
                out[rel] = (folder / rel).read_bytes()
            except OSError:
                out[rel] = None
        return out


    def session_edits(
    e2e.sh
    e2e2.sh
    out2.log
    run.Hlqp8P
    run.TGyCx0
    run.WlteSe

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; git diff docs/REFERENCE.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    +```bash
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
    +```
    +
    +It appends `- [x] R<n> (person, direction): <their words>` to `decisions.md` and removes the
    +words file. It records the write as the person's, so an agent session running meanwhile is never
    +stopped for it. Never `Edit` `decisions.md` for a direction. Say back which change the words are
    +for, the `words` the script reports it wrote, exactly, and that they reach its builder at its next builder step (a rework, a fix, an answer, a mend,
    +or the `direct` step `verdicts` then names). When their words don't name the change and more than
    +one is building, ask which first. Never put the words on a command line, never write words they
     didn't give, and never add your own reading of them. The builder raises a direction that
    -contradicts a numbered requirement as a blocking decision, which comes to the person as any
    -`decide` does. At `stage: test` write none: point them to `/sdlc-factory:decide`, or to a
    -restart's `yes, <words>`.
    +contradicts a numbered requirement as a blocking decision, and at Tier 2 one that asks for what no
    +requirement covers as a blocking decision offering `add a requirement: …`; each comes to the
    +person as any `decide` does. A refusal from `tell` is reported, and nothing is written. At
    +`stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.

     ## Step 4 — Report it ready to land

### Call 7

Command:
    cat /private/tmp/bh378/e2e2.sh; cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; grep -rn 'SIGNAL_KINDS' plugins/factory/scripts scripts tests; grep -n 'autopilot.risk' -A12 docs/REFERENCE.md plugins/factory/README.md | grep -n 'assumed\|escalated\|unreviewed'
Exit: 0
Output:
    fac amend 008
    fac amend 008
    fac verdicts 008
    echo "--- decisions.md"; cat "$F/decisions.md"
    echo "--- spec.md"; cat "$F/spec.md"
    echo "--- ledger"; cat "$R/.git/sdlc-factory-records.jsonl" 2>/dev/null || ls "$R/.git"
    plugins/factory/scripts/landing.py:858:SIGNAL_KINDS = (
    plugins/factory/scripts/landing.py:1071:    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    plugins/factory/scripts/autopilot.py:195:    kinds = {*factory.landing.SIGNAL_KINDS, *RISK_FACTORS}
    plugins/factory/scripts/autopilot.py:196:    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
    tests/test_land.py:4366:    assert "behind" in factory.landing.SIGNAL_KINDS
    tests/test_land.py:6482:    assert factory.landing.SIGNAL_KINDS.index("probe") == (
    tests/test_land.py:6483:        factory.landing.SIGNAL_KINDS.index("cases") + 1
    tests/test_autopilot.py:231:    base = {k: ap.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
    tests/test_autopilot.py:259:    `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
    tests/test_autopilot.py:308:    assert set(kinds) <= set(L.SIGNAL_KINDS)
    tests/test_autopilot.py:309:    assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
    tests/test_autopilot.py:389:    assert "probe" in factory.landing.SIGNAL_KINDS
    4:plugins/factory/README.md-968-escalated = 3
    7:plugins/factory/README.md-971-unreviewed = 2

### Call 8

Command:
    bash /private/tmp/bh378/e2e2.sh
Exit: 0
Output:
      - WHY: asked for
    - [x] D2 (builder round 1, finding): The spec R1 assumes one draft per user; the code allows many. → decided: Seen, one per user is right.
    - [ ] D3 (builder round 1, finding): a backticked one
    --- spec.md
    # 008 — spec

    ## Requirements

    - **R1.** One draft per user, and `test_one` fails on two.
    - **R2.** Old drafts go:
      - `test_old`
    - **R3.** The archive page lists old drafts, and `test_archive` fails without. (added by D1)

    ## Design

    A table.
    --- ledger
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "missing", "sha256": "a5af845db724061414b415e3e5af08feacf70cb7e6b82e832d4469b17503d367"}
    {"change": "008-reopen-drafts", "record": "build/round-1.evidence.md", "sha256": "8f02d30a661eca8c7eaa2d6f96eedcd80b517341239b3494fb06f4c5a3db4322"}
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "887f616a65d589b53c3648eda6d57671a536981a9975d8527ee2cf5032fa6a7f", "sha256": "e42ec01139e070ce1ff4e489705391321c0e986aacaa5619f109cbb41ddd59fc"}

### Call 9

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_machine.py tests/test_retro.py -k "tell or finding or amend or direction_told or told or persons_write or agent_session or agent_session_marker or shell_note or every_signal or autonomy_counts"
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 96 passed in 37.22s

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; sed -n 940,1000p plugins/factory/README.md; grep -n 'signal' plugins/factory/README.md docs/REFERENCE.md | head -60; sed -n 185,215p plugins/factory/scripts/autopilot.py; grep -n 'RISK_WEIGHTS = ' -A8 plugins/factory/scripts/autopilot.py
Exit: none (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that )
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; sed -n 940,1000p plugins/factory/README.md; grep -n 'signal' plugins/factory/README.md docs/REFERENCE.md | head -60; sed -n 185,215p plugins/factory/scripts/autopilot.py; grep -n 'RISK_WEIGHTS = ' -A8 plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        return isinstance(value, int) and not isinstance(value, bool) and value > 0


    def _weights(into: dict, table: dict, name: str, known: set[str]) -> tuple[dict, list[str]]:
        warnings = []
        for key, value in table.items():
            if key in known and isinstance(value, int | float) and not isinstance(value, bool):
                into[key] = value
            else:
                warnings.append(f"autopilot.{name}.{key} isn't a weight autopilot reads")
        return into, warnings
    66:RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "fixed": 2,
    67-                "unreviewed": 2, "issue": 2}  # fmt: skip
    68-RISK_OTHER = 1
    69-RISK_FACTORS = {"pushed": 2.0, "stacked": 1.5}
    70-
    71-
    72-# The highest tier autopilot opens, a bound the person sets: 1 opens only Tier 1 changes.
    73-LEVELS = (1, 2)
    74-

### Call 12

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -n 1 tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait tests/test_machine.py::test_a_held_command_keeps_the_agent_session_marker tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision tests/test_factory_decisions.py::test_an_escalation_never_lists_a_finding_as_its_reason tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_an_open_finding_stops_nothing tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_retro.py::test_autonomy_counts_read_each_ledger_answer_by_its_mark
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 2.47s

### Call 13

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py -k "tell or finding or amend or direction_told or told or persons_write or agent_session or shell_note"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 16.83s

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/378-mid-run-findings; grep -n -A40 'def test_an_open_finding_stops_nothing' tests/test_factory_loop.py; grep -n -A30 'def test_a_held_command_keeps_the_agent_session_marker' tests/test_machine.py
Exit: 0
Output:
    1602-@pytest.mark.parametrize("code", [0, 3])
    1603-def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
    1604-    """R5: `command-run` exits with the command's own exit code."""
    1605-    root = _pool(tmp_path, monkeypatch)
    1606-    assert _command_run(root, f"exit {code}") == code
    1607-
    1608-
    1609-def test_a_signalled_command_exits_128_and_the_signal(tmp_path, monkeypatch) -> None:
    1610-    """R5: a command killed by a signal exits `128 + n`, as a shell reports it."""
    1611-    root = _pool(tmp_path, monkeypatch)
    1612-    assert _command_run(root, "kill -TERM $$") == 128 + 15
    1613-
    1614-
    1615-def test_a_command_is_told_its_share(tmp_path, monkeypatch) -> None:
    1616-    """R5: the command's `SDLC_CPUS` is an agent's share, over any value set, and
    1617-    `SDLC_MACHINE_HELD` its weight, so a `check` it runs counts it."""
    1618-    root = _pool(tmp_path, monkeypatch, 6)
    1619-    monkeypatch.setattr(factory, "usable_cores", lambda: 18)
    1620-    monkeypatch.setenv("SDLC_CPUS", "77")
    1621-    out = tmp_path / "env.txt"

