# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8865783d-771d-4dcf-acb3-57ee7862cf18
Task: build

### Call 1

Command:
    ls .sdlc/work/255-expected-exit-evidence && cat .sdlc/work/255-expected-exit-evidence/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - Evidence is judged only against the session's own record (`session_calls()`, 244), never the
      reply's own `exit:` lines or copied output.
    - A cited command the record never ran still fails, `!` or not. An expected-exit form must never
      let an unrun command pass.
    - `factory_records.py`'s copies stay pinned to `factory.py`'s, if this touches any parsing
      they copy.

    ## Open questions

    - Should an `expect: <n>` note on the evidence line be accepted too, for a check whose success is
      a specific exit other than 1, or is `!` enough?
    - Should a stop that a mend can't fix (`rerun` reading the same report) say so and stop asking
      for reruns? That's a separate seed, if anyone wants it.
    ?? .sdlc/work/255-expected-exit-evidence/
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 2

Command:
    grep -n -A8 -E "2026-11-22-12|2026-11-22-29|2026-12-04-6\b|2026-12-04-29" .sdlc/work/inbox.md | head -80; ls .sdlc/work/255-expected-exit-evidence/runs
Exit: 0
Output:
    601:## [2026-12-04-6] [nit] `requirement_items()`'s docstring says an item ends at a heading, but the loop stops only at a blank line or a new item, so a `#` line with no blank line before it is read as part of the item
    602-
    603-Raised by the security review of 241-requirements-the-factory-checks, round 1: plugins/factory/scripts/factory.py:1986: `requirement_items()`'s docstring says an item ends at a heading, but the loop stops only at a blank line or a new i
    604-
    605-Theme: robustness
    606-Paths: plugins/factory/scripts/factory.py
    607-Cost: S
    608-Value: med
    609-Raised by: 241-requirements-the-factory-checks (contract)
    --
    758:## [2026-12-04-29] [bug] The evidence check refuses a builder's command whose non-zero exit was the expected answer
    759-
    760-`evidence_problems()` (`plugins/factory/scripts/factory.py`) reports "its last run exited <n>" for any command the builder or the resolver cites whose last run exited non-zero, the case 249 widened to a cited part of a chained command.
    761-
    762-Severity: med
    763-Paths: plugins/factory/scripts/factory.py, plugins/factory/agents/builder.md
    764-Introduced by: 244-evidence-from-transcript
    765-Theme: factory
    766-Origin: host
    builder.sessions

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; grep -n -E "def (evidence_problems|command_parts|_part_run|session_calls|read_evidence|is_read|cmd_ask|requirement_items|_nit_path)\b|RUNS_THE_CHANGE|def again|_nit_path\(" $F
Exit: 0
Output:
    376:RUNS_THE_CHANGE = ("behaviour",)
    1816:def is_read(command: str) -> bool:
    1858:def read_evidence(text: str, where: str) -> list[str]:
    1903:EVIDENCE_ROLES = ("builder", "resolver", *RUNS_THE_CHANGE)
    1994:    if m.group(4) and m.group(4) not in RUNS_THE_CHANGE:
    2088:def command_parts(command: str) -> list[tuple[str, str]]:
    2163:def _part_run(calls: list[dict], key: str) -> tuple[dict, int | None] | None:
    2180:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    2217:            elif role in RUNS_THE_CHANGE:
    2232:        elif call["exit"] and role not in RUNS_THE_CHANGE:
    2367:def requirement_items(text: str) -> list[dict]:
    2988:def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
    3626:            path = _nit_path(role, text)
    3629:                     if path and _nit_path(role, n["text"]) == path]  # fmt: skip
    3674:def _nit_path(role: str, text: str) -> str | None:
    5709:def session_calls(stdout: str) -> list[dict] | None:
    6174:    if role in RUNS_THE_CHANGE:
    6183:        f"only the builder and {', '.join(RUNS_THE_CHANGE)} owe evidence; a reviewer, the approver "

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1810,1910p $F; echo ----; sed -n 2040,2250p $F
Exit: 0
Output:
                problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")
            elif call["exit"] and role not in RUNS_THE_CHANGE:
                problems.append(f"{where}: `{shown}`: its last run exited {call['exit']}")
        if not citing:
            problems.append(f"{where}'s `{EVIDENCE}` cites no command (`$ <command>`)")
        return problems


    def write_evidence_record(
        root: Path, folder: Path, target: Path, session: str, task: str, calls: list[dict]
    ) -> Path:
        """Append run `k`'s section to the record of the reply at `target`, through `_own_folder()`
        and `_placeholders()`, each credential redacted (`redacted_calls()`), vouched for before it is
        written. Raises OSError when it can't: no
        record for that reply, or one already there the script didn't write, which it never vouches
        for by adding to it."""
        path = evidence_record(folder, target)
        if path is None:
            raise OSError(f"{target.relative_to(folder).as_posix()} has no evidence record")
        before = path.read_text(encoding="utf-8") if path.is_file() else ""

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; grep -n "ECHO_EXIT_RE" $F | head; grep -n "ECHO_EXIT_RE = " -A6 $F; grep -rn "evidence_problems\|_part_run\|command_parts" plugins/factory/scripts/factory_records.py scripts/factory_records.py 2>/dev/null | head; grep -ln "evidence_problems" tests/
Exit: 0
Output:
    2057:    (`ECHO_EXIT_RE`) dropped, so a citation with or without it names the same call (R3, R8), and
    2059:    return " ".join(ECHO_EXIT_RE.sub("", _redacted(command)).split())
    2169:        parts = command_parts(ECHO_EXIT_RE.sub("", call["command"]))
    5693:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    5715:    `ECHO_EXIT_RE` takes the last `exit:` line of its output (R3). A sub-agent's calls (a
    5769:    if call["exit"] == 0 and ECHO_EXIT_RE.search(call["command"]):
    5693:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    5694-
    5695-
    5696-def _result_text(content: object) -> str:
    5697-    """A `tool_result`'s content as text: a string as it is, a list of blocks as its text blocks
    5698-    joined by a newline, anything else empty."""
    5699-    if isinstance(content, str):
    tests/test_evidence_record.py

