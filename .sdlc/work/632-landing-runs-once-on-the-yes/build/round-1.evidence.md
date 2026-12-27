# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7e02dc14-d5c6-41ee-8767-3aa80992b39c
Task: build

### Call 1

Command:
    ls .sdlc/work/632-landing-runs-once-on-the-yes/ && cat .sdlc/work/632-landing-runs-once-on-the-yes/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `./check.sh` passes: ruff, format, the full pytest run, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_train.py tests/test_land.py tests/test_skills.py` passes,
      including the new tests named in R1–R9.
    - `checks.md`'s sections *Writes before a WAIT* and *Landing docs* pass through `factory.py accept`.
    - **The person's, a paid run.** Land a batch with skills' cases in scope with
      `/sdlc-factory:land`:
      - You are asked one question, which shows the cases as "to run after your yes" with their cap.
      - Nothing asks before it.
      - After the yes, the cases run behind one harness prompt, then the train begins.
      - A change whose case fails is in `--begin`'s `left_out`, its way on `/sdlc-factory:land <NNN>`,
        and the rest lands.
    - **The person's.** Land a change `land-check` marks `behind`, with acceptance checks:
      - `--begin` names it in `brought_up` and in `accept`.
      - `factory.py accept` runs once.
      - `train --run` reaches `close` without stopping at `commit`.

    ?? .sdlc/work/632-landing-runs-once-on-the-yes/
    750ee5ac File 2026-12-27-21
    a2e883d5 Close 627-sweep-sees-live-sessions
    a1e1dea9 Sweep sees whether a change's agent session is still alive

### Call 2

Command:
    ls .sdlc/work/632-landing-runs-once-on-the-yes/runs; wc -l plugins/factory/skills/land/*.md plugins/factory/scripts/train.py plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_train.py tests/test_land.py tests/test_skills.py; cat plugins/factory/skills/land/cases.md
Exit: 0
Output:
    its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    when it exits, before the next step. When the person declines that prompt, record the decline in
    these words, never theirs, behind its own prompt:
    `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    <NNN> --skip "declined at landing"`. A change already `noted` is shown as it stands: the cases never
    run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    `shown` and question carry each result: under a change's cases, each that failed with its graders
    and where its traces are, each that hit the environment, an inconclusive host run, a host scope
    that didn't read (its cap unknown), and a skip with why; and the question,
    `its failed, inconclusive or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
    `wrong` answers one.

    ## Step 3

    - for a change with skills' cases in scope, or a host's scope `unread`, whose `cases` still
      isn't `noted` (Step 1 runs them;
      this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the
      `Skill evals:` line ship reads (a skipped run says why, and is no stop):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`

### Call 3

Command:
    grep -n "def _train_begin\|def _bring_up_behind\|def _record_left_out\|def _member_entry\|_land_readiness\|def _accept_state\|accept_due\|LAND_SHOWN\|def read_shown\|def write_shown\|def _cases_shown\|def _cases_part\|def _cases_due\|def land_question\|def land_short\|def land_blocks\|SINGLE_LINE_RE\|def shown_changes\|def cmd_cases\|def cmd_land\b\|def cmd_land(" plugins/factory/scripts/*.py | head -80
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1022:def shown_changes(names: list[str], blocks: list[str], record: dict | None) -> str | None:
    plugins/factory/scripts/landing.py:1060:def write_shown(
    plugins/factory/scripts/landing.py:1064:    `LAND_SHOWN_TEXT`, then `LAND_SHOWN`, each written atomically in the git common dir, each
    plugins/factory/scripts/landing.py:1081:        factory._write_atomic(where / LAND_SHOWN_TEXT, text)
    plugins/factory/scripts/landing.py:1082:        factory._write_atomic(where / LAND_SHOWN, json.dumps(new, indent=2, ensure_ascii=False))
    plugins/factory/scripts/landing.py:1084:        return None, f"what the landing showed couldn't be recorded ({LAND_SHOWN}): {e}"
    plugins/factory/scripts/landing.py:1085:    return shown_path(root, where / LAND_SHOWN_TEXT), None
    plugins/factory/scripts/landing.py:1122:def _cases_shown(cases: dict) -> list[str]:
    plugins/factory/scripts/landing.py:1822:def land_question(
    plugins/factory/scripts/landing.py:1999:def land_short(
    plugins/factory/scripts/landing.py:2117:    files in the git common dir, `LAND_SHOWN` and `LAND_SHOWN_TEXT` (`write_shown()`), for a
    plugins/factory/scripts/landing.py:2497:def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    plugins/factory/scripts/landing.py:2871:def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    plugins/factory/scripts/landing.py:2932:def cmd_land(root: Path, ident: str, by: str) -> int:
    plugins/factory/scripts/landing.py:2954:    ready_ = _land_readiness(root, folder, by)
    plugins/factory/scripts/train.py:617:def _train_begin(
    plugins/factory/scripts/train.py:705:def _member_entry(r: dict, findings: list[str]) -> dict:
    plugins/factory/scripts/train.py:727:def _record_left_out(state: dict, left: dict[str, str]) -> list[str]:
    plugins/factory/scripts/train.py:749:def _bring_up_behind(
    plugins/factory/scripts/train.py:1041:            ready_ = factory.landing._land_readiness(tree, folder, by)

### Call 4

Command:
    grep -n '"cases"' plugins/factory/scripts/landing.py | head -40; sed -n 600,830p plugins/factory/scripts/train.py
Exit: 0
Output:
        """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
        on `--by person`, each change in the batch, each part one of `IMPACTS`, one part a change.
        One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""
        if impacts and by != "person":
            return {}, ("train --begin --impact needs --by person: an impact is given in the person's "
                        "yes")  # fmt: skip
        given: dict[str, str] = {}
        for item in impacts:
            ident, _, part = item.partition("=")
            if part not in factory.IMPACTS:
                return {}, f"--impact {item}: {part!r} isn't one of {', '.join(factory.IMPACTS)}"
            at = next((r for r in picked if factory.names_change(r["change"], ident)), None)
            if at is None:
                return {}, f"--impact names {ident}, which isn't in the batch"
            if given.setdefault(at["change"], part) != part:
                return {}, f"--impact gives {at['change']} two impacts: {given[at['change']]}, {part}"
        out = {}
        for name, part in given.items():
            tree = Path(next(r["worktree"] for r in picked if r["change"] == name))
            if factory.landing.read_impact(tree / factory.work_rel(tree) / name) != part:

### Call 5

Command:
    sed -n 12870,12960p plugins/factory/scripts/factory.py; grep -n "def read_cases_note\|^CASES_RE\|def _note_says" plugins/factory/scripts/*.py
Exit: 0
Output:
            num = folder.name.split("-")[0]
            return (
                f"{base} moved {cfg['land']['moves']} times while {folder.name} landed: run "
                f"/sdlc-factory:land again, or /sdlc:close {num} by hand once /sdlc:ship {num} has "
                "brought it up to date"
            )
        tip = _git(root, "rev-parse", f"refs/heads/{base}") or "unknown"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(f"{s}\n" for s in [*seen, tip]), encoding="utf-8", newline="\n")
        return None


    def _moved(folder: Path) -> dict:
        moves = len((folder / LAND_MOVES).read_text(encoding="utf-8").splitlines())
        return {"change": folder.name, "state": "moved", "moves": moves}


    plugins/factory/scripts/factory.py:12310:CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    plugins/factory/scripts/factory.py:12317:def read_cases_note(folder: Path) -> dict | None:
    plugins/factory/scripts/landing.py:2577:def _note_says(folder: Path, line_re: re.Pattern) -> bool:

### Call 6

Command:
    sed -n 12300,12370p plugins/factory/scripts/factory.py; sed -n 690,730p plugins/factory/scripts/landing.py; grep -n "def _case_failures\|def _case_inconclusive" -A25 plugins/factory/scripts/landing.py | head -70
Exit: 0
Stages: 0 0
Output:
    273-def read_impact(folder: Path) -> str | None:
    274-    """The release impact the approver proposed in `decision.md`'s `- IMPACT:` line, `breaking`
    275-    for the `major` one from before 546 says."""
    276-    path = folder / "decision.md"
    277-    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    278-        if m := factory.IMPACT_RE.match(line):
    279-            return factory.run_records.impact_now(m.group(1))
    280-    return None
    281-
    282-
    283-def conflicts_resolved(folder: Path) -> list[str]:
    284-    """Every file the change's `conflicts.md` says `sdlc.py resolve` merged, each once, in order,
    285-    by `run_records.resolved_files()` (515 R7), the file read strictly as UTF-8: the name and
    286-    shape of `sdlc.py`'s own `conflicts_resolved()`, the same file's other reader."""
    287-    record = folder / factory.run_records.CONFLICTS
    288-    return factory.run_records.resolved_files(
    289-        record.read_text(encoding="utf-8") if record.is_file() else ""
    290-    )
    291-
    292-

### Call 7

Command:
    grep -n "def _preflight" -A30 plugins/factory/scripts/landing.py; grep -n "def _checks_now" -A15 plugins/factory/scripts/landing.py; grep -n "_note_line(.*CASES_RE\|CASES_RE" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    2395-    (`own_limit()`); or why they can't be read."""
    2396-    pre, said = _preflight(folder, tree)
    2397-    if pre is None:
    2398-        return [], f"preflight couldn't be read: {said.strip()[-300:]}"
    2399-    part = pre.get("checks") or {}
    2400-    if part.get("problems"):
    2401-        return [], "; ".join(part["problems"])
    2402-    return [{"name": c["name"], "command": c["command"], **own_limit(c)}
    2403-            for c in part.get("checks") or []], None  # fmt: skip
    2404-
    2405-
    2406-# The approver's judgement of a changed `checks.md`, `build/land-<n>.checks.md`: the first line,
    2407-# which the script writes, is the hash of the file it judged; the reply under it opens with its
    plugins/factory/scripts/factory.py:12308:# cases: copies of `sdlc.py`'s `FRESH_RE`, `CASES_RE` and `CASE_CAP["change"]`, pinned by a test.
    plugins/factory/scripts/factory.py:12310:CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    plugins/factory/scripts/factory.py:12325:        m = CASES_RE.match(line.strip())
    plugins/factory/scripts/factory.py:12898:        _note_line(folder, CASES_RE, note)
    plugins/factory/scripts/factory.py:12909:    elif isinstance(found.get("note"), str) and CASES_RE.match(found["note"]):
    plugins/factory/scripts/factory.py:12914:    _note_line(folder, CASES_RE, note)
    plugins/factory/scripts/landing.py:2927:    if at_test and _cases_due(pre) and not _note_says(folder, factory.CASES_RE):

### Call 8

Command:
    grep -n "def accept_build" -A22 plugins/factory/scripts/factory.py; grep -n "def checks_sha" -A10 plugins/factory/scripts/landing.py; grep -n "brought_up\|def test.*behind\|def test.*begin" tests/test_train.py | head -60
Exit: 0
Stages: 0 0
Output:
    12647-def _accept_by() -> str | None:
    2373:def checks_sha(folder: Path) -> str | None:
    2374-    """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
    2375-    person's yes covered, as `train --begin` records it, and what the approver judged."""
    2376-    path = folder / "checks.md"
    2377-    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
    2378-
    2379-
    2380-def own_limit(check: dict) -> dict:
    2381-    """`{"timeout": <seconds>}` for a check, as `sdlc.py` gives it, whose own `Timeout:` line set
    2382-    its limit, else empty (529 R15): the repo's default is no part of a check, so moving it never
    2383-    makes an unchanged one read as edited."""
    1189:def test_train_begin_stores_the_persons_impact(tmp_path, capsys) -> None:
    1211:def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
    1234:def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
    1262:def test_train_begin_and_end_are_logged(tmp_path, capsys) -> None:
    4316:def test_begin_records_each_changes_approved_checks(tmp_path, capsys) -> None:
    4337:def test_train_begin_records_the_findings_its_yes_saw(tmp_path, capsys) -> None:
    6933:def test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet(tmp_path, capsys) -> None:
    8680:def test_a_join_check_reads_a_state_with_no_ready_at_begin(tmp_path) -> None:

### Call 9

Command:
    grep -rn "brought_up\|_bring_up_behind\|far.behind\|far_behind" tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py:2425:def test_a_ref_left_before_a_failed_merge_is_brought_up_to_main(tmp_path, gh, capsys) -> None:
    tests/test_factory_loop.py:167:def test_start_says_how_far_behind_the_base_the_change_is(tmp_path, capsys) -> None:
    tests/test_land.py:5407:def test_a_far_behind_change_signals_behind(tmp_path, capsys) -> None:
    tests/test_land.py:5433:def test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack(tmp_path, capsys):
    tests/test_land.py:5434:    """415: the landing's question names bringing a far-behind change up to date; `train
    tests/test_land.py:5444:    assert "its far-behind changes brought up to date on main before its first stack" in question
    tests/test_land.py:5447:    assert list(out["brought_up"]) == [tree.name], out
    tests/test_land.py:5467:    """`train --begin` over the far-behind `stale` alone, no agent allowed to run, then `land` and
    tests/test_land.py:5487:def test_a_far_behind_change_git_cant_bring_up_stays_in_the_train(
    tests/test_land.py:5490:    """580 R1, R2: a far-behind change whose conflict git can't settle stays in the train: begin
    tests/test_land.py:5503:    assert out["brought_up"] == {} and out["left_out"] == [], out
    tests/test_land.py:5528:def test_a_far_behind_conflict_is_reviewed_again_before_it_closes(
    tests/test_land.py:5603:def test_a_kept_far_behind_change_stops_where_it_was(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:5676:    """422: `train --begin` records a far-behind change's pre-move commit and its undo in the
    tests/test_land.py:5708:    """422: a change an earlier train put back at its landing commit, far behind by the next
    tests/test_land.py:5723:    assert code == 0 and out["brought_up"] == {tree.name: "rebased"}, out
    tests/test_land.py:5735:    """422: a far-behind change moved with its work uncommitted, then committed by `land`, is
    tests/test_land.py:5743:    assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
    tests/test_land.py:5765:    assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
    tests/test_train_lifecycle.py:234:                # Both far behind the base, and the first's move refused: left out, or, a conflict

### Call 10

Command:
    sed -n 1,120p tests/test_train.py; sed -n 4300,4370p tests/test_train.py
Exit: 0
Output:
        )
        _begin(root, capsys, "person")
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        assert state["changes"][found.name]["findings"] == ["D1", "D4"], state["changes"]
        assert state["changes"][plain.name]["findings"] == [], state["changes"]


    @needs_uv
    def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
        """185 R2: a change with checks, stacked over a base that moved: each reading names `accept`
        cleared `as approved`, and the loop runs it itself, to `done`; each landed commit's
        `build/land-accept.md` holds a second attempt, on its stacked commit. One change is stacked,
        and so accepted again, as each of a batch is (339)."""
        root = _repo(tmp_path, check="true")
        trees = [_ready(root, "aa", {"aa.txt": "aa\n"})]
        for tree in trees:
            _checks(tree, ("Its file", f"test -f {tree.name.split('-', 1)[1]}.txt"))
        _move(root, 1)
        fake_claude(tmp_path, monkeypatch)
        _to_the_stack(root, capsys, trees)

### Call 11

Command:
    grep -n "^def _repo\|^def _ready\|^def _checks\|^def _begin\|^def _state_file\|^def _move\|^needs_uv\|^def _accept\b\|^def _accept(" tests/test_train.py; grep -n "def drive_train" -A60 tests/train_driver.py | head -90
Exit: 0
Stages: 0 0
Output:
    99-    that failed). A `commit` runs what the reading
    100-    says comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
    101-    `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
    102-    failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
    103-    every reading, an `eject`'s with what `--eject` printed as `did`."""
    104-    if begin is not None and factory.read_train(root) is None:
    105-        code, out = _run(
    106-            capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by
    107-        )
    108-        assert code == 0 and out["state"] == "begun", out
    109-    readings: list[dict] = []
    110-    for _ in range(limit):
    111-        code, out = _run(capsys, factory.train.cmd_train, root)
    112-        readings.append(out)
    113-        nxt = out.get("next")
    114-        if until is not None and until(out):
    115-            return readings
    116-        if nxt in (None, "done"):
    117-            return readings
    118-        if nxt == "stop":

### Call 12

Command:
    sed -n 820,1040p tests/test_train.py; sed -n 4290,4300p tests/test_train.py; sed -n 118,170p tests/train_driver.py
Exit: 0
Output:
            elif nxt == "build":
                code, done = _run(capsys, factory.cmd_gate, tree, num, True, build=True)
                assert not strict or done["verdict"] == "PASS", done
            elif nxt == "accept":
                code, done = _run(capsys, factory.cmd_accept, tree, num)
                assert not strict or code == 0, done
            elif nxt == "checks":
                n = factory.land_round(folder) or 1
                if checks is not None:
                    reply = checks(folder, n)
                else:
                    reply = "CHECKS: HARMLESS\n\nEach changed command only reads.\n"
                judged = factory.landing.checks_sha(folder)[:16]
                path = factory.land_checks_path(folder, n)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"Judged: {judged}\n\n{reply}", encoding="utf-8")
            elif nxt == "review":
                n = out["verdict"]["round"]
                for role in out["verdict"]["missing"]:
                    if review is not None:

### Call 13

Command:
    grep -n "Skill evals\|cmd_cases\|cases_note\|run_cases\|run-cases" tests/test_train.py | head -20; echo ---; grep -n "Skill evals\|def test.*cases" tests/test_land.py | head -60; echo ---; grep -n "_land_as_run\|cases_before\|test_the_land_skill_runs\|cases.md\|train --begin.*accept\|accept.*--begin" tests/test_skills.py | head -40
Exit: 0
Stages: 0 0
Output:
    3823:    factory._note_line(skipped, factory.CASES_RE, "Skill evals: skipped, declined at landing")
    3831:        "Skill evals: ran, 1 of 2; failed: ship-basic; run: .sdlc/reports/gone",
    3838:def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    3869:def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
    3895:    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1")
    6927:def test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due(
    6990:    factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
    7003:    factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 2; run: ../elsewhere")
    7006:    factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
    ---
    57:def _land_as_run() -> str:
    59:    text stood: `cases.md`'s Step 1 before *With `clear` true* and its Step 3 after the `accept`
    67:    cases = (skill.parent / "cases.md").read_text(encoding="utf-8")
    2659:    text = " ".join((ROOT / "skills" / "ship" / "cases.md").read_text(encoding="utf-8").split())
    2665:def test_land_runs_the_cases_before_its_question() -> None:
    2669:    land = _land_as_run()
    2726:    step3 = _land_as_run().split("## Step 3")[1].split("## Step 4")[0]
    2731:    assert flat.index("factory.py accept <NNN>") < flat.index("train --begin")
    2750:    land = _land_as_run()
    3493:    land = _land_as_run()

### Call 14

Command:
    sed -n 50,90p tests/test_skills.py; sed -n 2655,2770p tests/test_skills.py; sed -n 3485,3510p tests/test_skills.py
Exit: 0
Output:
        build = _skill_text(BY_ID["sdlc-factory:build"])
        assert "--task reask --role" in build
        land = _land_as_run()
        resuming = land.split("### Resuming", 1)[1].split("\n## ", 1)[0]
        assert "--task land-reask --role" in resuming, resuming
        autopilot = (ROOT / "plugins" / "factory" / "scripts" / "autopilot.py").read_text("utf-8")
        assert "reask" not in autopilot


    # The writing commands of the other skills autopilot's rules must never reach.
    OTHER_WRITES = ("land", "train", "accept", "cases", "answer", "write-spec", "ship", "close",
                    "run-cases")  # fmt: skip


    def test_autopilot_grants_no_other_skills_writes() -> None:
        """216 R7: autopilot's `allowed-tools` holds a rule for each `factory.py` command it runs and
        no other: none matches a writing command another skill runs behind its own WAIT."""
        rules = _bash_rules(BY_ID["sdlc-factory:autopilot"])
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        assert all(r.startswith(prefix) for r in rules), rules

### Call 15

Command:
    grep -rn "A paid run\|skills' cases run as shown\|Skills' cases (at most\|Skills' cases (" tests/ plugins/ docs/ README.md AGENTS.md evals/ 2>/dev/null | grep -v "^plugins/factory/scripts/landing.py:9" | head -30
Exit: 0
Stages: 0 0 0
Output:
    tests/test_short_questions.py:292:    ("reask", ["A paid run", "the code reviewer and the builder", "round 1's reply"]),
    tests/test_land.py:1575:        "acceptance checks run as shown, and again as stacked, its skills' cases run as shown (at "
    tests/test_land.py:1601:    assert "its skills' cases run as shown (at most $5)," in cases_only
    tests/test_land.py:1606:        assert ("its skills' cases run as shown (at most $5), its failed or skipped skills' cases "
    tests/test_land.py:1828:        "  Skills' cases (at most $5): ship-basic, ship-risky\n"
    tests/test_land.py:1884:        "  Skills' cases (at most $5): ship-basic\n"
    tests/test_land.py:6943:    assert "Skills' cases (at most $2): reopen-drafts" in batch["shown"]
    tests/test_land.py:6948:    assert "Skills' cases (cap unknown: scope unread): " in batch["shown"]
    tests/test_land.py:6961:    assert "its skills' cases run as shown (at most $5)" in asked
    tests/test_land.py:7020:    assert "Skills' cases (at most $5)" in shown
    tests/test_land.py:8556:        "  Skills' cases (at most $5): one, two",
    tests/test_land.py:8564:        (None, "Skills' cases (at most $5): one, two"),
    plugins/factory/agents/spec-writer.md:52:  suite: the process doc's *Acceptance*. A paid run, a deploy, a manual pass, or "review checks it" is never a
    plugins/factory/scripts/landing.py:1882:        parts.append(f"its skills' cases run as shown (at most ${_usd(ceiling)}{unknown})")
    plugins/factory/scripts/landing.py:2032:        eye.append(f"A paid run: the skills' cases run, at most ${_usd(ceiling)}{unknown}.")
    plugins/factory/scripts/factory.py:2560:            f"A paid run: {_listed(reask_roles(reask))} asked afresh for round {reask['round']}'s "
    plugins/factory/skills/land/SKILL.md:193:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as

### Call 16

Command:
    sed -n 1555,1620p tests/test_land.py; sed -n 1800,1900p tests/test_land.py; sed -n 6925,7025p tests/test_land.py
Exit: 0
Output:
        assert outside["inconclusive"] is False
        factory._note_line(folder, factory.CASES_RE, f"Skill evals: ran, 1 of 2; run: {rel}")
        (root / rel / "scope.json").write_text(json.dumps({"scope": "change"}), encoding="utf-8")
        plain = factory.landing._cases_part(root, folder, {"scope": ["a"], "cap_usd": 2})
        assert plain["inconclusive"] is False
        assert "approved as shown" not in factory.landing.land_question(
            [_entry("001-a", cases=plain)], "main"
        )


    def test_an_unread_scope_is_shown_before_the_yes() -> None:
        """313: the person reads why a host's scope didn't read under the change's cases."""
        cases = {"scope": [], "cap_usd": 5, "unread": "exit 1", "failed": [], "environment": [],
                 "skipped": None, "run": None}  # fmt: skip
        shown = factory.landing.land_shown([_entry("001-a", cases=cases)])
        assert "Skills' cases (at most $5)" in shown
        assert "  - scope unread: exit 1" in shown


    # ---------------------------------------------------------------- a kept change at landing (311)

### Call 17

Command:
    grep -rn "brought up to date on\|left out of the train:" tests/*.py | head -20; grep -n '"commit"' plugins/factory/scripts/train.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:5662:    assert said.startswith("left out of the train: couldn't be brought up to date on main"), said
    tests/test_sdlc.py:3087:    said = "left out of the train: it broke in a, b: bring it up to date; then land 001"
    tests/test_sdlc.py:3089:    worded = "landing stopped at begin: left out of the train: it broke in a; b: bring it up to "
    372:        if stacked and factory.landing._is_ancestor(root, stacked, g["commit"])
    1047:            return done("commit", name, before=ready_["before"], by=by)
    1051:            return done("commit", name, before=[], by=mine.get("by") or state["by"])
    1673:            if g["change"] != name or g["commit"] != stacked:
    1683:        if regate and not any(g["change"] == name and g["commit"] == mine.get("stacked")
    1781:        b["verdict"] == "PASS" and factory.landing._is_ancestor(main, stacked, b["commit"])
    1785:    mine = [b for b in builds if b["commit"] == stacked]
    1794:                           "attempt": found["attempt"], "build": found["commit"][:16]}  # fmt: skip
    1876:            return {"round": k, "attempt": i, "commit": commit, "command": command}
    2036:        if g["change"] == name and g["commit"] == stacked and g.get("scope") != "bisect"
    2213:    seen = {(b["change"], b["commit"], b["attempt"]) for b in builds}
    2231:                "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
    2241:    seen = {(g["change"], g["commit"], g["attempt"]) for g in state["gates"]}
    2261:                "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
    3254:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    3264:    "commit": (("land", "{change}", "--by", "{by}"),),
    3464:    if nxt == "commit" and reading.get("before"):

### Call 18

Command:
    sed -n 5640,5670p tests/test_land.py; sed -n 225,250p tests/test_train_lifecycle.py; sed -n 3455,3480p plugins/factory/scripts/train.py
Exit: 0
Output:
                    f"{why}: {name}'s acceptance checks run again on it as stacked, behind your prompt",
                    f"factory.py accept {num}, then {RERUN}",
                )
        if nxt == "commit" and reading.get("before"):
            firsts = reading["before"]
            return stop(
                f"{name} needs {' and '.join(firsts)} run before its commit, behind your prompt",
                ", ".join(f"factory.py {b} {num}" for b in firsts) + f", then {RERUN}",
            )
        if nxt == "resolve" and not reading.get("files"):
            return stop(
                f"a rebase is under way in {name}'s worktree with no conflicted file",
                f"run git status in its worktree, then {RERUN}",
            )
        if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
            # Checks that only ran out of time may pass a second run, which is the person's to choose:
            # one can be a paid build (529 R12). A passing one is read as any other, and lands it.
            again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
            return stop(
                reading.get("reason") or f"the train names a fault in {name}",

### Call 19

Command:
    grep -n "def _with_parts" -A30 tests/test_land.py; grep -n '"behind"' plugins/factory/scripts/factory.py | head -5; sed -n 3860,3905p tests/test_land.py
Exit: 0
Output:
        refused("factory.py accept 001")
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
        (tree / "README.md").write_text("checked's one, again\ntwo\nthree\n", encoding="utf-8")
        refused("factory.py accept 001")
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0

        _with_cases(monkeypatch, ["ship-basic"])
        refused("factory.py cases 001")
        factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(tree, "log", "-1", "--format=%B")
        assert "Sdlc-Landed: by=person" in body
        shown = _git(tree, "show", "--name-only", "--format=")
        assert f".sdlc/work/{tree.name}/build/land-accept.md" in shown, "the record lands with it"


    OPEN_FINDING = (
        "# Findings\n\n## F1. [important] [correctness] A wrong count\n\nEvidence: a.py:1\n"

### Call 20

Command:
    grep -n "def _with_cases" -A22 tests/test_land.py; grep -n "_with_cases\|_cases_part\|asking=True" tests/test_train.py | head
Exit: 0
Stages: 1 0
Output:
    807-    real = factory._sdlc
    808-
    809-    def fake(args: list[str], cwd: Path, **kw):
    810-        code, data, out = real(args, cwd, **kw)
    811-        if args[0] == "preflight" and data is not None:
    812-            data["cases"] = {"available": True, "scope": scope}
    813-        return code, data, out
    814-
    815-    monkeypatch.setattr(factory, "_sdlc", fake)
    816-
    817-
    818-@needs_uv
    819-def test_a_change_with_acceptance_checks_or_undone_items_is_in_the_batch_behind_the_persons_yes(
    820-    tmp_path, capsys
    821-) -> None:
    822-    """103 R1: checks, undone notes and assumed decisions are signals, never an exclusion: the
    823-    change is in the batch, and the batch is never clear."""
    824-    root = _repo(tmp_path)
    825-    tree = _ready(root, "checked", "checked's one")
    826-    folder = _folder(tree)

### Call 21

Command:
    grep -n "asking=True" tests/*.py | head -5; grep -n "AGENT_SESSION_ENV" tests/conftest.py tests/test_land.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:8335:    return _run(capsys, factory.landing.cmd_land_check, root, idents or [], asking=True)
    tests/conftest.py:268:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/test_land.py:2255:    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's round (456 R10)
    tests/test_land.py:8411:    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    tests/test_land.py:8577:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_land.py:8579:    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out

### Call 22

Command:
    sed -n 1752,1766p plugins/factory/scripts/landing.py; grep -n "def ejecting" -A25 plugins/factory/scripts/train.py | head -40
Exit: 0
Stages: 0 0
Output:
    892-
    893-    def asking(why: str, name: str, failure: str | None, red: dict | None = None) -> int:
    894-        """The marshal called on change `name` (596): the step `marshal`, its reply read at the
    895-        next reading."""
    896-        call = _ask_marshal(state, trees, why, name, failure, red)
    897-        reply = factory.run_records.marshal_path(call["k"]).as_posix()
    898-        return done("marshal", name, why=why, call=call["k"], failure=failure, reply=reply)
    899-
    900-    def patching(name: str, need: dict, failure: str | None = None, upper: str | None = None,
    901-                 rerun: bool = False) -> int:  # fmt: skip
    902-        """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
    903-        loop halts the train for the person first (R11, R12); then, past those halts, the marshal
    904-        asked first on a loop or a change that already had a round in this train (596 R8 (a),
    905-        (b)), once for `failure`, but on a rerun after a pair (614 R9). With `upper`, the change
    906-        above it the same `FAULT` proved, both rounds open at once (614 R3) unless `pair_open()`
    907-        says otherwise, and then `name`'s alone, as ever."""
    908-        tree = trees[name]
    909-        folder = tree / factory.work_rel(tree) / name
    910-        if why := _patch_halt(tree, folder, state, need, trees):
    911-            return ejecting(name, why, "patch")

### Call 23

Command:
    tail -30 tests/test_train.py; grep -n "^def _commit_failed\|^def fresh_branch" plugins/factory/scripts/factory.py; sed -n 340,345p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if gone == names[0]:
                after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                    until=lambda r: r["next"] == "patch-end")  # fmt: skip
                assert after[-1]["change"] == names[2], after[-1]
                kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
                gated = factory.patch_path(_folder(trees[2]), 1, "gate").exists()
                assert kept["paired_below"] == names[0] and not gated, "its gate stays at the tip"
                after = after[:-1]
            after += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
            assert after[-1]["next"] == "done", after[-1]
            assert gone not in after[-1]["landed"], after[-1]
        assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"
    12385:def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
    12613:def _commit_failed(root: Path, folder: Path) -> bool:
        "ui": {
            "serve": None, "url": "http://127.0.0.1:{port}", "pages": ["/"], "paths": [],
            "shoot": None, "widths": [[1280, 800], [390, 844]], "timeout": 60, "fixture": None,
        },
        # Autopilot's table (216), read from the base branch alone by `autopilot.autopilot_config()`.
        "autopilot": {},

### Call 24

Command:
    cat >> tests/test_train.py <<'EOF'


    # ------------------------------------------------- the landing runs once on the yes (632)


    FAILED_NOTE = "Skill evals: ran, 0 of 1; failed: reopen-drafts; run: .sdlc/reports/cases-1"


    def _behind_one(root: Path) -> None:
        """The base branch's `[land] behind` at 1, so a change one commit behind is far behind."""
        (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 1\n", "utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "land.behind = 1")


    def _cases_for(monkeypatch, *slugs: str) -> None:
        """`sdlc.py` as it is, but for `preflight`'s cases part, which says the diff of each change
        named by its slug reaches a skill's case: a scratch repo has none."""
        real = factory._sdlc

        def fake(args: list[str], cwd: Path, **kw):
            code, data, out = real(args, cwd, **kw)
            if args[0] == "preflight" and data is not None and args[1].endswith(slugs):
                data["cases"] = {"available": True, "scope": ["reopen-drafts"]}
            return code, data, out

        monkeypatch.setattr(factory, "_sdlc", fake)


    def _asked(root: Path, capsys) -> dict:
        """The land skill's Step 2 `land-check --asking` over every ready change."""
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
        assert code == 0 and not out.get("refusals"), out
        return out


    def _begun(root: Path, capsys, *trees: Path) -> tuple[int, dict]:
        return _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by="person")


    def _shown_record(root: Path) -> Path:
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) / factory.landing.LAND_SHOWN


    @needs_uv
    @pytest.mark.parametrize("when", ["after", "before", "passing", "skipped", "unrecorded"])
    def test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed(
        tmp_path, capsys, monkeypatch, when
    ) -> None:
        """632 R6: a far-behind change whose skills' cases failed after `land-check --asking` (or
        were skipped by `cases --skip`, or failed with no record of the question at all) is left out
        by `--begin` before anything moves, its HEAD where it was, with the result and its way on,
        `/sdlc-factory:land <NNN>`, recorded as a refusal; one whose failure the question showed, or
        whose run passed, stays live and is brought up to date."""
        root = _repo(tmp_path)
        _behind_one(root)
        cased = _ready(root, "aa", {"aa.txt": "aa\n"})
        plain = _ready(root, "bb", {"bb.txt": "bb\n"})
        _cases_for(monkeypatch, "-aa")
        folder = _folder(cased)
        if when == "before":
            factory._note_line(folder, factory.CASES_RE, FAILED_NOTE)
        if when != "unrecorded":
            _asked(root, capsys)
        _move(root, 1)
        if when in ("after", "unrecorded"):
            factory._note_line(folder, factory.CASES_RE, FAILED_NOTE)
        elif when == "passing":
            factory._note_line(folder, factory.CASES_RE, "Skill evals: ran, 1 of 1")
        elif when == "skipped":
            code, out = _run(capsys, factory.cmd_cases, cased, "001", "declined at landing")
            assert code == 0, out
        assert not _shown_record(root).exists() or when != "unrecorded"
        head = _git(cased, "rev-parse", "HEAD")
        code, out = _begun(root, capsys, cased, plain)
        assert code == 0 and out["state"] == "begun", out
        if when in ("before", "passing"):
            assert sorted(out["brought_up"]) == sorted([cased.name, plain.name]), out
            assert out["left_out"] == [], out
            return
        assert [o["change"] for o in out["left_out"]] == [cased.name], out
        reason = out["left_out"][0]["reason"]
        result = "skipped: declined at landing" if when == "skipped" else "failed: reopen-drafts"
        assert result in reason and "/sdlc-factory:land 001" in reason, reason
        assert list(out["brought_up"]) == [plain.name], "the rest is brought up and lands"
        assert _git(cased, "rev-parse", "HEAD") == head, "never moved, though behind"
        state = factory.read_train(root)
        assert state["changes"][cased.name].get("moved") is None, state["changes"][cased.name]
        assert state["changes"][cased.name]["ejected"] == reason
        stop = factory.run_records.read_land_stop(folder)
        said = stop["problems"][0]
        assert said.startswith("left out of the train: its skills' cases"), said
        assert said.endswith("/sdlc-factory:land 001 shows the result and asks"), said
        assert "/sdlc:ship" not in said, "the bring-up's way on is not this one's"
        rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
        assert [json.loads(r)["cause"] for r in rows] == ["refusal"]


    @needs_uv
    def test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """632 R6: when every change is left out over its cases, no train begins, nothing moves, and
        the refusal names each change with its way on."""
        root = _repo(tmp_path)
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
        _cases_for(monkeypatch, "-aa", "-bb")
        _asked(root, capsys)
        for tree in trees:
            factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
        code, out = _begun(root, capsys, *trees)
        assert code == 1 and factory.read_train(root) is None, out
        for tree, said in zip(trees, out["refusals"], strict=True):
            num = tree.name.split("-")[0]
            assert said.startswith(f"{tree.name}: its skills' cases failed: reopen-drafts"), said
            assert said.endswith(f"/sdlc-factory:land {num} shows the result and asks"), said


    @needs_uv
    def test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """632 R6: only a result under the change's cases counts: a note left from a run before its
        diff stopped reaching a case, which no question shows, never leaves it out."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
        code, out = _begun(root, capsys, tree)
        assert code == 0 and out["state"] == "begun" and not out.get("left_out"), out


    @needs_uv
    def test_a_cases_failure_after_begin_is_ejected_never_committed(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """632 R7: cases the skill ran only after `--begin`, failing, are a refusal at the commit
        step: the reading ejects the change with the result and `/sdlc-factory:land <NNN>`, never
        naming `commit`, and `land` itself refuses it."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        _cases_for(monkeypatch, "-aa")
        _asked(root, capsys)
        code, out = _begun(root, capsys, tree)
        assert code == 0 and out["state"] == "begun", out
        factory._note_line(_folder(tree), factory.CASES_RE, FAILED_NOTE)
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert reading["next"] != "commit", reading
        assert (reading["next"], reading["cause"]) == ("eject", "refusal"), reading
        assert "failed: reopen-drafts" in reading["reason"], reading
        assert "/sdlc-factory:land 001" in reading["reason"], reading
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "failed: reopen-drafts" in out["refusals"][0], out
        assert _git(tree, "log", "-1", "--format=%s") != "", "nothing committed"
        assert "stage: test" in (_folder(tree) / "intent.md").read_text(encoding="utf-8")


    def _checked_behind(root: Path) -> Path:
        """A ready change editing README.md's first line, with a check reading it, whose checks
        passed (`factory.py accept`), then the base edits README.md's last line: one commit behind
        at `[land] behind = 1`, so `--begin` brings it up and the build its `PASS` named is gone."""
        _behind_one(root)
        tree = _ready(root, "aa", {"README.md": "mine\ntwo\nthree\n"})
        _checks(tree, ("It reads", "grep -q mine README.md"))
        return tree


    def _passed(capsys, tree: Path) -> None:
        code, out = _run(capsys, factory.cmd_accept, tree, tree.name.split("-")[0])
        assert code == 0 and out.get("verdict", "PASS") == "PASS", out
        assert factory.landing._accept_state(tree, _folder(tree)) == "PASS"


    def _main_edits_readme(root: Path, line: str = "three, said main") -> None:
        (root / "README.md").write_text(f"one\ntwo\n{line}\n", encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "main edits README")


    @needs_uv
    def test_begin_names_the_checks_still_to_run_after_the_bring_up(tmp_path, capsys) -> None:
        """632 R3: `--begin`'s `accept` lists each live change with checks, no landing commit, and no
        `PASS` on its tree once brought up: a far-behind one whose checks passed before is listed;
        one not behind whose checks passed is not; one with no passing attempt is."""
        root = _repo(tmp_path)
        moved = _checked_behind(root)
        _passed(capsys, moved)
        _main_edits_readme(root)
        still = _ready(root, "bb", {"bb.txt": "bb\n"})
        _checks(still, ("Its file", "test -f bb.txt"))
        _passed(capsys, still)
        never = _ready(root, "cc", {"cc.txt": "cc\n"})
        _checks(never, ("Its file", "test -f cc.txt"))
        plain = _ready(root, "dd", {"dd.txt": "dd\n"})
        code, out = _begun(root, capsys, moved, still, never, plain)
        assert code == 0 and list(out["brought_up"]) == [moved.name], out
        assert out["accept"] == [moved.name, never.name], out


    @needs_uv
    def test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """632 R3: a far-behind change git can't bring up keeps its earlier `PASS`, never moved, and
        isn't listed; a change left out isn't either, whatever its checks."""
        root = _repo(tmp_path)
        kept = _checked_behind(root)
        _passed(capsys, kept)
        _main_edits_readme(root)
        (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "main edits the line aa edits")
        left = _ready(root, "bb", {"bb.txt": "bb\n"})
        _checks(left, ("Its file", "test -f bb.txt"))
        _cases_for(monkeypatch, "-bb")
        _asked(root, capsys)
        factory._note_line(_folder(left), factory.CASES_RE, FAILED_NOTE)
        with monkeypatch.context() as patched:
            patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
            code, out = _begun(root, capsys, kept, left)
        assert code == 0 and [o["change"] for o in out["to_resolve"]] == [kept.name], out
        assert [o["change"] for o in out["left_out"]] == [left.name], out
        assert out["accept"] == [], out


    @needs_uv
    def test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing(
        tmp_path, capsys
    ) -> None:
        """632 R4 (bug 2026-12-27-21): the checks of a far-behind change, passed before the landing,
        run once after `--begin` brings it up, for each change its `accept` names; the reading then
        names `commit` with nothing `before` it, never `accept` again."""
        root = _repo(tmp_path)
        tree = _checked_behind(root)
        _passed(capsys, tree)
        _main_edits_readme(root)
        code, out = _begun(root, capsys, tree)
        assert code == 0 and list(out["brought_up"]) == [tree.name], out
        for name in out["accept"]:
            _passed(capsys, tree if name == tree.name else pytest.fail(name))
        code, reading = _run(capsys, factory.train.cmd_train, root)
        assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
        assert reading["before"] == [], reading


    @needs_uv
    @pytest.mark.parametrize("due", [True, False])
    def test_one_rule_says_whether_a_changes_checks_are_due(tmp_path, capsys, monkeypatch, due) -> None:
        """632 R5: `landing.accept_due()` is the one rule: `--begin`'s `accept` and the commit step's
        `before` both follow it, a change with no checks listed when it says so, and one whose checks
        never ran not listed when it says not."""
        root = _repo(tmp_path)
        plain = _ready(root, "aa", {"aa.txt": "aa\n"})
        checked = _ready(root, "bb", {"bb.txt": "bb\n"})
        _checks(checked, ("Its file", "test -f bb.txt"))
        monkeypatch.setattr(factory.landing, "accept_due", lambda *a, **k: due)
        code, out = _begun(root, capsys, plain, checked)
        assert out["accept"] == ([plain.name, checked.name] if due else []), out
        for tree in (plain, checked):
            before = factory.landing._land_readiness(tree, _folder(tree), "person")["before"]
            assert ("accept" in before) is due, before
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    t = t.replace('''    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "failed: reopen-drafts" in out["refusals"][0], out
        assert _git(tree, "log", "-1", "--format=%s") != "", "nothing committed"
    ''', '''    head = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "failed: reopen-drafts" in out["refusals"][0], out
        assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed"
    ''')
    t = t.replace('''    for name in out["accept"]:
            _passed(capsys, tree if name == tree.name else pytest.fail(name))
    ''', '''    assert out["accept"] == [tree.name], out
        _passed(capsys, tree)
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "unseen or cases_result or stale_cases or after_begin_is_ejected or still_to_run or kept_to_resolve_or_left_out or run_once_after_begin or one_rule_says" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
        next: fill in <tmp>/pytest-of-<user>/pytest-2123/popen-gw3/test_one_rule_says_whether_a_c0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/intent.md (Problem → Outcome → Approach)
      created  worktree <tmp>/pytest-of-<user>/pytest-2123/popen-gw3/test_one_rule_says_whether_a_c0/host/.claude/worktrees/002-bb  (branch 002-bb, from main, main checkout /private/var/fold
      created  <tmp>/pytest-of-<user>/pytest-2123/popen-gw3/test_one_rule_says_whether_a_c0/host/.claude/worktrees/002-bb/.sdlc/work/002-bb/intent.md  (plugin template)

    ■ 002-bb — tier 1, stage: plan
        next: fill in <tmp>/pytest-of-<user>/pytest-2123/popen-gw3/test_one_rule_says_whether_a_c0/host/.claude/worktrees/002-bb/.sdlc/work/002-bb/intent.md (Problem → Outcome → Approach)
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[after]
    FAILED tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[passing]
    FAILED tests/test_train.py::test_a_cases_failure_after_begin_is_ejected_never_committed
    FAILED tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[unrecorded]
    FAILED tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[skipped]
    FAILED tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[before]
    FAILED tests/test_train.py::test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result
    FAILED tests/test_train.py::test_one_rule_says_whether_a_changes_checks_are_due[False]
    FAILED tests/test_train.py::test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out
    FAILED tests/test_train.py::test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing
    FAILED tests/test_train.py::test_begin_names_the_checks_still_to_run_after_the_bring_up
    FAILED tests/test_train.py::test_one_rule_says_whether_a_changes_checks_are_due[True]
    12 failed, 1 passed in 4.38s

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "unseen or cases_result or after_begin_is_ejected or still_to_run or kept_to_resolve_or_left_out or run_once_after_begin" 2>&1 | grep -E "^E  |Error" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert [] == ['001-aa']
    E
    E         Right contains one more item: '001-aa'
    E         Use -v to get more diff
    tests/test_train.py:9572: AssertionError
    E       AssertionError: {'refusals': ["land-check --asking records the question a person is asked, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    tests/test_train.py:9523: AssertionError
    E       AssertionError: {'refusals': ["land-check --asking records the question a person is asked, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    tests/test_train.py:9523: AssertionError
    E       AssertionError: {'refusals': ["land-check --asking records the question a person is asked, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    tests/test_train.py:9523: AssertionError
    E       KeyError: 'accept'
    tests/test_train.py:9728: KeyError
    E       KeyError: 'accept'
    tests/test_train.py:9687: KeyError
    E       AssertionError: {'refusals': ["land-check --asking records the question a person is asked, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    t = t.replace('''def _asked(root: Path, capsys) -> dict:
        """The land skill's Step 2 `land-check --asking` over every ready change."""
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
    ''', '''def _asked(root: Path, capsys) -> dict:
        """The land skill's Step 2 `land-check --asking` over every ready change, as the person's
        session runs it."""
        with pytest.MonkeyPatch.context() as patched:
            patched.delenv(factory.AGENT_SESSION_ENV, raising=False)
            code, out = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "unseen or cases_result or stale_cases or after_begin_is_ejected" 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert 'commit' != 'commit'
            """632 R6: a far-behind change whose skills' cases failed after `land-check --asking` (or
            were skipped by `cases --skip`, or failed with no record of the question at all) is left out
            whose run passed, stays live and is brought up to date."""
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert [] == ['001-aa']
    E
    E         Right contains one more item: '001-aa'
    E         Use -v to get more diff
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert (0 == 1)
            """632 R6: a far-behind change whose skills' cases failed after `land-check --asking` (or
            were skipped by `cases --skip`, or failed with no record of the question at all) is left out
            whose run passed, stays live and is brought up to date."""
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert [] == ['001-aa']
    E
    E         Right contains one more item: '001-aa'
    E         Use -v to get more diff
    5 failed, 3 passed in 3.47s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    old = '''    # The checks still to run before each commit, read on the trees as brought up (632 R3).
        out["accept"] = [
            name for name in train_live(state)
            if factory.landing.accept_due(Path(state["changes"][name]["worktree"]),
                                          _member_folder(state, name), state["changes"][name]["checks"])
        ]  # fmt: skip
    '''
    new = '''    # The checks still to run before each commit, read on the trees as brought up (632 R3).
        out["accept"] = []
        for name in train_live(state):
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            if factory.landing.accept_due(tree, folder, state["changes"][name]["checks"]):
                out["accept"].append(name)
    '''
    assert old in t
    t = t.replace(old, new)
    old2 = '''

    def _member_folder(state: dict, name: str) -> Path:
        """Change `name`'s folder in the worktree the train's state records for it."""
        tree = Path(state["changes"][name]["worktree"])
        return tree / factory.work_rel(tree) / name'''
    assert old2 in t
    t = t.replace(old2, "")
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "unseen or cases_result or stale_cases or after_begin_is_ejected or still_to_run or kept_to_resolve_or_left_out or run_once_after_begin or one_rule_says" 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    13 passed in 5.12s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    anchor = '''def test_a_hosts_run_record_without_verdicts_lists_the_notes_failures(tmp_path: Path) -> None:'''
    new = '''def test_the_question_says_cases_not_yet_run_run_after_the_yes() -> None:
        """632 R8: a change whose cases are due and not `noted` puts one clause in the full terms
        (`CASES_AFTER_SAID`), saying they run after the yes, at most the cap of the cases still to
        run, and that a change whose cases don't pass is left out, the rest landing; the short form's
        `⚠` line says the same; its `Skills' cases` line says `to run after your yes`. Noted cases are
        shown as before, and their caps leave both totals."""
        torun = _entry("001-a", cases={"scope": ["a"], "cap_usd": 3, "noted": False})
        noted = _entry("002-b", cases={"scope": ["b"], "cap_usd": 2, "noted": True,
                                       "failed": [{"case": "b", "graders": []}]})  # fmt: skip
        asked = factory.landing.land_question([torun, noted], "main")
        clause = factory.landing.CASES_AFTER_SAID.format(ceiling="3", unknown="")
        assert f", {clause}, " in asked, asked
        for words in ("after your yes", "at most $3", "fail, hit the environment, are inconclusive or "
                      "are skipped", "left out of the train", "the rest landed"):  # fmt: skip
            assert words in clause, words
        assert "its skills' cases run as shown" not in asked, "one clause for the cases"
        assert "its failed or skipped skills' cases approved as shown" in asked, "the noted keep theirs"
        _, eye = factory.landing.land_short([torun, noted], "main")
        paid = [line for line in eye if line.startswith("A paid run")]
        assert paid == [factory.landing.CASES_AFTER_SHORT.format(ceiling="3", unknown="")], eye
        assert "after your yes" in paid[0] and "left out of the train" in paid[0], paid
        shown = factory.landing.land_shown([torun, noted])
        assert "  Skills' cases (at most $3, to run after your yes): a\\n" in shown, shown
        assert "  Skills' cases (at most $2): b\\n" in shown, shown
        unread = _entry("003-c", cases={"scope": [], "cap_usd": None, "unread": "exit 1"})
        assert "  Skills' cases (cap unknown: scope unread, to run after your yes): " in (
            factory.landing.land_shown([unread])
        )
        assert "(at most $0, not counting an unread scope's unknown cap)" in (
            factory.landing.land_question([unread], "main")
        )


    def test_the_question_is_todays_when_every_changes_cases_are_noted() -> None:
        """632 R8: with every change's cases `noted`, the question, its short form and the blocks are
        word for word what they were: run as shown, at most every change's cap."""
        noted = [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": True}),
                 _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": True})]  # fmt: skip
        asked = factory.landing.land_question(noted, "main")
        assert "give, its skills' cases run as shown (at most $5), committed" in asked, asked
        assert "after your yes" not in asked
        _, eye = factory.landing.land_short(noted, "main")
        assert eye == ["A paid run: the skills' cases run, at most $5."], eye
        assert "to run after your yes" not in factory.landing.land_shown(noted)


    @needs_uv
    def test_a_change_with_cases_still_to_run_is_never_clear(tmp_path, capsys, monkeypatch) -> None:
        """632 R9: a change whose cases are due and not `noted` has the `cases` signal, so the batch
        isn't clear and neither `--by auto` nor autopilot lands it."""
        root = _repo(tmp_path)
        _ready(root, "cased", "cased's one")
        _with_cases(monkeypatch, ["ship-basic"])
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert entry["cases"]["noted"] is False and "cases" in entry["signal_kinds"], entry
        assert batch["clear"] is False
        assert "to run after your yes" in batch["shown"], batch["shown"]


    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py -k "cases_not_yet_run or todays_when_every or still_to_run_is_never_clear" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
                                           "failed": [{"case": "b", "graders": []}]})  # fmt: skip
    E       AttributeError: module 'factory_landing' has no attribute 'CASES_AFTER_SAID'
    E       KeyError: 'signals'
    E       AssertionError: 001-cased — cased
    E           Impact: minor (its approver's)
    E           Skills' cases (at most $5): ship-basic
    E       assert 'to run after your yes' in "001-cased — cased\n  Impact: minor (its approver's)\n  Skills' cases (at most $5): ship-basic"
    3 failed in 1.43s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    t = t.replace('''    torun = _entry("001-a", cases={"scope": ["a"], "cap_usd": 3, "noted": False})
        noted = _entry("002-b", cases={"scope": ["b"], "cap_usd": 2, "noted": True,
                                       "failed": [{"case": "b", "graders": []}]})  # fmt: skip''', '''    torun = _entry("001-a", cases={"scope": ["a"], "cap_usd": 3, "noted": False}, signals=[])
        noted = _entry("002-b", signals=[], cases={"scope": ["b"], "cap_usd": 2, "noted": True,
                                                   "failed": [{"case": "b", "graders": []}]})  # fmt: skip''')
    t = t.replace('''    noted = [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": True}),
                 _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": True})]  # fmt: skip''', '''    noted = [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": True}, signals=[]),
                 _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": True}, signals=[])]''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py -k "cases_not_yet_run or todays_when_every or still_to_run_is_never_clear" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
                                                       "failed": [{"case": "b", "graders": []}]})  # fmt: skip
    E       AttributeError: module 'factory_landing' has no attribute 'CASES_AFTER_SAID'
    E       AssertionError: 001-cased — cased
    E           Impact: minor (its approver's)
    E           Skills' cases (at most $5): ship-basic
    E       assert 'to run after your yes' in "001-cased — cased\n  Impact: minor (its approver's)\n  Skills' cases (at most $5): ship-basic"
    2 failed, 1 passed in 1.34s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()

    old_block = '''            ceiling = f"at most ${_usd(cap)}" if cap is not None else "cap unknown: scope unread"
                lines.append(f"  Skills' cases ({ceiling}): {scope}")'''
    new_block = '''            ceiling = f"at most ${_usd(cap)}" if cap is not None else "cap unknown: scope unread"
                later = "" if c["cases"].get("noted") else CASES_TO_RUN
                lines.append(f"  Skills' cases ({ceiling}{later}): {scope}")'''
    assert old_block in t; t = t.replace(old_block, new_block)

    old_q = '''    parts = ["each shipped with its approver's impact as shown, or the one you give"]
        caps = [c["cases"]["cap_usd"] for c in batch if c["cases"]]
        ceiling = sum(cap for cap in caps if cap is not None)
        # An unread scope's cap is unknown (313 F6): the total says it doesn't cover it.
        unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
    '''
    new_q = '''    parts = ["each shipped with its approver's impact as shown, or the one you give"]
        ceiling, unknown, later = _cases_ceiling(batch)
    '''
    assert old_q in t; t = t.replace(old_q, new_q)
    old_c = '''    if any(c["cases"] for c in batch):
            parts.append(f"its skills' cases run as shown (at most ${_usd(ceiling)}{unknown})")
    '''
    new_c = '''    if later:
            parts.append(CASES_AFTER_SAID.format(ceiling=_usd(ceiling), unknown=unknown))
        elif any(c["cases"] for c in batch):
            parts.append(f"its skills' cases run as shown (at most ${_usd(ceiling)}{unknown})")
    '''
    assert old_c in t; t = t.replace(old_c, new_c)

    old_s = '''    if caps := [c["cases"].get("cap_usd") for c in batch if c["cases"]]:
            ceiling = sum(cap for cap in caps if cap is not None)
            unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
            eye.append(f"A paid run: the skills' cases run, at most ${_usd(ceiling)}{unknown}.")
        return opening, eye
    '''
    new_s = '''    ceiling, unknown, later = _cases_ceiling(batch)
        if later:
            eye.append(CASES_AFTER_SHORT.format(ceiling=_usd(ceiling), unknown=unknown))
        elif any(c["cases"] for c in batch):
            eye.append(f"A paid run: the skills' cases run, at most ${_usd(ceiling)}{unknown}.")
        return opening, eye


    # What the landing's yes says of skills' cases not yet run (632 R8): they run after it, and a
    # result it never showed leaves the change out (`cases_unseen()`): the full terms' clause, the
    # short form's line, and the change's `Skills' cases` line.
    CASES_AFTER_SAID = (
        "its skills' cases run after your yes (at most ${ceiling}{unknown}), a change whose cases "
        "fail, hit the environment, are inconclusive or are skipped left out of the train with the "
        "result shown and the rest landed"
    )
    CASES_AFTER_SHORT = (
        "A paid run: the skills' cases run after your yes, at most ${ceiling}{unknown}; a change whose "
        "cases fail, hit the environment, are inconclusive or are skipped is left out of the train "
        "with the result shown, the rest landing."
    )
    CASES_TO_RUN = ", to run after your yes"


    def _cases_ceiling(batch: list[dict]) -> tuple[float, str, bool]:
        """The batch's skills' cases' total ceiling, as the question says it: the sum of the caps of
        the cases still to run (due, not `noted`), or of every change's when all are noted (632 R8),
        each change's own cap (313 R16); `, not counting an unread scope's unknown cap` where one is
        unknown (313 F6); and whether any is still to run."""
        cased = [c for c in batch if c["cases"]]
        later = [c for c in cased if not c["cases"].get("noted")]
        caps = [c["cases"].get("cap_usd") for c in later or cased]
        unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
        return sum(cap for cap in caps if cap is not None), unknown, bool(later)
    '''
    assert old_s in t; t = t.replace(old_s, new_s)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py -k "cases_not_yet_run or todays_when_every or still_to_run_is_never_clear" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    3 passed in 0.84s

### Call 32

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_land.py tests/test_train.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    cpus=1
    Command did not complete within its 900s timeout and was moved to the background (ID: b584qtt3h). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-632-landing-runs-once-on-the-yes

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    t = p.read_text()

    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:60]
        t = t.replace(old, new)

    rep('''**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before the
    question: it says how its cases run before the question, and again before the train begins.''',
    '''**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before
    Step 3: it says how its cases run after the yes, before the train begins. Nothing runs them before
    the question: it shows each change's cases not yet `noted` as `to run after your yes`.''')

    rep('''a `⚠ ` line per fact needing the person's eye (Step 1's signals, `not gated` and why, the
    cases' ceiling), an `Also, typed:` line, then the ask:''',
    '''a `⚠ ` line per fact needing the person's eye (Step 1's signals, `not gated` and why, the
    cases' ceiling, and, while any is still to run, that they run after the yes and a change whose
    cases don't pass is left out), an `Also, typed:` line, then the ask:''')

    rep('''its skills' cases run as shown (at most $<total>), its slow gate''',
    '''its skills' cases run as shown (at most $<total>) (or, while any is still to run, its skills' cases run after your yes (at most $<total>), a change whose cases fail, hit the environment, are inconclusive or are skipped left out of the train with the result shown and the rest landed), its slow gate''')

    old3 = t[t.index("**First, what the yes approved running**"):t.index("And start the loop with the Bash tool's `run_in_background`:")]
    new3 = '''**First, what the yes approved running**, each command named here and never in a rule this skill
    holds, so the harness asks before each run, in this order: the skills' cases, the train begun,
    then the acceptance checks still to run on the trees it brought up to date, then the loop. For a
    change whose skills' cases are in scope, or a host's scope `unread`, and still not `noted`, the
    run `cases.md` names comes first.

    **An impact the person gave** (`yes, with a change`), for each change they named: pass
    `--impact <NNN>=<part>` to `--begin`, `<part>` the one of `breaking`, `minor`, `patch` or `none` you
    took from their answer, never their words. `--begin` checks each against the batch and the four,
    and refuses any other `--by` than `person`; one equal to the approver's changes nothing.

    Then begin the train over the batch, in `land-check`'s order, with who passed the gate (and the
    impacts, with `--by person` only):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    ```

    Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
    its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
    skills' cases gave a result the question never showed among them, its way on
    `/sdlc-factory:land <NNN>`): say each in a line, with why.

    Its `accept` names each change whose acceptance checks are still to run before its commit, read on
    its tree as it now stands, after the bring-up: for each, in order, its checks through `sdlc.py
    accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`. A change it
    doesn't name needs no run here: its checks passed on the tree that lands.

    Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a
    change's acceptance checks itself while its `checks.md` is the file this yes covered
    (`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only
    when every added or edited command passes the script's read-only list and the approver judges it
    harmless, and otherwise stops at `accept` for you.

    '''
    t = t.replace(old3, new3)
    p.write_text(t)
    EOF
    sed -n 216,275p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    harmless, and otherwise stops at `accept` for you.

    And start the loop with the Bash tool's `run_in_background`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --run
    ```

    Say `landing <NNN-slug, …> in the background` and end the turn. The person cancels it with
    `train --cancel` (after the step in flight) or by killing the task; a rerun resumes either.

    **The loop takes each step itself** (`commit`, `stack`, `resolve`, `gate`, `build`, `patch`,
    `marshal`, `eject`, `review`, `accept`, `checks`, `close`). `steps.md` says what each does: read it
    when the loop's exit JSON or the train's reading names a step to report, or the person asks what
    one does.

    **When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary
    has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.

    **When the harness says the loop has exited**, read its JSON: `landed`, `live`, `moves`,

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    text stood: `cases.md`'s Step 1 before *With `clear` true* and its Step 3 after the `accept`
        bullet; `resume.md`'s''', '''    text stood: `cases.md`'s one section, Step 3, before *An impact the person gave*, ahead of
        `train --begin` (632 R1); `resume.md`'s''')
    rep('''    cases = (skill.parent / "cases.md").read_text(encoding="utf-8")
        step1, step3 = cases.split("\\n## Step 1\\n", 1)[1].split("\\n## Step 3\\n", 1)
        text = _splice(text, "**With `clear` true, the WAIT approves itself.**", step1)
        text = _splice(text, "Each can take minutes: run it with the Bash tool's", step3)
    ''', '''    cases = (skill.parent / "cases.md").read_text(encoding="utf-8")
        sections = cases.split("\\n## ")[1:]
        assert [s.split("\\n", 1)[0] for s in sections] == ["Step 3"], "one section, after the yes"
        text = _splice(text, "**An impact the person gave**", sections[0].split("\\n", 1)[1])
    ''')
    rep('''def test_land_runs_the_cases_before_its_question() -> None:
        """156 R16: the land skill runs each change's cases in Step 1, before its WAIT, so the
        question shows what they did; a declined prompt is `--skip` with why, in the skill's words,
        never the person's; and `land-check` again after, so the question carries the results."""
        land = _land_as_run()
        step1 = " ".join(land.split("## Step 1")[1].split("## Step 2")[0].split())
        assert "`factory.py cases <NNN>`" in step1 or "factory.py cases <NNN>" in step1
        assert 'factory.py cases <NNN> --skip "declined at landing"' in step1
        assert step1.index("factory.py cases <NNN>") < step1.index("land-check")
        assert "`noted`" in step1 and "at most $<cap_usd>" in step1
        assert "approved as shown" in step1
    ''', '''def test_the_land_skill_runs_cases_after_the_yes() -> None:
        """632 R1 (was 156 R16): the land skill runs no case before its question: Steps 0–2, as a run
        reads them, hold no `factory.py cases`, and Step 1 reads `cases.md` before Step 3. Step 3
        runs each change's cases not yet `noted`, paid and capped, a declined prompt `--skip` with
        why, in the skill's words, never the person's; a result the yes never saw leaves the change
        out at `--begin`."""
        land = _land_as_run()
        before = " ".join(land.split("## Step 3")[0].split())
        assert "factory.py cases" not in before, "nothing runs a case before the question"
        step1 = " ".join(land.split("## Step 1")[1].split("## Step 2")[0].split())
        assert "read `cases.md` before Step 3" in step1, step1
        assert "before the question" not in step1.split("`cases.md`")[1].split(".")[0]
        step3 = " ".join(land.split("## Step 3")[1].split("## Step 4")[0].split())
        assert "factory.py cases <NNN>`" in step3
        assert 'factory.py cases <NNN> --skip "declined at landing"' in step3
        assert "`noted`" in step3 and "at most $<cap_usd>" in step3
        assert "`train --begin` leaves that change out" in step3
        assert "`/sdlc-factory:land <NNN>`, which shows it and asks" in step3
    ''')
    rep('''    assert "run_in_background" in flat
        assert flat.index("factory.py accept <NNN>") < flat.index("train --begin")
        assert flat.index("factory.py cases <NNN>") < flat.index("train --begin")
        assert flat.index("train --begin") < flat.index("train --run")
    ''', '''    assert "run_in_background" in flat
        # 632 R2: the cases, then `--begin`, then the checks its `accept` names, then the loop.
        order = [flat.index(c) for c in ("factory.py cases <NNN>", "factory.py train --begin",
                                         "factory.py accept <NNN>", "factory.py train --run")]
        assert order == sorted(order), order
        assert "Its `accept` names each change" in flat
    ''')
    p.write_text(t)
    EOF
    grep -n '"""147 R11, R12' -A4 tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
    2721:    """147 R11, R12: after its question, the land skill runs each change's `accept` and `cases`
    2722-    behind the harness's prompt (named, never in a rule), begins the train, and starts
    2723-    `train --run` in the background; its rules are cut to the commands it runs itself (434: and
    2724-    `instruct`, which only reads there), and it no longer asks for a session of its own. The
    2725-    docs say how the loop works."""

### Call 35

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-632-landing-runs-once-on-the-yes/7e02dc14-d5c6-41ee-8767-3aa80992b39c/tasks/b584qtt3h.output | tail -5
Exit: 0
Stages: 0 0
Output:
    cpus=1

### Call 36

Command:
    grep -n "Eleven\|eleven\|the factory's\s*\`cases\`\|cmd_cases" AGENTS.md; grep -n -i "cases" plugins/factory/README.md | head -40; grep -n -i "cases" docs/CONTRIBUTING.md | grep -i "land" | head
Exit: 0
Stages: 0 1 0
Output:
    130:**Writes before a WAIT.** Eleven, each a named exception to confirm-before-writing whose docstring
    134:`cases` (`cmd_cases()`); `/sdlc:bug`'s `UPSTREAM_INPUT` (`scripts/upstream.py`); `/sdlc:review-pr`'s
    278:(`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the eleven above, since each
    34:seed's setup command, each change's signals, an ungated tip, the skills' cases' ceiling), then the
    254:  pass. It is offline and free by your contract, as `[cases] scope` is, holds no machine slot,
    284:  build's `precheck`), and any cases still unnoted, behind their own prompts, then
    378:  behind the base branch, skills' cases in
    395:  skills' cases with their cost cap (a host's own, from its `[cases]` scope, or a scope that
    396:  failed to read), run before the question through `factory.py cases`, behind
    398:  hit the sandbox, or was skipped (`cases --skip` when you decline the run), a host run that was
    1872:skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    1973:signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
    1983:its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,

### Call 37

Command:
    sed -n 128,140p AGENTS.md; sed -n 276,280p AGENTS.md; sed -n 276,300p plugins/factory/README.md; sed -n 374,405p plugins/factory/README.md; sed -n 1975,1995p plugins/factory/README.md
Exit: 0
Output:
    pair's upper round aside; `train --run`, the
    loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
    `agent --task marshal`, the loop's step `marshal`), each change's landing (`land`,
    `land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    `patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
    `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    read-only list, else held, an attempt recorded either way and never a landing step, so the
    landing's question shows them passed, carries no risk signal for them, and runs them only again as
    stacked); for the eval and the
    review, which bugs escaped and through which diff
    (`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's
    scores (`score`). It never imports `sdlc.py`: installed from the marketplace, each plugin is cached
    on its own, so it reads the register and the `Close` commits' trailers with copies of `sdlc.py`'s
    parsing, pinned by tests. Every reader of the register reads its text through one function,
    `register_text()`: the file, or, where `sdlc.py config` says `register.backend` is `issues`, what

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''  your yes the skill runs the acceptance checks not already passed on the build as it stands (the
      build's `precheck`), and any cases still unnoted, behind their own prompts, then
      starts `factory.py train --run`''', '''  your yes the skill runs any skills' cases still unnoted, then `train --begin`, which leaves out a
      change whose cases failed, hit the sandbox, were inconclusive or were skipped after your yes
      (its way on `/sdlc-factory:land <NNN>`, which shows the result and asks; the rest lands) and
      brings each far-behind change up to date, then the acceptance checks `--begin` names as still to
      run on the tree that will be committed (one not already passed on the build as it stands, the
      build's `precheck`, or a far-behind change's, whose bring-up moved it), each behind its own
      prompt, so each check runs once before the commit, then
      starts `factory.py train --run`''')
    rep('''  failed to read), run before the question through `factory.py cases`, behind
      the same prompt, so it shows each case that failed (with its failing graders and its traces),
      hit the sandbox, or was skipped (`cases --skip` when you decline the run), a host run that was
      inconclusive, and a scope that didn't read (its cap unknown, left out of the question's total),
      which your yes approves as shown, as ship's `wrong` does;''', '''  failed to read), shown `to run after your yes` and run after it through `factory.py cases`,
      behind the same prompt; a case that then fails, hits the sandbox, is inconclusive or is skipped
      (`cases --skip` when you decline the run) leaves its change out of the train, the rest landing,
      and its next landing's question shows each case that failed (with its failing graders and its
      traces), hit the sandbox, or was skipped, a host run that was inconclusive, and a scope that
      didn't read (its cap unknown, left out of the question's total), which that yes approves as
      shown, as ship's `wrong` does;''')
    p.write_text(t)
    EOF
    grep -n -i "cases" docs/CONTRIBUTING.md | head -20
Exit: 0
Stages: 0 0
Output:
    65:`scripts/`, `ship`, `drop`, `base`, `resolve`, `sync`, `preflight`, `findings`, `run-cases` and
    379:## The skills' cases
    387:uv run --quiet --script scripts/sdlc.py cases               # the cases and the last runs
    388:uv run --quiet --script scripts/sdlc.py run-cases 053       # the cases a change's diff calls for (≤ $5)
    389:uv run --quiet --script scripts/sdlc.py run-cases --full    # every case, three runs each (≤ $20)
    390:uv run --quiet --script scripts/sdlc.py cases compare .sdlc/reports/cases-<date>-<n>
    393:`/sdlc:ship` offers the scoped run when a change touches a skill with cases, the factory's
    404:workspace is removed after; `run-cases --keep` keeps the workspaces too. The run prints, and
    408:declined prompt is `factory.py cases <NNN> --skip <why>`.

### Call 39

Command:
    sed -n 390,412p docs/CONTRIBUTING.md; tail -3 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-632-landing-runs-once-on-the-yes/7e02dc14-d5c6-41ee-8767-3aa80992b39c/tasks/b584qtt3h.output
Exit: 0
Output:
    `/sdlc-factory:land` runs it before its question, and `/sdlc:release` offers the full one, the
    measure of the skills, whose verdicts it sets beside the full run before. Results go under
    `.sdlc/reports/`, never committed. In a change's scope a case that fails reruns alone, once, in the
    same call and under the same cap, and fails only when the rerun fails too (`passed on rerun`
    otherwise); a full run reruns nothing, and a case fails on two failed runs of its three. On macOS
    the sandbox can't start `/usr/bin/git`, xcrun's stub (`xcode-select: Failed to locate 'git'` in a
    tool's result), and every run meets it; a session gets on only with a git it finds itself. A
    failed run that never got past it, with no later `sdlc.py` call that came back without an error,
    is `environment`: never rerun, never counted against the skill. One that got past it failed on
    its graders. Each failed run's trace is copied into the run's `traces/`, and each run's temporary
    workspace is removed after; `run-cases --keep` keeps the workspaces too. The run prints, and
    writes into its `scope.json`, each case's verdict with its runs' failing graders and traces, and
    `note`, the `Skill evals:` line ship and the landing write as given. At a landing, a failed,
    environment or skipped case is a signal the question shows, which the person's yes approves; a
    declined prompt is `factory.py cases <NNN> --skip <why>`.

    A case is a folder in `evals/` with `prompt.md`, `case.yaml` (its `tags` name the skill it tests)
    and `graders/`; its scaffold passes `--sandbox` so `evals/scaffold.sh` readies uv in the run's
    home, where the sandbox has no network. Graders check outcomes, never which tool reached them: a
    cpus=1

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/CONTRIBUTING.md")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''`/sdlc-factory:land` runs it before its question, and''', '''`/sdlc-factory:land` runs it after its question's yes, and''')
    rep('''`note`, the `Skill evals:` line ship and the landing write as given. At a landing, a failed,
    environment or skipped case is a signal the question shows, which the person's yes approves; a
    declined prompt is `factory.py cases <NNN> --skip <why>`.''', '''`note`, the `Skill evals:` line ship and the landing write as given. At a landing, a failed,
    environment or skipped case noted after the yes leaves its change out of the train, the rest
    landing, so no yes approves a result it never showed; noted before the question, it is a signal
    the question shows, which the person's yes approves. A declined prompt is `factory.py cases <NNN>
    --skip <why>`.''')
    p.write_text(t)

    p = Path("AGENTS.md")
    t = p.read_text()
    rep('''**Writes before a WAIT.** Eleven, each''', '''**Writes before a WAIT.** Ten, each''')
    rep('''those two before a run (`cmd_fresh()`); ship's `findings.md`, which decides nothing; the factory's
    `cases` (`cmd_cases()`); `/sdlc:bug`'s''', '''those two before a run (`cmd_fresh()`); ship's `findings.md`, which decides nothing; `/sdlc:bug`'s''')
    rep('''are the five writes made with no WAIT outside the eleven above''', '''are the five writes made with no WAIT outside the ten above''')
    p.write_text(t)
    EOF
    sed -n 128,140p AGENTS.md; grep -rn "eleven\|Eleven" docs/ README.md plugins/factory/README.md .sdlc/*.md scripts/*.py plugins/factory/scripts/*.py | head
Exit: 0
Stages: 1 0
Output:
    *Writing a tracker*; what a host sees: REFERENCE.md, *Trackers* and *The project doc*.

    **Writes before a WAIT.** Ten, each a named exception to confirm-before-writing whose docstring
    says why it decides nothing the yes hasn't seen: ship's `base` and `resolve`, which move only the
    change's own branch and print the undo (`cmd_base()`, `cmd_resolve()`), and the factory's `fresh`,
    those two before a run (`cmd_fresh()`); ship's `findings.md`, which decides nothing; `/sdlc:bug`'s `UPSTREAM_INPUT` (`scripts/upstream.py`); `/sdlc:review-pr`'s
    workspace, `REVIEW_DIR` (`scripts/pull_review.py`); the factory's seed path,
    `/sdlc-factory:build <register id> …`, whose drafts wait in `.sdlc/reports/seeds/<lead>/` until
    `open-seed` runs after the yes (`cmd_seed()`, `cmd_open_seed()`); `start --for build`'s spent hold
    (`cmd_start()`, `spend_hold()`); autopilot's ranking, `RANKING_FILE` (`preview()`,
    `begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    and its ignored state in `.sdlc/reports/spikes/<id>/`, removed on every way out, a no included,
    while the notes its question approves wait for the yes (`cmd_spike()`). Never a stash (the stack

### Call 41

Command:
    git grep -n -i "write before a WAIT\|writes before a WAIT\|before a WAIT" -- ':!AGENTS.md' ':!.sdlc/work' | grep -v "^tests/.*def " | head -20
Exit: 0
Stages: 0 0 0
Output:
    scripts/sdlc.py:16062:    question, it is no write before a WAIT.
    tests/test_factory_seed.py:1590:    """R16: AGENTS.md names the seed draft folder among the writes before a WAIT, and the factory

### Call 42

Command:
    grep -rn "Eleven\|eleven\|\"Ten\|Ten, each\|cmd_cases()" tests/*.py | head; sed -n 1585,1600p tests/test_factory_seed.py
Exit: 0
Output:
    tests/test_bugs.py:115:    one dict, not eleven parameters threaded through."""
    tests/test_machine.py:542:    18 slots, eleven `small` commands taken through `command_hold()` all start with no wait (the
        assert "worktree_setup" not in text[:wait], "named only where open-seed reports it"


    @pytest.mark.portable
    def test_seed_commands_are_documented() -> None:
        """R16: AGENTS.md names the seed draft folder among the writes before a WAIT, and the factory
        README names both commands and the folder."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        assert ".sdlc/reports/seeds/" in agents and "open-seed" in agents
        for word in ("`seed`", "`open-seed`", ".sdlc/reports/seeds/"):
            assert word in readme, word
        factory_paragraph = agents.split("**The factory: `plugins/factory/`.**", 1)[1].split("\n\n")[0]
        for word in ("worktree_setup", "open-seed"):
            assert word in factory_paragraph, f"285 R14: {word}"
        assert "/sdlc-factory:build <register id> …" in agents

### Call 43

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-632-landing-runs-once-on-the-yes/7e02dc14-d5c6-41ee-8767-3aa80992b39c/tasks/b584qtt3h.output
Exit: 0
Output:
    cpus=1

### Call 44

Command:
    uv run --quiet --script scripts/sdlc.py accept 632 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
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
      "base": "750ee5ac1c0aac30fd61f5b7d0e36ff9c30f5f4e",
      "problems": [],
      "warnings": []
    }

### Call 45

Command:
    git status --short; grep -n "brought_up\|to_resolve\|left_out" plugins/factory/scripts/train.py | head; grep -n "def cmd_train" -A40 plugins/factory/scripts/train.py | grep -n "begin" | head
Exit: 0
Stages: 0 0 0
Output:
     M docs/CONTRIBUTING.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/cases.md
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/632-landing-runs-once-on-the-yes/
    713:        out["brought_up"] = brought
    714:        out["left_out"] = [{"change": n, "reason": why} for n, why in said.items()]
    715:        out["to_resolve"] = [{"change": n, "reason": why} for n, why in kept.items()]
    723:    if problems := _record_left_out(state, left, ways):
    751:def _record_left_out(
    3:534-    begin: list[str] | None = None,
    13:544-    """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
    36:567-    `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
    40:571-    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch, aside)

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    old = '''    impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain'''
    new = '''    impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3): a change whose
        skills' cases gave a result the question never showed left out before any branch moves
        (`landing.cases_unseen()`, 632 R6), each far-behind one brought up (`_bring_up_behind()`), and
        `accept` naming each live change whose checks are still to run on its tree as it then stands
        (`landing.accept_due()`, 632 R3). The plain'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old[:70]
        t = t.replace(old, new)
    rep('''    with a signal standing), else None; `before`, what the skill runs first at `stage: test`
        (`accept`, `cases`); and what''', '''    with a signal standing, or cases whose result the landing's question never showed,
        `cases_unseen()`, 632 R7), else None; `before`, what the skill runs first at `stage: test`
        (`accept` while `accept_due()`, `cases`); and what''')
    rep('''    and their cap, the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's''',
        '''    and their cap (`to run after your yes` while not `noted`, 632 R8), the host's probe's signal
        (`Host's probe:`, 365 R9), its deploy and the base's''')
    rep('''    each only when
        some change in the batch has one, and the cases' total ceiling, the sum of each change's own
        cap (313 R16); what the train does''', '''    each only when
        some change in the batch has one, and the cases' total ceiling, the sum of each change's own
        cap (313 R16), of the cases still to run alone while any is, whose clause then says they run
        after the yes and a change whose cases don't pass is left out (`CASES_AFTER_SAID`, 632 R8);
        what the train does''')
    rep('''    led by its name, `not gated` and why without a `[commands] check`, and the skills' cases'
        total ceiling when any change has cases. With''', '''    led by its name, `not gated` and why without a `[commands] check`, and the skills' cases'
        total ceiling when any change has cases (`CASES_AFTER_SHORT` while any is still to run, 632
        R8). With''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py plugins/factory/scripts/train.py tests/test_train.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/train.py tests/test_train.py tests/test_land.py tests/test_skills.py
Exit: 1
Output:
    58 |     """The land skill as a run reads it (508), its body with each side file spliced back where its
    59 |     text stood: `cases.md`'s one section, Step 3, before *An impact the person gave*, ahead of
    60 |     `train --begin` (632 R1); `resume.md`'s stops before *When the harness says the loop has exited*, and its
       |                                                                                                     ^^^^^^^^^
    61 |     *Resuming* (with its after-summary paragraph, a level down) at Step 3's end; `steps.md`'s
    62 |     steps (615) before `resume.md`'s pointer."""
       |

    E501 Line too long (111 > 100)
        --> tests/test_skills.py:2723:101
         |
    2721 |     """147 R11, R12: after its question, the land skill runs each change's `cases` and `accept`
    2722 |     behind the harness's prompt (named, never in a rule), the checks after `train --begin` (632
    2723 |     R2), and starts `train --run` in the background; its rules are cut to the commands it runs itself (434: and
         |                                                                                                     ^^^^^^^^^^^
    2724 |     `instruct`, which only reads there), and it no longer asks for a session of its own. The
    2725 |     docs say how the loop works."""
         |

    Found 4 errors.

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:60]); p.write_text(t.replace(old, new))
    fix("plugins/factory/scripts/landing.py", '''    `cases_unseen()`, 632 R7), else None; `before`, what the skill runs first at `stage: test`
        (`accept` while `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
        and `impact`:''', '''    `cases_unseen()`, 632 R7), else None; `before`, what the skill runs first at `stage: test`
        (`accept` while `accept_due()`, `cases`); and what the landing reads on the way (`meta`,
        `pre`, `unreviewed`, and `impact`:''')
    fix("tests/test_land.py", '''    noted = _entry("002-b", signals=[], cases={"scope": ["b"], "cap_usd": 2, "noted": True,
                                                   "failed": [{"case": "b", "graders": []}]})  # fmt: skip''', '''    failed = {"scope": ["b"], "cap_usd": 2, "noted": True, "failed": [{"case": "b", "graders": []}]}
        noted = _entry("002-b", signals=[], cases=failed)''')
    fix("tests/test_skills.py", '''    text stood: `cases.md`'s one section, Step 3, before *An impact the person gave*, ahead of
        `train --begin` (632 R1); `resume.md`'s stops before *When the harness says the loop has exited*, and its
        *Resuming*''', '''    text stood: `cases.md`'s one section, Step 3, before *An impact the person gave*, ahead of
        `train --begin` (632 R1); `resume.md`'s stops before *When the harness says the loop has
        exited*, and its *Resuming*''')
    fix("tests/test_skills.py", '''    R2), and starts `train --run` in the background; its rules are cut to the commands it runs itself (434: and
        `instruct`, which only reads there),''', '''    R2), and starts `train --run` in the background; its rules are cut to the commands it runs
        itself (434: and `instruct`, which only reads there),''')
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py plugins/factory/scripts/train.py tests/test_train.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff check plugins/factory/scripts/ tests/test_train.py tests/test_land.py tests/test_skills.py; git diff --stat
Exit: 0
Output:
    2724 |     itself (434: and `instruct`, which only reads there), and it no longer asks for a session of its own. The
         |                                                                                                     ^^^^^^^^^
    2725 |     docs say how the loop works."""
    2726 |     land = frontmatter.load(BY_ID["sdlc-factory:land"])
         |

    Found 3 errors.
     AGENTS.md                            |  10 +-
     docs/CONTRIBUTING.md                 |   8 +-
     plugins/factory/README.md            |  21 ++-
     plugins/factory/scripts/factory.py   |   6 +-
     plugins/factory/scripts/landing.py   | 127 ++++++++++++++---
     plugins/factory/scripts/train.py     |  56 ++++++--
     plugins/factory/skills/land/SKILL.md |  47 ++++---
     plugins/factory/skills/land/cases.md |  46 +++---
     tests/test_land.py                   |  62 +++++++++
     tests/test_skills.py                 |  60 +++++---
     tests/test_train.py                  | 263 +++++++++++++++++++++++++++++++++++
     11 files changed, 588 insertions(+), 118 deletions(-)
    [This command modified 3 files you've previously read: tests/test_skills.py, tests/test_land.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    def reflow(path, start, end):
        """Reflow the docstring paragraph from the line containing `start` to the one containing `end`."""
        p = Path(path); lines = p.read_text().split("\n")
        i = next(k for k, l in enumerate(lines) if start in l)
        j = next(k for k in range(i, len(lines)) if end in lines[k])
        first = lines[i]
        indent = first[: len(first) - len(first.lstrip())]
        lead = '"""' if first.lstrip().startswith('"""') else ""
        words = " ".join(l.strip() for l in lines[i : j + 1])
        body = words[len(lead):] if lead else words
        wrapped = textwrap.wrap(body, width=100 - len(indent), initial_indent=lead, break_long_words=False, break_on_hyphens=False)
        lines[i : j + 1] = [indent + w for w in wrapped]
        p.write_text("\n".join(lines))
    reflow("plugins/factory/scripts/landing.py", '"""Whether `land --by` can take change `folder`', 'question before it names `commit`."""')
    reflow("tests/test_skills.py", '"""The land skill as a run reads it (508)', "steps (615) before `resume.md`'s pointer.\"\"\"")
    reflow("tests/test_skills.py", '"""147 R11, R12: after its question', 'docs say how the loop works."""')
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ tests/test_train.py tests/test_land.py tests/test_skills.py && uv run --group dev ruff check plugins/factory/scripts/ tests/test_train.py tests/test_land.py tests/test_skills.py && git diff -U0 plugins/factory/scripts/landing.py | sed -n '/def _land_readiness/,+20p'
Exit: 0
Stages: 0 0
Output:
    +    signal standing, or cases whose result the landing's question never showed, `cases_unseen()`,
    +    632 R7), else None; `before`, what the skill runs first at `stage: test` (`accept` while
    +    `accept_due()`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
    @@ -2877,3 +2966,3 @@ def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    -    (`proposed`)). The gate's rule is the script's, never only the skill's: a change only a
    -    person can ship is refused whoever passed the gate. The train's reading asks the same
    -    question before it names `commit`."""
    +    (`proposed`)). The gate's rule is the script's, never only the skill's: a change only a person
    +    can ship is refused whoever passed the gate. The train's reading asks the same question before
    +    it names `commit`."""
    @@ -2920,0 +3010,4 @@ def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    +    # Cases run after the yes, a result it never showed included, never land on it (632 R7).
    +    if at_test and (why := cases_unseen(root, folder, read_shown(root)[0], pre)):
    +        way = CASES_WAY.format(id=folder.name.split("-")[0])
    @@ -2923,3 +3016 @@ def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    -    uncommitted = at_test or factory._commit_failed(root, folder)
    -    checks = (pre.get("checks") or {}).get("checks")
    -    if uncommitted and checks and _accept_state(root, folder) != "PASS":
    +    if accept_due(root, folder, (pre.get("checks") or {}).get("checks") or []):
    [This command modified 2 files you've previously read: plugins/factory/scripts/landing.py, tests/test_skills.py. Call Read before editing.]

### Call 49

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-632-landing-runs-once-on-the-yes/7e02dc14-d5c6-41ee-8767-3aa80992b39c/tasks/b584qtt3h.output | tail -30
Exit: 0
Stages: 0 0
Output:
    cpus=1

### Call 50

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-632-landing-runs-once-on-the-yes/7e02dc14-d5c6-41ee-8767-3aa80992b39c/tasks/b584qtt3h.output; for i in $(seq 60); do grep -qE "passed|failed|error" "$f" && break; sleep 10; done; tail -30 "$f"
Exit: 0
Output:
            """156 R13, R14, R15: a failed, environment or skipped case is a signal, with its graders and
            run = _a_failed_run(root)
            note = f"Skill evals: ran, 0 of 2; failed: ship-basic; environment: ship-risky; run: {run}"
            assert (f"skills' cases failed: ship-basic (asks-the-question, never-writes), trace in {run}"
                            "failed": [{"case": "ship-basic",
            assert "its failed or skipped skills' cases approved as shown" in batch["details"]
                f"  - failed: ship-basic (asks-the-question, never-writes), trace in {run}/traces"
            assert code == 1 and "skills' cases failed: ship-basic" in out["refusals"][0], out
    E       AssertionError: {'change': '001-failing', 'state': 'refused', 'refusals': ["its skills' cases failed: ship-basic (asks-the-question, n...risky, which the landing's question never showed: /sdlc-factory:land 001 shows the result and a
            whose `scope` failed to read is due its cases step, a signal, and never lands by `auto`."""
            cases = {"scope": [], "cap_usd": 5, "unread": "exit 1", "failed": [], "environment": [],
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
    FAILED tests/test_land.py::test_the_dialog_shows_each_disposition_and_assumed_decision
    FAILED tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal - Ass...
    FAILED tests/test_land.py::test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due
    FAILED tests/test_land.py::test_the_questions_ceiling_sums_each_changes_cap
    FAILED tests/test_land.py::test_an_unread_scope_is_shown_before_the_yes - ass...
    6 failed, 821 passed, 1 skipped in 1227.73s (0:20:27)

    [exited with code 0]

### Call 51

Command:
    grep -n "def test_a_failed_case_is_a_signal_not_a_refusal" -A50 tests/test_land.py
Exit: 0
Output:
    3816-    assert code == 1 and "skills' cases failed: ship-basic" in out["refusals"][0], out
    3817-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    3818-    assert (code, out["state"]) == (0, "committed"), out
    3819-
    3820-    other = _ready(root, "skipping", "skipping's one")
    3821-    skipped = _folder(other)
    3822-    assert factory.landing._land_readiness(other, skipped, "person")["before"] == ["cases"]
    3823-    factory._note_line(skipped, factory.CASES_RE, "Skill evals: skipped, declined at landing")
    3824-    assert factory.landing._land_readiness(other, skipped, "person")["before"] == []
    3825-    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    3826-    assert "skills' cases skipped: declined at landing" in signals
    3827-    # With no readable record, the note alone still names the failed case.
    3828-    factory._note_line(
    3829-        skipped,
    3830-        factory.CASES_RE,
    3831-        "Skill evals: ran, 1 of 2; failed: ship-basic; run: .sdlc/reports/gone",
    3832-    )
    3833-    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    3834-    assert "skills' cases failed: ship-basic, trace in .sdlc/reports/gone" in signals, signals
    3835-

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    def rep(old, new, n=1):
        global t
        assert t.count(old) == n, (t.count(old), old[:80])
        t = t.replace(old, new)
    # 156 R15 test: the person's yes is the recorded question (632 R7).
    rep('''    run, so `--by auto` can't land the change; the person's yes, which saw it, does. `land` never
        refuses a change whose cases ran with failures, or were skipped: only one where they didn't."""''',
    '''    run, so `--by auto` can't land the change; the person's yes, which saw it (the question
        `land-check --asking` recorded, 632 R7), does. `land` never refuses a change whose cases ran
        with failures the question showed, or were skipped: only one where they didn't."""''')
    rep('''    factory._note_line(folder, factory.CASES_RE, note)
        cfg, _ = factory.load_config(tree)
        signals, excluded = factory.landing.land_signals(folder, tree, "READY", cfg)
        assert excluded == []''', '''    factory._note_line(folder, factory.CASES_RE, note)
        monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's question
        cfg, _ = factory.load_config(tree)
        signals, excluded = factory.landing.land_signals(folder, tree, "READY", cfg)
        assert excluded == []''')
    rep('''    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        part = batch["batch"][0]["cases"]
        assert part == {"scope": ["ship-basic", "ship-risky"], "cap_usd": 5, "noted": True,''',
    '''    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [], asking=True)
        part = batch["batch"][0]["cases"]
        assert part == {"scope": ["ship-basic", "ship-risky"], "cap_usd": 5, "noted": True,''')
    # Today's wording where the cases are noted (632 R8).
    rep('''    cases = {"scope": ["ship-basic"], "cap_usd": 5}
        full = factory.landing.land_question(''', '''    cases = {"scope": ["ship-basic"], "cap_usd": 5, "noted": True}
        full = factory.landing.land_question(''')
    rep('''            cases={"scope": ["ship-basic"], "cap_usd": 5},
                undone=[''', '''            cases={"scope": ["ship-basic"], "cap_usd": 5, "noted": True},
                undone=[''')
    rep('''    assert "Skills' cases (at most $2): reopen-drafts" in batch["shown"]''',
        '''    assert "Skills' cases (at most $2, to run after your yes): reopen-drafts" in batch["shown"]''')
    rep('''    assert "Skills' cases (cap unknown: scope unread): " in batch["shown"]''',
        '''    assert "Skills' cases (cap unknown: scope unread, to run after your yes): " in batch["shown"]''')
    rep('''    """313 R16: two changes capped at $2 and $3 are at most $5 between them."""
        asked = factory.landing.land_question(
            [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2}),
             _entry("002-b", cases={"scope": ["b"], "cap_usd": 3})], "main",
        )  # fmt: skip
        assert "its skills' cases run as shown (at most $5)" in asked''',
    '''    """313 R16: two changes capped at $2 and $3 are at most $5 between them, still to run (632
        R8) or noted."""
        for noted, said in ((False, "run after your yes"), (True, "run as shown")):
            asked = factory.landing.land_question(
                [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2, "noted": noted}),
                 _entry("002-b", cases={"scope": ["b"], "cap_usd": 3, "noted": noted})], "main",
            )  # fmt: skip
            assert f"its skills' cases {said} (at most $5)" in asked, asked''')
    rep('''    shown = factory.landing.land_shown([_entry("001-a", cases=cases)])
        assert "Skills' cases (at most $5)" in shown
        assert "  - scope unread: exit 1" in shown''', '''    shown = factory.landing.land_shown([_entry("001-a", cases=cases)])
        assert "Skills' cases (at most $5, to run after your yes)" in shown
        assert "  - scope unread: exit 1" in shown''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_land.py && uv run --group dev ruff check tests/test_land.py && uv run --group dev pytest -q -n 1 tests/test_land.py -k "names_only_what_the_batch_holds or each_disposition_and_assumed or failed_case_is_a_signal or hosts_cases_show_its_cap or ceiling_sums or unread_scope_is_shown or cases_not_yet_run or todays_when_every or still_to_run_is_never_clear" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 file left unchanged
    All checks passed!
    9 passed in 11.49s
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 53

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    681 passed in 15.73s

### Call 54

Command:
    uv run --group dev pytest -q -p no:randomly -n 0 tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes tests/test_train.py::test_a_cases_failure_after_begin_is_ejected_never_committed tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: — Show it Show the batch in its order. Open each change with what it is, its `intent` quoted as the script gives it, never summarised: its name and `title`, then its Problem and its Outcome. Then its decision, its im
    E       assert 'read `cases.md` before Step 3' in "— Show it Show the batch in its order. Open each change with what it is, its `intent` quoted as the script gives it, ...plete build round's reviewers read its files as they now stand. The s
    E       AssertionError: {'under_way': True, 'next': 'commit', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-2152/test_a_cases_failure_after_beg0/host/.claude/worktrees/0
    E       assert 'commit' != 'commit'
            failed = {"scope": ["b"], "cap_usd": 2, "noted": True, "failed": [{"case": "b", "graders": []}]}
            noted = _entry("002-b", signals=[], cases=failed)
    E       AssertionError: Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you give, its skills' cases run as shown (at most $3), its failed or skipped skills' cases approved as shown, c
    E       assert ", its skills' cases run after your yes (at most $3), a change whose cases fail, hit the environment, are inconclusive or are skipped left out of the train with the result shown and the rest landed, " in "Land 2 changes in th
    FAILED tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes - A...
    FAILED tests/test_train.py::test_a_cases_failure_after_begin_is_ejected_never_committed
    FAILED tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes
    3 failed in 1.13s

### Call 55

Command:
    uv run --group dev pytest -q -p no:randomly -n 0 tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes tests/test_skills.py::test_land_runs_the_train_unattended tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes tests/test_train.py::test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | cut -c1-260 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: nothing runs a case before the question
    E       assert 'factory.py cases' not in '# Factory l...-by person`.'
    E       AssertionError: [949, 2441, 180, 3923]
    E       assert [949, 2441, 180, 3923] == [180, 949, 2441, 3923]
            failed = {"scope": ["b"], "cap_usd": 2, "noted": True, "failed": [{"case": "b", "graders": []}]}
            noted = _entry("002-b", signals=[], cases=failed)
            assert "its failed or skipped skills' cases approved as shown" in asked, "the noted keep theirs"
    E       AssertionError: 001-a
    E           - failed: b
    E       assert "  Skills' cases (at most $3, to run after your yes): a\n" in "001-a\n  Impact: none proposed\n  Skills' cases (at most $3): a\n\n002-b\n  Impact: none proposed\n  Skills' cases (at most $2): b\n  - failed: b"
            _passed(capsys, kept)
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert ['002-bb'] == []
    FAILED tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes - A...
    FAILED tests/test_skills.py::test_land_runs_the_train_unattended - AssertionE...
    FAILED tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes
    FAILED tests/test_train.py::test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out
    4 failed in 2.51s

### Call 56

Command:
    uv run --group dev pytest -q -p no:randomly -n 0 tests/test_train.py::test_one_rule_says_whether_a_changes_checks_are_due "tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed[before]" tests/test_train.py::test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out tests/test_train.py::test_begin_names_the_checks_still_to_run_after_the_bring_up tests/test_train.py::test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing tests/test_land.py::test_a_change_with_cases_still_to_run_is_never_clear 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | cut -c1-200 | head -24
Exit: 0
Stages: 1 0 0 0
Output:
            """632 R6: a far-behind change whose skills' cases failed after `land-check --asking` (or
            were skipped by `cases --skip`, or failed with no record of the question at all) is left out
            whose run passed, stays live and is brought up to date."""
    E           AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E           assert ['002-bb'] == ['001-aa', '002-bb']
    E       AssertionError: {'refusals': ["001-aa: its skills' cases failed: reopen-drafts, trace in .sdlc/reports/cases-1/traces, which the landing's question never showed: /sdlc-factory:land 001 shows t
    E       assert (1 == 0)
            `PASS` on its tree once brought up: a far-behind one whose checks passed before is listed;
            one not behind whose checks passed is not; one with no passing attempt is."""
            _passed(capsys, moved)
            _passed(capsys, still)
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb', '003-cc', '004-dd'], 'by': 'person', 'base': 'main', ...}
    E       assert ['003-cc'] == ['001-aa', '003-cc']
            """632 R4 (bug 2026-12-27-21): the checks of a far-behind change, passed before the landing,
            _passed(capsys, tree)
    E       AssertionError: {'state': 'begun', 'order': ['001-aa'], 'by': 'person', 'base': 'main', ...}
    E       assert [] == ['001-aa']
    E       AssertionError: {'change': '001-cased', 'worktree': '<tmp>/pytest-of-<user>/pytest-2154/test_a_change_with_cases_still0/host/.claude/workt
    E       assert (False is False and 'cases' in [])
    FAILED tests/test_train.py::test_one_rule_says_whether_a_changes_checks_are_due[True]

### Call 57

Command:
    ! git diff -- plugins/ | grep -nE '^\+.*(if False|settled=True|seen = set\(\)$|in state\["order"\]:|later = ""$|Run `factory.py cases|order: factory.py accept)'
Exit: 0
Output:
    (Bash completed with no output)

### Call 58

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "cases_result or every_change_has_an_unseen or stale_cases or after_begin_is_ejected or still_to_run_after or kept_to_resolve_or_left_out or run_once_after_begin or one_rule_says" tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes tests/test_land.py::test_the_question_is_todays_when_every_changes_cases_are_noted tests/test_land.py::test_a_change_with_cases_still_to_run_is_never_clear tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes tests/test_skills.py::test_land_runs_the_train_unattended
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 16.28s

### Call 59

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes tests/test_land.py::test_the_question_is_todays_when_every_changes_cases_are_noted tests/test_land.py::test_a_change_with_cases_still_to_run_is_never_clear tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes tests/test_skills.py::test_land_runs_the_train_unattended
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 3.55s

### Call 60

Command:
    git grep -n -i -E "cases.{0,60}before (the|its) question|before (the|its) question.{0,60}cases|run before the question" -- README.md docs/ plugins/ AGENTS.md scripts/ evals/ .sdlc/*.md; echo ---; git grep -n -E "accept.{0,40}before .?train --begin|eleven" -- README.md docs/ plugins/ AGENTS.md
Exit: 0
Output:
    docs/REFERENCE.md:1064:named changed. `setup-commit --check`, run before the question, writes nothing and names the
    ---

### Call 61

Command:
    grep -n -i "cases\|accept <NNN>" plugins/factory/skills/land/resume.md plugins/factory/skills/land/steps.md plugins/factory/skills/land/pr.md | head; git grep -n "Writes before a WAIT\|writes before a WAIT" -- docs README.md plugins | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/skills/land/resume.md:86:  for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
    plugins/factory/skills/land/resume.md:110:  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
    plugins/factory/skills/land/resume.md:111:  <NNN>`) as `SKILL.md`'s Step 3 and `cases.md` say, behind the harness's prompt; the cases never run again once run, since each
    plugins/factory/skills/land/steps.md:15:  a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
    plugins/factory/skills/land/steps.md:83:- **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),

### Call 62

Command:
    grep -rln "factory.py cases\|sdlc-factory:land" evals/ 2>/dev/null | head; git diff --stat
Exit: 0
Output:
     AGENTS.md                            |  10 +-
     docs/CONTRIBUTING.md                 |   8 +-
     plugins/factory/README.md            |  21 ++-
     plugins/factory/scripts/factory.py   |   6 +-
     plugins/factory/scripts/landing.py   | 135 +++++++++++++++---
     plugins/factory/scripts/train.py     |  56 ++++++--
     plugins/factory/skills/land/SKILL.md |  47 ++++---
     plugins/factory/skills/land/cases.md |  46 +++---
     tests/test_land.py                   |  94 +++++++++++--
     tests/test_skills.py                 |  64 +++++----
     tests/test_train.py                  | 263 +++++++++++++++++++++++++++++++++++
     11 files changed, 612 insertions(+), 138 deletions(-)

### Call 63

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_short_questions.py tests/test_train_lifecycle.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       assert ['plugins/fac...r acceptance'] == []
    E
    E         Left contains 2 more items, first extra item: "plugins/factory/skills/land/SKILL.md:246: 'its checks', write acceptance checks, or acceptance"
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    1 failed, 750 passed in 76.38s (0:01:16)

### Call 64

Command:
    uv run --group dev pytest -q -n 0 tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E  " | head; grep -n "its checks" plugins/factory/skills/land/SKILL.md plugins/factory/README.md plugins/factory/skills/land/cases.md
Exit: 0
Output:
    E       assert ['plugins/fac...r acceptance'] == []
    E
    E         Left contains 2 more items, first extra item: "plugins/factory/skills/land/SKILL.md:246: 'its checks', write acceptance checks, or acceptance"
    E         Use -v to get more diff
    plugins/factory/skills/land/SKILL.md:246:its tree as it now stands, after the bring-up: for each, in order, its checks through `sdlc.py
    plugins/factory/skills/land/SKILL.md:249:doesn't name needs no run here: its checks passed on the tree that lands.

### Call 65

Command:
    sed -n 243,250p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `/sdlc-factory:land <NNN>`): say each in a line, with why.

    Its `accept` names each change whose acceptance checks are still to run before its commit, read on
    its tree as it now stands, after the bring-up: for each, in order, its checks through `sdlc.py
    accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`. A change it
    doesn't name needs no run here: its checks passed on the tree that lands.

### Call 66

Command:
    uv run --group dev pytest -q -n 0 tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing tests/test_skills.py::test_land_runs_the_train_unattended tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.23s

### Call 67

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py -k "left or begin or eject" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    6 passed in 5.83s

### Call 68

Command:
    git status --short && ls .sdlc/work/632-landing-runs-once-on-the-yes/ && git rev-parse --short HEAD
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/cases.md
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/632-landing-runs-once-on-the-yes/
    checks.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md
    750ee5ac

## Run 2

Session: 7e02dc14-d5c6-41ee-8767-3aa80992b39c
Task: mend
Replaced: 6ea8f62afb1d947e

### Call 1

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "cases_result or every_change_has_an_unseen or stale_cases or after_begin_is_ejected or still_to_run_after or kept_to_resolve_or_left_out or run_once_after_begin or one_rule_says"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 14.09s

### Call 2

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_question_says_cases_not_yet_run_run_after_the_yes tests/test_land.py::test_the_question_is_todays_when_every_changes_cases_are_noted tests/test_land.py::test_a_change_with_cases_still_to_run_is_never_clear tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes tests/test_skills.py::test_land_runs_the_train_unattended
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 3.14s

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 31%]
    ........................................................................ [ 42%]
    ........................................................................ [ 52%]
    ........................................................................ [ 63%]
    ........................................................................ [ 74%]
    ........................................................................ [ 84%]
    ........................................................................ [ 95%]
    .................................                                        [100%]
    681 passed in 15.25s

### Call 4

Command:
    uv run --group dev pytest -q -n 0 tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing tests/test_skills.py::test_land_runs_the_train_unattended tests/test_skills.py::test_the_land_skill_runs_cases_after_the_yes
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.31s

### Call 5

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py -k "left or begin or eject"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 3.50s

### Call 6

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/ tests/test_train.py tests/test_land.py tests/test_skills.py
Exit: 0
Output:
    14 files already formatted

### Call 7

Command:
    uv run --group dev ruff check plugins/factory/scripts/ tests/test_train.py tests/test_land.py tests/test_skills.py
Exit: 0
Output:
    All checks passed!

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py accept 632
Exit: 0
Output:
        },
        {
          "name": "Landing docs",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'shown `to run after your yes` and run after it through `factory.py cases`' \\\n  && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'leaves its cha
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
      "base": "750ee5ac1c0aac30fd61f5b7d0e36ff9c30f5f4e",
      "problems": [],
      "warnings": []
    }

### Call 9

Command:
    ! git diff -- plugins/ | grep -nE '^\+.*(if False|settled=True|seen = set\(\)$|in state\["order"\]:|later = ""$|Run `factory.py cases|order: factory.py accept)'
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    ! git grep -n -i -E "cases.{0,60}before (the|its) question|before (the|its) question.{0,60}cases" -- README.md docs/ plugins/ AGENTS.md scripts/ evals/ .sdlc/*.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    ! git grep -n -E "accept.{0,40}before .?train --begin|eleven" -- README.md docs/ plugins/ AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

## Run 3

Session: 7e02dc14-d5c6-41ee-8767-3aa80992b39c
Task: fix

### Call 1

Command:
    cat .sdlc/work/632-landing-runs-once-on-the-yes/build/round-1.gate.md | tail -60
Exit: 0
Stages: 0 0
Output:
        remote-gate-time 4.616 tests/test_next_up.py
        remote-gate-time 8.577 tests/test_patch_lifecycle.py
        remote-gate-time 25.746 tests/test_patch_round.py
        remote-gate-time 32.737 tests/test_record_lifecycle.py
        remote-gate-time 5.401 tests/test_register_lands.py
        remote-gate-time 12.748 tests/test_release.py
        remote-gate-time 135.269 tests/test_release_pull_request.py
        remote-gate-time 4.978 tests/test_release_units.py
        remote-gate-time 20.397 tests/test_retro_hosts.py
        remote-gate-time 0.417 tests/test_risk.py
        remote-gate-time 21.937 tests/test_round_gate.py
        remote-gate-time 3.970 tests/test_ship_rounds.py
        remote-gate-time 4.574 tests/test_unrun.py
        remote-gate-time 3.684 tests/test_update.py
        ##[error]Process completed with exit code 1.
        The remote gate's failures:
        FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: landing.accept_due reads the state: list it
        FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
        FAILED tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed - AssertionError: n `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `accept` names each change whose acceptance checks are still to run
        Remote gate red (red at gate (1): pytest, gate (3): pytest): run 52100759205

### Call 2

Command:
    grep -n "drop the argument" -B2 -A12 .sdlc/work/632-landing-runs-once-on-the-yes/build/round-1.gate.md | head -40; grep -n "reads the state: list it" -B5 -A10 .sdlc/work/632-landing-runs-once-on-the-yes/build/round-1.gate.md | head -40; sed -n 3388,3405p tests/test_land.py
Exit: 0
Output:
    98-    FAILED tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed - AssertionError: n `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `accept` names each change whose acceptance checks are still to
    99-    Remote gate red (red at gate (1): pytest, gate (3): pytest): run 52100759205

        assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1


    def test_the_land_skill_runs_accept_only_for_checks_not_passed() -> None:
        """308 R11: the land skill's Step 3 runs `accept` only for a change whose checks aren't
        `passed`: the train runs a passed change's checks again as stacked."""
        text = LAND_SKILL.read_text(encoding="utf-8")
        step3 = " ".join(text.split("## Step 3", 1)[1].split("\n## ", 1)[0].split())
        first = step3.split("factory.py accept <NNN>", 1)[0]
        assert "for a change with `checks` not `passed`" in first, first[-400:]


    @needs_uv
    def test_land_question_says_checks_passed(tmp_path, capsys) -> None:
        """308 R11: a change whose checks passed on the build as it stands has each check `passed`,
        shown so under them; with every checked change passed the question says they passed and run
        again as stacked, and `land` needs no `accept` first."""

### Call 3

Command:
    uv run --group dev pytest -q -n 0 tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E " | head -20; grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -A30 tests/test_stage_lifecycle.py | head -45
Exit: 0
Stages: 0 0
Output:
    940-    assert lifecycles.found_in("board", sample, _reads) == {
    941-        "board.key", "board.got", "board.given", "board.called",
    942-    }  # fmt: skip
    943-    named = [name for group in NAMES.values() for name in group.split()]
    944-    lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
    945-    assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
    946-    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
    947-    assert not left, "\n".join(left)
    948-
    949-
    950-@pytest.mark.portable
    951-def test_a_function_names_the_stages_its_entry_says() -> None:
    952-    """R17: the stages each function's source names are its entry's, each entry says what it
    953-    makes of every declared stage, and a function that passes the stage on names none. The reading
    954-    is shown on a sample, through a name given the stage and a collection named."""
    955-    sample = (
    956-        "def direct(rec):\n    return rec['stage'] in ('test', 'ship') and rec['x'] == 'plan'\n"
    957-        "def through(rec):\n    at = rec['stage']\n    return at == 'plan' or at in CLOSED\n"
    958-    )
    959-    shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}

### Call 4

Command:
    grep -n "_land_readiness\|landing\._accept_last\|accept_build\|^READERS\|^RUN_IN_EVERY_STAGE\|^PASSES_ON\|^NAMES" tests/test_stage_lifecycle.py | head -20
Exit: 0
Stages: 0 0
Output:
    342:    return factory.landing._land_readiness(_tree(root), folder, "person")["refusal"] is None
    365:    "landing._land_readiness": ("lands", (1,), _decided, _lands),
    672:READERS = {
    793:RUN_IN_EVERY_STAGE = {
    803:NAMES = {
    831:    ("build test shipped", "plan spike design ship dropped"): "factory.accept_build",
    835:PASSES_ON = {

### Call 5

Command:
    sed -n 793,860p tests/test_stage_lifecycle.py; sed -n 672,690p tests/test_stage_lifecycle.py; grep -n "def test_a_function_names_the_stages_its_entry_says" -A40 tests/test_stage_lifecycle.py | sed -n 10,40p
Exit: 0
Stages: 0 0
Output:
            (("needs-you", "building", "ready"), "test"), (("landing",) * 3, "shipped dropped"),
        )),
    960-    found = {n: _named("board", fn, shared) for n, fn in
    961-             lifecycles.functions("board", sample).items()}  # fmt: skip
    962-    assert found == {"board.direct": ("test", "ship"), "board.through": (
    963-        "plan", "shipped", "dropped")}  # fmt: skip
    964-    functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
    965-    for (says, leaves), group in NAMES.items():
    966-        if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
    967-            wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
    968-        entries = dict.fromkeys(group.split(), tuple(says.split()))
    969-        for name, named in entries.items():
    970-            module = name.split(".")[0]
    971-            got = _named(module, functions[name], scripts[module])
    972-            wrong += [f"{name} names {got}, its entry {named}"] if set(got) != set(named) else []
    973-    for name in PASSES_ON:
    974-        module = name.split(".")[0]
    975-        if got := _named(module, functions[name], scripts[module]):
    976-            wrong.append(f"{name} names {got}: it decides by the stage")
    977-    assert not wrong, "\n".join(wrong)

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:60]); p.write_text(t.replace(old, new))
    fix("tests/test_stage_lifecycle.py", '''        "factory._before_commit factory.cmd_ask sdlc.cmd_gate train._join_refusal"''',
        '''        "factory._before_commit factory.cmd_ask landing.accept_due sdlc.cmd_gate "
            "train._join_refusal"''')
    fix("tests/test_train.py", '''def test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out(
        tmp_path, capsys, monkeypatch
    ) -> None:''', '''def test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out(
        tmp_path, capsys
    ) -> None:''')
    fix("tests/test_land.py", '''    """308 R11: the land skill's Step 3 runs `accept` only for a change whose checks aren't
        `passed`: the train runs a passed change's checks again as stacked."""
        text = LAND_SKILL.read_text(encoding="utf-8")
        step3 = " ".join(text.split("## Step 3", 1)[1].split("\\n## ", 1)[0].split())
        first = step3.split("factory.py accept <NNN>", 1)[0]
        assert "for a change with `checks` not `passed`" in first, first[-400:]''',
    '''    """308 R11, as 632 R2 and R3 run it: the land skill's Step 3 runs `accept` only for a change
        `train --begin`'s `accept` names, its checks not passed on its tree as it stands after the
        bring-up: a change whose checks passed there needs no run, the train running them again as
        stacked."""
        text = LAND_SKILL.read_text(encoding="utf-8")
        step3 = " ".join(text.split("## Step 3", 1)[1].split("\\n## ", 1)[0].split())
        first, after = step3.split("factory.py accept <NNN>", 1)
        assert "Its `accept` names each change whose acceptance checks are still to run" in first
        assert "A change it doesn't name needs no run here" in after, after[:200]''')
    EOF
    uv run --group dev ruff format tests/test_stage_lifecycle.py tests/test_train.py tests/test_land.py && uv run --group dev ruff check tests/test_stage_lifecycle.py tests/test_train.py tests/test_land.py
Exit: 0
Output:
    3 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev pytest -q -n 0 tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed 2>&1 | grep -E "^E |passed|failed" | cut -c1-160
Exit: 0
Stages: 1 0 0
Output:
    __________ test_the_land_skill_runs_accept_only_for_checks_not_passed __________
        def test_the_land_skill_runs_accept_only_for_checks_not_passed() -> None:
            `train --begin`'s `accept` names, its checks not passed on its tree as it stands after the
            bring-up: a change whose checks passed there needs no run, the train running them again as
    E       AssertionError: `. Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it exits before the next. The loop run
    E       assert "A change it doesn't name needs no run here" in "`. Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON whe
    FAILED tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed
    1 failed in 0.60s

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_land_skill_runs_accept_only_for_checks_not_passed tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out tests/test_stage_lifecycle.py::test_a_function_names_the_stages_its_entry_says tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_train.py::test_a_stale_cases_note_of_a_change_with_no_cases_due_leaves_nothing_out tests/test_skills.py::test_land_runs_the_train_unattended
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 4.43s

### Call 9

Command:
    uv run --group dev pytest -q -n 1 tests/test_stage_lifecycle.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................................................               [100%]
    58 passed in 28.63s

### Call 10

Command:
    uv run --group dev ruff check tests/test_stage_lifecycle.py tests/test_train.py tests/test_land.py
Exit: 0
Output:
    All checks passed!