### Call 6

Command:
    grep -n "^def \|^from\|^import\|^[A-Z_]* = " tests/test_evidence_record.py | head -80
Exit: 0
Output:
    389:def test_evidence_records_are_no_round_report_or_review(tmp_path) -> None:
    429:def factory_records_of(folder: Path) -> list[Path]:
    441:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    445:def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    462:def test_read_evidence_has_one_caller() -> None:
    479:TYPED = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
    482:def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:
    495:def test_a_command_never_run_is_named(tmp_path) -> None:
    527:def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    545:def test_a_citation_matches_whole_commands_and_the_last_run_wins(tmp_path) -> None:
    569:OLD = [
    578:def test_without_a_record_the_old_rules_apply(tmp_path) -> None:
    601:AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"
    605:def test_the_evidence_prompts_ask_for_citations() -> None:
    620:FIXTURES = Path(__file__).resolve().parent / "fixtures"
    624:def test_a_call_splits_into_its_parts() -> None:
    644:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    649:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    675:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    710:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:

### Call 7

Command:
    sed -n 429,470p tests/test_evidence_record.py; sed -n 495,620p tests/test_evidence_record.py; sed -n 640,710p tests/test_evidence_record.py
Exit: 0
Output:
            assert _parted(tmp_path, cited, [chain]) == [], cited
        red_chain = {**chain, "exit": 1}
        assert "doesn't tell" in _parted(tmp_path, "ruff check a.py", [red_chain])[0]
        after = _call("cd wt; ./check.sh", 2)
        assert _parted(tmp_path, "./check.sh", [after]) == [
            "build/round-1.md: `./check.sh`: its last run exited 2"
        ]
        assert "doesn't tell" in _parted(tmp_path, "cd wt", [after])[0], "only the last speaks"
        tail = _call("make || true && ./check.sh", 0)
        assert _parted(tmp_path, "./check.sh", [tail]) == []
        assert "doesn't tell" in _parted(tmp_path, "make", [tail])[0]
        mixed = _call("a && ./check.sh; b", 0)
        assert "doesn't tell" in _parted(tmp_path, "./check.sh", [mixed])[0]
        exact = _call("./check.sh", 0)
        assert _parted(tmp_path, "./check.sh", [exact, _call("./check.sh | tail", 0)]) == [], (
            "a run of the whole command is judged first"
        )


    def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:

### Call 8

Command:
    F=plugins/factory/scripts/factory.py; sed -n 2367,2400p $F; echo ----; sed -n 2988,3005p $F; echo ----; sed -n 3600,3640p $F; sed -n 3674,3690p $F
Exit: 0
Output:
                m = LEAD_RE.match(said)
                if not m:
                    item.update(disposition="minor", reason=NO_PATH_REASON)
    def _nit_path(role: str, text: str) -> str | None:
        """The path a nit's text leads with (`LEAD_RE`), its pass taken off first; None without one."""
        m = LEAD_RE.match(finding_pass(role, text)[1])
        return m.group(1) if m else None


    def finding_section(n: int, item: dict) -> str:
        """One agent finding as findings.md's `## F<n>. [rank] [pass] title` section: its title the
        text after its lead, to the first sentence's end; its whole line below; `Evidence:` its
        leading `path[:line]`, else the review file it is in."""
        pass_, text = finding_pass(item["role"], item["text"])
        kind = item.get("kind", "round")
        where = f"reviews/{kind}-{item['round']}/{item['role']}.md"
        m = LEAD_RE.match(text)
        evidence = (m.group(1) + (f":{m.group(2)}" if m.group(2) else "")) if m else where
        title = first_sentence(m.group(3) if m else text).strip() or text
        which = "landing round" if kind == "land" else "round"

### Call 9

Command:
    grep -rn "requirement_items\|def _nit_path" --include=*.py . | grep -v "^./.claude" | head -20; grep -n "Evidence" plugins/factory/agents/builder.md plugins/factory/agents/resolver.md
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py
    plugins/factory/agents/resolver.md:57:**End it with `## Evidence`:** every command a claim above rests on, each on a `$ ` line, written
    plugins/factory/agents/resolver.md:63:## Evidence
    plugins/factory/agents/builder.md:211:**End it with `## Evidence`:** every command a claim above rests on (the tests you ran, anything
    plugins/factory/agents/builder.md:218:## Evidence

### Call 10

Command:
    grep -rn "requirement_items" scripts plugins tests | head; sed -n 205,235p plugins/factory/agents/builder.md; sed -n 50,80p plugins/factory/agents/resolver.md
Exit: 0
Output:
    ## What you return

    For each file: what you took from each side and why; where both sides changed the same code, how
    you combined them; and anything you couldn't keep, with which spec it leaves short. Then anything
    you noticed and left alone.

    **End it with `## Evidence`:** every command a claim above rests on, each on a `$ ` line, written
    exactly as you ran it, with no `exit:` line and no copied output. The script reads each command's
    exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    last stage's.

    ```
    ## Evidence

    $ uv run pytest -q tests/test_drafts.py
    ```

    Claim no result this section doesn't cite. The script stops the run on a reply without this
    section, and on a cited command you never ran, or whose last run failed or has no exit.

### Call 11

Command:
    grep -rln "move_spec\|requirement_items" tests; grep -n "def test.*move\|def test.*requirement" tests/*.py | head
Exit: 0
Output:
    tests/test_base_ci.py:371:def test_the_cache_is_moved_into_place_whole(tmp_path, gh, monkeypatch) -> None:
    tests/test_archive.py:224:def test_close_fills_the_changes_own_issue_then_removes_the_folder(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:916:def test_a_change_already_mirrored_is_only_removed(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1279:def test_target_none_still_removes_the_folder(tmp_path, gh, capsys) -> None:
    tests/test_autopilot.py:1147:def test_autopilot_never_moves_a_requirement(tmp_path, capsys, monkeypatch) -> None:
    tests/test_autopilot.py:1382:def test_take_markers_moves_both_markers_out_of_the_env(tmp_path, monkeypatch, given) -> None:
    tests/test_adoption.py:135:def test_a_repo_moved_off_the_old_folder_numbers_on_from_its_history(tmp_path: Path) -> None:
    tests/test_board.py:217:def test_a_change_built_by_hand_moves_on_as_its_branch_and_review_do(repo) -> None:
    tests/test_board.py:257:def test_a_green_gate_moves_a_hand_built_card_to_ready_until_an_edit(repo, capsys, stage) -> None:
    tests/test_board.py:3467:def test_a_parked_card_sits_at_the_gate_and_moves_to_needs_you_past_its_deadline(repo) -> None:

### Call 12

Command:
    grep -rln "Verification" tests/*.py | head; grep -n "def test.*verification\|def test.*Verification\|def test.*spec_move\|moved" tests/test_factory*.py | head
Exit: 0
Output:
    tests/test_autopilot.py
    tests/test_factory_loop.py
    tests/test_preflight.py
    tests/test_factory_depth.py:227:    no default this change moved reaches it, at either tier."""
    tests/test_factory_loop.py:281:    assert out["next"] == "stop" and out["head_moved"] is True
    tests/test_factory_loop.py:383:    """R3: a call that can't see a HEAD move never removes a HEAD-moved stop."""
    tests/test_factory_loop.py:392:    """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun."""
    tests/test_factory_loop.py:410:    root = _change(tmp_path / "moved")
    tests/test_factory_loop.py:1548:# ---------------------------------------------------------------- a requirement moved (241)
    tests/test_factory_loop.py:1567:    "- R2 (moved by D1), the person's to check: The drafts list reads well on a phone, judged by "
    tests/test_factory_loop.py:1613:    """241 R9: a decided move whose requirement stands unmoved names `move` before any gate or
    tests/test_factory_loop.py:1614:    review, naming the decision and the requirement; once moved, the run goes on."""
    tests/test_factory_loop.py:1671:        "./check.sh\n```\n\n- R2 (moved by D1), the person's to check: The drafts list reads well "

### Call 13

Command:
    sed -n 1548,1612p tests/test_factory_loop.py; grep -n "^from\|^import" tests/test_factory_loop.py
Exit: 0
Output:
        ],
        ids=["person", "any-case", "open", "default", "autopilot", "superseded", "keep", "other"],
    )
    def test_only_the_persons_answer_moves_a_requirement(tmp_path, ledger, moves) -> None:
        """241 R8: a blocking line ticked with the person's `move R<n> to Verification` answer, and
        nothing else: never autopilot's, an open line, a default or a superseded one."""
        root = _move_run(tmp_path, ledger)
        found = factory.move_answers(factory.read_ledger(root / ".sdlc" / "work" / NAME))
        assert [d["id"] for d in found] == moves, found


    @pytest.mark.portable
    def test_a_decided_move_names_the_move_step(tmp_path, capsys) -> None:
    8:from __future__ import annotations
    10:import copy
    11:import inspect
    12:import re
    13:from pathlib import Path
    15:import pytest
    16:from factory_helpers import (

### Call 14

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 255: an expected non-zero exit

    ABSENT = 'git grep -n "old-name" -- docs'


    def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
        """255: a citation led by `! ` passes when the record's last run of the command without it
        exited non-zero, or of the command with it exited 0, and fails on any other exit; one never
        run, or run with no exit, still fails, `!` or not."""
        cited = f"! {ABSENT}"
        for runs in ([_call(ABSENT, 1)], [_call(f'{ABSENT}; echo "exit: $?"', 1, "exit: 1")],
                     [_call(cited, 0)], [_call(cited, 1), _call(ABSENT, 1)]):  # fmt: skip
            for role in ("builder", "resolver"):
                assert _parted(tmp_path, cited, runs, role) == [], (runs, role)
        assert _parted(tmp_path, cited, [_call(ABSENT, 0, "docs/a.md:3:old-name")]) == [
            f"build/round-1.md: `{cited}`: its last run exited 0, where `!` expects a non-zero exit"
        ], "a match that remains fails"
        assert _parted(tmp_path, cited, [_call(ABSENT, 1), _call(cited, 1)]) == [
            f"build/round-1.md: `{cited}`: its last run exited 1"
        ], "a negated run is judged by its own exit, and the last run wins"
        assert _parted(tmp_path, cited, [_call(ABSENT, 1), _call(ABSENT, 0)])[0].endswith(
            "its last run exited 0, where `!` expects a non-zero exit"
        )
        assert _parted(tmp_path, cited, [_call("git grep -n other -- docs", 1)]) == [
            f"build/round-1.md: `{cited}`: the session never ran it; it ran "
            "`git grep -n other -- docs`"
        ], "an expected exit never lets an unrun command pass"
        assert _parted(tmp_path, cited, [_call(ABSENT, None, why="it ran in the background")]) == [
            f"build/round-1.md: `{cited}`: its last run has no exit (it ran in the background)"
        ]
        assert _parted(tmp_path, ABSENT, [_call(ABSENT, 1)]) == [
            f"build/round-1.md: `{ABSENT}`: its last run exited 1"
        ], "with no `!`, the exit rule stands"
        assert _parted(tmp_path, ABSENT, [_call(cited, 0)])[0].endswith("the session never ran it; "
                                                                        f"it ran `{cited}`")  # fmt: skip


    def test_a_negated_citation_of_a_part(tmp_path) -> None:
        """255: a `! ` citation run bare as a part of a call expects that part's own exit non-zero,
        where the call's exit tells it (`_part_exit()`); a `! ` part run negated is judged as any
        part; a behaviour check's rule is left as it was."""
        cited = f"! {ABSENT}"
        after = _call(f"cd wt; {ABSENT}", 1)
        assert _parted(tmp_path, cited, [after]) == []
        assert _parted(tmp_path, cited, [{**after, "exit": 0}]) == [
            f"build/round-1.md: `{cited}`: its last run exited 0, where `!` expects a non-zero exit"
        ]
        piped = _call(f"{ABSENT} | head -3", 0)
        assert "doesn't tell" in _parted(tmp_path, cited, [piped])[0]
        negated = _call(f"cd wt && {cited}", 0)
        assert _parted(tmp_path, cited, [negated]) == []
        assert "doesn't tell" in _parted(tmp_path, cited, [{**negated, "exit": 1}])[0]
        assert _parted(tmp_path, cited, [_call(ABSENT, 0)], "behaviour") == []
    EOF
    grep -n "def test_the_evidence_prompts_ask_for_citations" tests/test_evidence_record.py
Exit: 0
Output:
    605:def test_the_evidence_prompts_ask_for_citations() -> None:

### Call 15

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_negated_citation_expects_a_non_zero_exit tests/test_evidence_record.py::test_a_negated_citation_of_a_part tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading 2>&1 | tail -15
Exit: 0
Output:
    E       AssertionError: {'R1': 'Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.', 'R2': 'The drafts list reads w...3 of 4. ### Later Not an item.', 'R3': 'A draft older than 30 days is gone, and `test_old_draft
    E       assert {'R1': 'Savin...f one stays.'} == {'R1': 'Savin...f one stays.'}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'R2': 'The drafts list reads well on a phone, judged by eye at 375 pixels wide, #3 of 4. ### Later Not an item.'} != {'R2': 'The drafts list reads well on a phone, judged by eye at 375 pixels wide, #3 of 4.'}
    E         Use -v to get more diff

    tests/test_factory_loop.py:1582: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_negated_citation_expects_a_non_zero_exit
    FAILED tests/test_evidence_record.py::test_a_negated_citation_of_a_part - ass...
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    FAILED tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading - Ass...
    4 failed in 2.34s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_negated_citation_expects_a_non_zero_exit tests/test_evidence_record.py::test_a_negated_citation_of_a_part 2>&1 | grep -E "^E  " | head -6
Exit: 0
Output:
    E               AssertionError: ([{'command': 'git grep -n "old-name" -- docs', 'exit': 1, 'why': None, 'output': ''}], 'builder')
    E               assert ['build/round...never ran it'] == []
    E
    E                 Left contains one more item: 'build/round-1.md: `! git grep -n "old-name" -- docs`: the session never ran it'
    E                 Use -v to get more diff
    E       assert ['build/round...never ran it'] == []

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old_doc_start = 'def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:'
    helper = '''NEGATED = "! "


    def _expected_run(
        calls: list[dict], key: str
    ) -> tuple[dict | None, tuple[dict, int | None] | None, bool]:
        """The record's last run of citation `key` (255): `(call, part, flip)`, `call` the last call
        run whole as `key`, else None and `part` the last call with `key` as a part, as `_part_run()`
        gives it, else None. A citation led by `NEGATED` expects the command after it to exit
        non-zero, so it matches a run of that command too, `flip` True when the run found is one:
        whichever of the two ran last, a whole run judged before a part."""
        bare = key.removeprefix(NEGATED).strip() if key.startswith(NEGATED) else None
        keys = {key: False, **({bare: True} if bare else {})}
        for call in reversed(calls):
            flip = keys.get(_command_key(call["command"]))
            if flip is not None:
                return call, None, flip
        order = {id(call): i for i, call in enumerate(calls)}
        found = [(run, keys[k]) for k in keys if (run := _part_run(calls, k)) is not None]
        if not found:
            return None, None, False
        part, flip = max(found, key=lambda x: order[id(x[0][0])])
        return None, part, flip


    def _flipped(exit: int, flip: bool) -> str | None:
        """What's wrong with a run that exited `exit`, `flip` when its citation expects non-zero
        (`_expected_run()`): None when it did what was expected."""
        if flip:
            return None if exit else "its last run exited 0, where `!` expects a non-zero exit"
        return f"its last run exited {exit}" if exit else None


    '''
    assert s.count(old_doc_start) == 1
    s = s.replace(old_doc_start, helper + old_doc_start)

    old = '''    resolver only where that call's exit tells the part's (`_part_exit()`). With no record it can
        trust, `read_evidence()`'s rules apply as before (R9). Each problem starts with the reply's
        path."""'''
    new = '''    resolver only where that call's exit tells the part's (`_part_exit()`). A citation led by `! `
        expects a non-zero exit of the command after it, which the builder may have run bare or
        negated (`_expected_run()`, 255). With no record it can trust, `read_evidence()`'s rules apply
        as before (R9). Each problem starts with the reply's path."""'''
    assert s.count(old) == 1
    s = s.replace(old, new)

    old = '''        key = _command_key(command)
            call = last.get(key)
            if call is None and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            shown = " ".join(command.split())
            part = _part_run(calls, key) if call is None else None
            if part is not None:
                call, known = part
                whole = " ".join(call["command"].split())
                if call["exit"] is None:
                    problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")
                elif role in RUNS_THE_CHANGE:
                    continue
                elif known is None:
                    problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                    "exit doesn't tell for it: run it on its own")  # fmt: skip
                elif known:
                    problems.append(f"{where}: `{shown}`: its last run exited {known}")
                continue
            if call is None:
                first = key.split()[0] if key else ""
                alike = [k for k in dict.fromkeys(reversed(last)) if k.split()[:1] == [first]]
                ran = f"; it ran {', '.join(f'`{k}`' for k in alike[:3])}" if alike else ""
                problems.append(f"{where}: `{shown}`: the session never ran it{ran}")
            elif call["exit"] is None:
                problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")
            elif call["exit"] and role not in RUNS_THE_CHANGE:
                problems.append(f"{where}: `{shown}`: its last run exited {call['exit']}")'''
    new = '''        key = _command_key(command)
            call, part, flip = _expected_run(calls, key)
            if call is None and part is None and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            shown = " ".join(command.split())
            if part is not None:
                call, known = part
                whole = " ".join(call["command"].split())
                if call["exit"] is None:
                    problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")
                elif role in RUNS_THE_CHANGE:
                    continue
                elif known is None:
                    problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                    "exit doesn't tell for it: run it on its own")  # fmt: skip
                elif wrong := _flipped(known, flip):
                    problems.append(f"{where}: `{shown}`: {wrong}")
                continue
            if call is None:
                first = key.removeprefix(NEGATED).split()[:1]
                alike = [k for k in dict.fromkeys(reversed(last))
                         if k.removeprefix(NEGATED).split()[:1] == first]  # fmt: skip
                ran = f"; it ran {', '.join(f'`{k}`' for k in alike[:3])}" if alike else ""
                problems.append(f"{where}: `{shown}`: the session never ran it{ran}")
            elif call["exit"] is None:
                problems.append(f"{where}: `{shown}`: its last run has no exit ({call['why']})")
            elif role not in RUNS_THE_CHANGE and (wrong := _flipped(call["exit"], flip)):
                problems.append(f"{where}: `{shown}`: {wrong}")'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -15
Exit: 0
Output:
                assert 'echo "exit: $?"' not in text and "exit: <n>" not in text, name
                assert "\nexit: 0" not in (AGENTS / name).read_text(encoding="utf-8"), name
                for said in ("exactly as you ran it", "no `exit:` line and no copied output",
                             "from your session itself", "unpiped"):  # fmt: skip
                    assert said in text, (name, said)
                if name != "reviewer-behaviour.md":
    >               assert "whose success is a non-zero exit" in text, name  # 255
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E               AssertionError: builder.md
    E               assert 'whose success is a non-zero exit' in "--- name: builder description: Plans and implements one change in its own worktree, from its approved spec (or a Tier...is no `$ ` line: say so in the report above, with the hook

    tests/test_evidence_record.py:617: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    1 failed, 26 passed in 8.86s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    add = ('A check whose success is a non-zero exit, as a check that something is gone, you run and '
           'cite negated, `! git grep -n "<old name>" -- docs`: it passes when nothing matches and '
           'fails while a match remains.')
    p = Path("plugins/factory/agents/builder.md"); s = p.read_text()
    old = """refused) and one whose last run failed; so cite what your claims rest on, and say a failure you
    meant to see (a test red before its fix) in the report above. A command"""
    new = """refused) and one whose last run failed; so cite what your claims rest on, and say a failure you
    meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated, `! git grep -n "<old name>" --
    docs`: it passes when nothing matches and fails while a match remains. A command"""
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    p = Path("plugins/factory/agents/resolver.md"); s = p.read_text()
    old = """Claim no result this section doesn't cite. The script stops the run on a reply without this
    section, and on a cited command you never ran, or whose last run failed or has no exit."""
    new = old + """ A check
    whose success is a non-zero exit, as a check that something is gone, you run and cite negated,
    `! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    remains."""
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.07s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/builder.md"); s = p.read_text()
    old = """meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated, `! git grep -n "<old name>" --
    docs`: it passes when nothing matches and fails while a match remains. A command"""
    new = """meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated,
    `! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    remains. A command"""
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    sed -n 223,235p plugins/factory/agents/builder.md
Exit: 0
Output:
    Claim no result this section doesn't cite: "the suite passes" with no `$` line for it is a claim,
    not a result. The script checks each cited command against your session's last run of it, and
    stops the run on one you never ran, one whose last run has no exit (run in the background, or
    refused) and one whose last run failed; so cite what your claims rest on, and say a failure you
    meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated,
    `! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    remains. A command a hook refused never
    ran, so it is no `$ ` line: say so in the report above, with the hook's message. A report without
    this section stops the run too.

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/agents/builder.md"); s = p.read_text()
    old = """remains. A command a hook refused never
    ran, so it is no `$ ` line: say so in the report above, with the hook's message. A report without
    this section stops the run too."""
    new = """remains. A command a hook refused never ran, so it is no `$ ` line: say so in the report above,
    with the hook's message. A report without this section stops the run too."""
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    grep -rn "hook refused never" tests | head -3; git diff --stat
Exit: 0
Output:
     plugins/factory/agents/builder.md  |  8 ++++--
     plugins/factory/agents/resolver.md |  5 +++-
     plugins/factory/scripts/factory.py | 58 ++++++++++++++++++++++++++++++--------
     tests/test_evidence_record.py      | 58 ++++++++++++++++++++++++++++++++++++++
     tests/test_factory_loop.py         | 16 +++++++++++
     5 files changed, 129 insertions(+), 16 deletions(-)

### Call 21

Command:
    grep -n "^ITEM_START_RE\|^REQ_ITEM_RE\|^HEADING_RE\|^[A-Z_]*HEADING[A-Z_]* = re" plugins/factory/scripts/factory.py
Exit: 0
Output:
    327:REQ_ITEM_RE = re.compile(r"^(\s*(?:\d+\.\s+|[-*]\s+)?(\*\*)?(R\d+)\.(?(2)\*\*)?)\s*(.*)$")
    329:ITEM_START_RE = re.compile(r"^\s*(?:\d+\.\s|[-*]\s|(?:\*\*)?R\d+\.)")

### Call 22

Command:
    sed -n 322,332p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # A Tier 2 requirement moved to the spec's Verification (241), on the person's answer to the
    # builder's round-1 blocking decision, which starts `move R<n> to Verification` in any case:
    # `move` edits `spec.md` (`move_spec()`), and the spec itself is the record of it.
    MOVE_ANSWER_RE = re.compile(r"^move (R\d+) to verification\b", re.I)
    # A requirement's first line in `## Requirements`: a list marker and `**` may come before `R<n>.`.
    REQ_ITEM_RE = re.compile(r"^(\s*(?:\d+\.\s+|[-*]\s+)?(\*\*)?(R\d+)\.(?(2)\*\*)?)\s*(.*)$")
    # A line that starts another item, any list marker or a requirement's id, ending the one before.
    ITEM_START_RE = re.compile(r"^\s*(?:\d+\.\s|[-*]\s|(?:\*\*)?R\d+\.)")
    MOVED = "Moved to Verification by D"
    MOVED_LINE_RE = re.compile(r"^- R\d+ \(moved by D\d+\), ")
    # What a builder report and a behaviour check end with: each command its claims rest on

### Call 23

Command:
    grep -rn "ITEM_START_RE" plugins scripts tests | grep -v "^.*:329:" ; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = 'ITEM_START_RE = re.compile(r"^\\s*(?:\\d+\\.\\s|[-*]\\s|(?:\\*\\*)?R\\d+\\.)")\n'
    assert s.count(old) == 1
    s = s.replace(old, old + '# A Markdown heading of any level, which ends an item too.\nHEADING_LINE_RE = re.compile(r"^ {0,3}#{1,6}(?:\\s|$)")\n')
    old = "        while j < end and lines[j].strip() and not ITEM_START_RE.match(lines[j]):\n"
    assert s.count(old) == 1
    s = s.replace(old, """        while j < end and lines[j].strip() and not ITEM_START_RE.match(lines[j]):
                if HEADING_LINE_RE.match(lines[j]):
                    break
    """)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading 2>&1 | tail -2
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2418:        while j < end and lines[j].strip() and not ITEM_START_RE.match(lines[j]):
    .                                                                        [100%]
    1 passed in 0.15s

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = """        while j < end and lines[j].strip() and not ITEM_START_RE.match(lines[j]):
                if HEADING_LINE_RE.match(lines[j]):
                    break
    """
    new = """        while j < end and lines[j].strip() and not (
                ITEM_START_RE.match(lines[j]) or HEADING_LINE_RE.match(lines[j])
            ):
    """
    assert s.count(old) == 1; s = s.replace(old, new)
    old = "    until a blank line, a line starting another item, or a heading.\"\"\""
    assert s.count(old) == 1
    s = s.replace(old, "    until a blank line, a line starting another item, or a heading of any level.\"\"\"")
    p.write_text(s)
    EOF
    sed -n 3020,3036p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if built.get(d["id"], 0) > (int(raised.group(1)) if raised else 0):
                continue
            found.append({"id": d["id"], "source": d["source"], "question": d["text"]})
        return found


    def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
        """What the person has to decide on a change at `stage: test`, for `/sdlc-factory:decide`,
        writing nothing: the approver's `decision`; `items`, every open ledger line in id order, each
        with the reply that raised it (`reply_path()`), its question, its options (the default first;
        none on a ledger from before them), why the default was chosen, and the approver's reason for
        escalating it from the current `decision.md` (`escalated`), or for carrying it
        to the landing (`confirm`, a READY's `- CONFIRM:` line); and `settled`, the defaults the
        approver settled, with its reasons; a `look` line replies to `decision.md`. `gate` is each
        `gate` reason of the current decision, whether a green hand gate cleared it
        (`hand_gate_state()`), and the record's path; None with none; and `autopilot`, each line
        autopilot answered (`DECIDED_AUTOPILOT`), its id, kind, question and answer. A run still

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = """    escalating it from the current `decision.md` (`escalated`), or for carrying it
        to the landing (`confirm`, a READY's `- CONFIRM:` line); and `settled`, the defaults the
        approver settled, with its reasons; a `look` line replies to `decision.md`. `gate` is each
        `gate` reason of the current decision, whether a green hand gate cleared it
        (`hand_gate_state()`), and the record's path; None with none; and `autopilot`, each line
        autopilot answered (`DECIDED_AUTOPILOT`), its id, kind, question and answer. A run still
        building asks its own, so any other stage is refused.
    """
    new = """    escalating it from the current `decision.md` (`escalated`), or for carrying it to the landing
        (`confirm`, a READY's `- CONFIRM:` line); and `settled`, the defaults the approver settled,
        with its reasons; a `look` line replies to `decision.md`. `gate` is each `gate` reason of the
        current decision, whether a green hand gate cleared it (`hand_gate_state()`), and the record's
        path; None with none; and `autopilot`, each line autopilot answered (`DECIDED_AUTOPILOT`), its
        id, kind, question and answer. A run still building asks its own, so any other stage is
        refused.
    """
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    sed -n 3036,3050p plugins/factory/scripts/factory.py
Exit: 0
Output:
        id, kind, question and answer. A run still building asks its own, so any other stage is
        refused.

        With `answered`, the ids the person just answered, comma-separated (never their words), it
        also says `next`: `decide` while any line is open; `rebuild` when an answer (a look's aside)
        isn't `KEPT_ANSWER`, so the build doesn't follow it, or one that is kept a default the build
        never made (`unbuilt`, `unbuilt_defaults()`, listed with any `next`), `then` naming how
        (`/sdlc-factory:build NNN` for an ESCALATE, `/sdlc:ship NNN` for a READY, which `restart`
        refuses); `gate` while a
        `gate` reason isn't cleared, `then` `sdlc.py gate NNN`; `ship` otherwise. An id that isn't a
        decided line is refused."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        stage = frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get("stage")

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = """    (`/sdlc-factory:build NNN` for an ESCALATE, `/sdlc:ship NNN` for a READY, which `restart`
        refuses); `gate` while a
        `gate` reason isn't cleared, `then` `sdlc.py gate NNN`; `ship` otherwise. An id that isn't a
        decided line is refused.\"\"\""""
    new = """    (`/sdlc-factory:build NNN` for an ESCALATE, `/sdlc:ship NNN` for a READY, which `restart`
        refuses); `gate` while a `gate` reason isn't cleared, `then` `sdlc.py gate NNN`; `ship`
        otherwise. An id that isn't a decided line is refused.\"\"\""""
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    grep -n "path = _nit_path(role, text)" -B14 -A8 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    3652-        last, nit = latest[(role, text)]
    3653-        later = [r for r in built if r["complete"] and r["round"] > last and role in r["reviews"]]
    3654-        if nit["cost"] is None:
    3655-            item.update(disposition="minor", reason=NIT_REASON)
    3656-            continue
    3657-        item.update(theme=nit["theme"], cost=nit["cost"], value=nit["value"])
    3658-        if nit["value"] == "high":
    3659-            item.update(rank="important", disposition="recorded", reason=HIGH_REASON, note=True)
    3660-        elif nit["cost"] == "L":
    3661-            item.update(disposition="recorded", reason=IDEA_REASON, note=True)
    3662-        elif later:
    3663:            path = _nit_path(role, text)
    3664-            again = [r["round"] for r in later
    3665-                     for n in r["reviews"][role].get("nits") or []
    3666-                     if path and _nit_path(role, n["text"]) == path]  # fmt: skip
    3667-            if again:
    3668-                item.update(disposition="minor", reason=REPEAT_REASON.format(round=again[-1]))
    3669-            else:
    3670-                item.update(disposition="fixed", reason=FIXED_REASON)
    3671-        elif nit["value"] == "low":

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = """    built = [r for r in rounds if r.get("kind", "round") == "round"]
        filed = 0
    """
    new = """    built = [r for r in rounds if r.get("kind", "round") == "round"]
        nit_paths: dict[str, list[tuple[int, str | None]]] = {}  # each role's nits' paths, by round
        filed = 0
    """
    assert s.count(old) == 1; s = s.replace(old, new)
    old = """            path = _nit_path(role, text)
                again = [r["round"] for r in later
                         for n in r["reviews"][role].get("nits") or []
                         if path and _nit_path(role, n["text"]) == path]  # fmt: skip
    """
    new = """            if role not in nit_paths:
                    nit_paths[role] = [(r["round"], _nit_path(role, n["text"])) for r in built
                                       if r["complete"] and role in r["reviews"]
                                       for n in r["reviews"][role].get("nits") or []]  # fmt: skip
                path = _nit_path(role, text)
                again = [rnd for rnd, at in nit_paths[role] if rnd > last and path and at == path]
    """
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -rln "REPEAT_REASON\|FIXED_REASON" tests | head
Exit: 0
Output:
    tests/test_factory_loop.py

### Call 28

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_loop.py 2>&1 | tail -3; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py; uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py
Exit: 1
Output:
         -         while j < end and lines[j].strip() and not (
         -             ITEM_START_RE.match(lines[j]) or HEADING_LINE_RE.match(lines[j])
    2420 +         while (
    2421 +             j < end
    2422 +             and lines[j].strip()
    2423 +             and not (ITEM_START_RE.match(lines[j]) or HEADING_LINE_RE.match(lines[j]))
    2424 |         ):
         |

    unformatted: File would be reformatted
       --> tests/test_evidence_record.py:749:73
        |
    748 |     assert _parted(tmp_path, cited, [_call("git grep -n other -- docs", 1)]) == [
        -         f"build/round-1.md: `{cited}`: the session never ran it; it ran "
        -         "`git grep -n other -- docs`"
    749 +         f"build/round-1.md: `{cited}`: the session never ran it; it ran `git grep -n other -- docs`"
    750 |     ], "an expected exit never lets an unrun command pass"
        |

    2 files would be reformatted, 1 file already formatted

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py"); s = p.read_text()
    old = '''    assert _parted(tmp_path, cited, [_call("git grep -n other -- docs", 1)]) == [
            f"build/round-1.md: `{cited}`: the session never ran it; it ran "
            "`git grep -n other -- docs`"
        ], "an expected exit never lets an unrun command pass"'''
    new = '''    other = "git grep -n other -- docs"
        assert _parted(tmp_path, cited, [_call(other, 1)]) == [
            f"build/round-1.md: `{cited}`: the session never ran it; it ran `{other}`"
        ], "an expected exit never lets an unrun command pass"'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    assert _parted(tmp_path, ABSENT, [_call(cited, 0)])[0].endswith("the session never ran it; "
                                                                        f"it ran `{cited}`")  # fmt: skip
    '''
    new = '''    unrun = _parted(tmp_path, ABSENT, [_call(cited, 0)])
        assert unrun[0].endswith(f"the session never ran it; it ran `{cited}`"), unrun
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py && git diff plugins/factory/scripts/factory.py | head -150
Exit: 0
Output:
         writing nothing: the approver's `decision`; `items`, every open ledger line in id order, each
         with the reply that raised it (`reply_path()`), its question, its options (the default first;
         none on a ledger from before them), why the default was chosen, and the approver's reason for
    -    escalating it from the current `decision.md` (`escalated`), or for carrying it
    -    to the landing (`confirm`, a READY's `- CONFIRM:` line); and `settled`, the defaults the
    -    approver settled, with its reasons; a `look` line replies to `decision.md`. `gate` is each
    -    `gate` reason of the current decision, whether a green hand gate cleared it
    -    (`hand_gate_state()`), and the record's path; None with none; and `autopilot`, each line
    -    autopilot answered (`DECIDED_AUTOPILOT`), its id, kind, question and answer. A run still
    -    building asks its own, so any other stage is refused.
    +    escalating it from the current `decision.md` (`escalated`), or for carrying it to the landing
    +    (`confirm`, a READY's `- CONFIRM:` line); and `settled`, the defaults the approver settled,
    +    with its reasons; a `look` line replies to `decision.md`. `gate` is each `gate` reason of the
    +    current decision, whether a green hand gate cleared it (`hand_gate_state()`), and the record's
    +    path; None with none; and `autopilot`, each line autopilot answered (`DECIDED_AUTOPILOT`), its
    +    id, kind, question and answer. A run still building asks its own, so any other stage is
    +    refused.

         With `answered`, the ids the person just answered, comma-separated (never their words), it
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_evidence_record.py. Call Read before editing.]

### Call 30

Command:
    grep -rn -i "last run exited\|last run failed\|exited non-zero" plugins/factory/README.md docs README.md 2>/dev/null | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    grep -rn -i "evidence" plugins/factory/README.md | head
Exit: 0
Output:
    plugins/factory/README.md:112:  nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate and
    plugins/factory/README.md:290:  `## Evidence`: each command its claims rest on, cited as `$ <command>`, exactly as it ran it.
    plugins/factory/README.md:292:  session ran from its own stream (`session_calls()`) into the reply's evidence record
    plugins/factory/README.md:293:  (`build/round-<N>.evidence.md` and its kin), each call's command, its real exit and its output's
    plugins/factory/README.md:307:  follows prose is read where it stands (`opening()`). A reply without its evidence, or holding
    plugins/factory/README.md:438:  build/round-<N>.md            the builder's reports, each ending with its ## Evidence
    plugins/factory/README.md:439:  build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
    plugins/factory/README.md:441:                                build/round-<N>.behaviour.evidence.md and build/land-<n>…

### Call 32

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............................                                             [100%]
    28 passed in 48.00s

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 255
Exit: 0
Output:
    ........................................................................ [ 71%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 79%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ....................................
    Command did not complete within its 600s timeout and was moved to the background (ID: bax51p043). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/88657

### Call 34

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/8865783d-771d-4dcf-acb3-57ee7862cf18/tasks/bax51p043.output; for i in $(seq 100); do grep -qE "passed|failed|error" "$O" && break; sleep 5; done; tail -c 1500 "$O"
Exit: 0
Output:
    ................ [ 69%]
    ........................................................................ [ 71%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 79%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ....................................

### Call 35

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/8865783d-771d-4dcf-acb3-57ee7862cf18/tasks/bax51p043.output; for i in $(seq 110); do grep -qE " passed| failed|stopped" "$O" && break; sleep 5; done; tail -c 2500 "$O"; ps aux | grep -c "[p]ytest"
Exit: 0
Output:
    ........................................................................ [ 69%]
    ........................................................................ [ 71%]
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 79%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    .....................................s5

### Call 36

Command:
    ps -o pid,etime,command -ax | grep -E "[p]ytest|[c]heck.sh|[c]laude plugin" | cut -c1-220
Exit: 0
Output:
    92103       05:20 bash ./check.sh
    92332       05:19 uv run --quiet --group dev pytest -q -n 18
    92342       05:19 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/pytes
    98882       02:08 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-1796371390343-3beluc.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUB
    98895       02:08 uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_findings.py tests/test_preflight.py tests/test_ship_ledger.py tests/test_modules.py
    98920       02:08 <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions/.venv/bin/python <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions/.

### Call 37

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/8865783d-771d-4dcf-acb3-57ee7862cf18/tasks/bax51p043.output; head -c 1500 "$O"; echo; grep -n -v "^\.*\s*\[" "$O" | head -30
Exit: 0
Output:
    ........................................................................ [ 16%]
    ........................................................................ [ 17%]
    ........................................................................ [ 19%]
    ........................................................................ [ 21%]
    ........................................................................ [ 22%]
    ........................................................................ [ 24%]
    ........................................................................ [ 25%]
    ..............................................................
    1:255-expected-exit-evidence: waiting for a gate slot (1 of 1 in use)
    2:All checks passed!
    3:350 files already formatted
    4:bringing up nodes...
    5:bringing up nodes...
    6:
    7:.....................................................s...s............ss [  1%]
    8:.........s.................................................s....s....s.. [  3%]
    9:.....s......s.s................s......s.s....ss....ss....s.............. [  4%]
    10:.........................................s..s.s.ss.ss.s................. [  6%]
    26:...................ss................................................... [ 32%]
    68:.....................................s.

### Call 38

Command:
    cat check.sh; O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/8865783d-771d-4dcf-acb3-57ee7862cf18/tasks/bax51p043.output; sed -n 60,75p "$O"
Exit: 0
Output:
    uv run --quiet --group dev ruff format --check .
    # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core. The summary's `skipped`
    # count is expected: the pairs of board states that can't overlap, and the `browser` tests on a
    # machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}"
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    .....................................s.

### Call 39

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/8865783d-771d-4dcf-acb3-57ee7862cf18/tasks/bax51p043.output; for i in $(seq 110); do grep -qE " passed| failed|rror" "$O" && break; pgrep -f "bash ./check.sh" >/dev/null || break; sleep 5; done; tail -c 3000 "$O" | grep -v "^\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\.\." 
Exit: 0
Output:
    (Bash completed with no output)

### Call 40

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/8865783d-771d-4dcf-acb3-57ee7862cf18/tasks/bax51p043.output; tail -c 600 "$O"; echo; pgrep -fl "check.sh"
Exit: 0
Output:
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 94%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    .....................................s..
    92103 bash ./check.sh

### Call 41

Command:
    ps -o pid,ppid,etime,command -ax | awk '$2!=1' | grep -E "255-expected" | grep -v grep | cut -c1-250 | head -30
Exit: 0
Output:
    76014 74728       15:33 claude -p Change folder: .sdlc/work/255-expected-exit-evidence. Worktree: <path-to-clone>/.claude/worktrees/255-expected-exit-evidence. Build it: plan.md first (Tier 2), then the code, test fi
    92342 92332       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/pytest -q -n 18
    92456 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92472 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92483 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92500 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92516 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92532 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92548 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92566 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92592 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92614 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92637 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92658 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92683 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92711 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92731 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92749 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92771 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    92779 92342       05:37 <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))

### Call 42

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-255-expected-exit-evidence/8865783d-771d-4dcf-acb3-57ee7862cf18/tasks/bax51p043.output; for i in $(seq 110); do pgrep -f "bash ./check.sh" >/dev/null || break; sleep 5; done; tail -c 1200 "$O"
Exit: 0
Output:
    sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 43

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

