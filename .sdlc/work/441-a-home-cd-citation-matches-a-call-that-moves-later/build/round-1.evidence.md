# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cf512d70-d49f-4bfc-8507-d6c1e91ed3d1
Task: build

### Call 1

Command:
    ls .sdlc/work/441-*/ && cat .sdlc/work/441-*/intent.md .sdlc/work/441-*/spec.md .sdlc/work/441-*/plan.md; cat .sdlc/work/441-*/decisions.md 2>/dev/null
Exit: 1
Output:
    intent.md
    runs
    (eval):1: no matches found: .sdlc/work/441-*/spec.md
    (eval):1: no matches found: .sdlc/work/441-*/decisions.md

### Call 2

Command:
    cat .sdlc/work/441-*/intent.md; ls -R .sdlc/work/441-*/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    `_call()`. Cover these cases:
    - 436's shape is satisfied, as a whole match;
    - the same rest cited as a part of a longer call is still refused;
    - a call after one that moved with no reset line is still refused;
    - a `!`-led citation of a whole home call that moves still expects its non-zero exit.

    Update the factory README's or `evidence.py`'s module docstring line on leading `cd` citations if
    it states the all-moves-home rule.

    ## Open questions

    - None the build can't settle: the rule for where the session is after a call stays as 322 and 337
      set it.
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    ?? .sdlc/work/441-a-home-cd-citation-matches-a-call-that-moves-later/
    ade7ec0a File 2026-12-18-11
    61fb6173 Close 435-flag-a-factory-change-idle-at-a-supervisor-step
    5bccb1f4 Flag a factory change left idle at a supervisor step

### Call 3

Command:
    grep -n "_home_calls\|_home_cd\|def \|at_home\|moves" plugins/factory/scripts/evidence.py | head -80; wc -l plugins/factory/scripts/evidence.py
Exit: 0
Output:
    936:def _refused(call: dict) -> bool:
    951:def _hook_refused(call: dict) -> bool:
    964:def _reads_a_file(command: str) -> bool:
    979:def _refused_why(refusals: list[dict], key: str, rest: str | None, name: str) -> str | None:
    981:    led by a `cd` home, the `rest` after it (`_home_cd()`), whole or as a part, as
    992:def _ran_in(calls: list[dict], key: str, own: str, name: str) -> bool:
    994:    the rest of it at home (`_home_cd()`, `_home_calls()`)."""
    998:    rest = _home_cd(key, {own, BARE_CLONE})
    1001:    call, part, _ = _expected_run(_home_calls(calls, own), rest, name)
    1005:def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
    1019:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1066:    def lookup(key: str) -> tuple:
    1071:        rest = _home_cd(key, cited_home) if call is None and part is None else None
    1073:            found = _expected_run(_home_calls(calls, own), rest, folder.name)
    1144:def write_evidence_record(
    1190:def _result_text(content: object) -> str:
    1203:def session_calls(stdout: str) -> list[dict] | None:
    1257:def _not_executed(events: list[dict]) -> set[str]:
    1276:def _read_result(call: dict, block: dict) -> None:
        1297 plugins/factory/scripts/evidence.py

### Call 4

Command:
    sed -n 40,60p plugins/factory/scripts/evidence.py; sed -n 470,575p plugins/factory/scripts/evidence.py; sed -n 855,895p plugins/factory/scripts/evidence.py; sed -n 975,1100p plugins/factory/scripts/evidence.py
Exit: 0
Output:
            written = _command_key(command)
            key, rest, call, part, flip, why = lookup(written)
            # 402: matching nothing as written, a citation is read once with `\\` as `\`.
            if call is None and part is None and why is None and _undoubled(written) != written:
                undone = lookup(_undoubled(written))
                if undone[2:4] != (None, None) or undone[5] is not None:
                    key, rest, call, part, flip, why = undone
            unrun = call is None and part is None
            if unrun and why is None and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            shown = " ".join(command.split())
            if why is not None:
                problems.append(f"{where}: `{shown}`: {CITED_REFUSED} ({why}): run it again in a "
                                "response of its own, with no other call beside it")  # fmt: skip
                continue
            if part is not None:
                call, known, piped = part
                whole = " ".join(call["command"].split())
                if _hook_refused(call):

### Call 5

Command:
    grep -n "def _in_tree\|def _call\|def test_a_cd\|def _problems\|def _write_record\|def _evidence" tests/test_evidence_record.py
Exit: 75
Output:
    441-a-home-cd-citation-matches-a-call-that-moves-later: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 6

Command:
    grep -n "def _in_tree\|def _call\b\|def _call(\|def test_a_cd\|def test_a_cd_home_after" tests/test_evidence_record.py
Exit: 0
Output:
    664:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    1350:def test_a_cd_into_the_session_s_own_checkout_is_satisfied(tmp_path) -> None:
    1368:def _in_tree(tmp_path, cited: str, calls: list[dict]) -> list[str]:
    1387:def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    1407:def test_a_cd_elsewhere_still_has_to_have_run(tmp_path) -> None:
    1820:def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:

### Call 7

Command:
    sed -n 660,680p tests/test_evidence_record.py; sed -n 1340,1430p tests/test_evidence_record.py; sed -n 1815,1880p tests/test_evidence_record.py
Exit: 0
Output:
        # Round 1, test: R3 for a citation led by a `cd` home.
        found = _tree_runs(tmp_path, home, [_call(PYTEST, None, why=NO_VERDICT)])
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        assert factory.evidence.CITED_NEVER_RAN not in found[0], found


    @pytest.mark.portable
    def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:
        """322 R8: the builder's and the behaviour check's prompts each say to run a command they
        will cite in a response of its own, and to run a refused one again that way."""
        for name in ("builder.md", "reviewer-behaviour.md"):
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert "in a response of its own" in text, name
            assert "refused before it started" in text, name


    # ---------------------------------------------------------------- 337: a copied reply

    DIFF = "git diff"
    READ = f"cd <path-to-clone>/.sdlc/work/{NAME} && cat intent.md; ls spec.md"

### Call 8

Command:
    sed -n 1790,1820p tests/test_evidence_record.py; grep -n "^ABSENT\|^NO_VERDICT\|def _parted" tests/test_evidence_record.py; grep -n "all-moves\|every move\|names home\|_home_calls" plugins/factory/README.md plugins/factory/scripts/*.py | grep -v "evidence.py:5[3-6]"
Exit: 0
Output:
        _in_tree(tmp_path, "true", [_call("true", 0)])
        tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
        folder = tree / ".sdlc" / "work" / NAME
        path = folder / "build" / "round-1.md"
        path.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        record = factory.evidence.evidence_record(folder, path)
        record.unlink()
        for k, calls in enumerate(runs, 1):
            factory.evidence.write_evidence_record(tree, folder, path, f"s-{k}", "build", calls)
        return factory.evidence.evidence_problems(tree, folder, path, "builder")


    def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:
    1047:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    1128:ABSENT = 'git grep -n "old-name" -- docs'
    1522:NO_VERDICT = (
    plugins/factory/scripts/evidence.py:49:at home (`_home_calls()`): each `## Run` starts there, a call that moves elsewhere leaves it, where
    plugins/factory/scripts/evidence.py:994:    the rest of it at home (`_home_cd()`, `_home_calls()`)."""
    plugins/factory/scripts/evidence.py:1001:    call, part, _ = _expected_run(_home_calls(calls, own), rest, name)
    plugins/factory/scripts/evidence.py:1073:            found = _expected_run(_home_calls(calls, own), rest, folder.name)

### Call 9

Command:
    sed -n 1040,1060p tests/test_evidence_record.py
Exit: 0
Output:
        assert "the session never ran it" in _parted(tmp_path, "python3 other.py", [call])[0]
        assert "the session never ran it" in _parted(tmp_path, "import json", [call])[0], (
            "a body line is no part of its own"
        )


    def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
        rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
        return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n$ {cited}\n", calls, role=role)


    def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
        """249: a citation that is one stage of a pipeline or one command of a chain in a call the
        session ran counts as run, for a behaviour check whatever the call's exit; one in no call is
        still never run, and a part of a call with no exit still has none."""
        calls = [
            _call('grep -n "own\\|code" autopilot.py | head -30', 0),
            _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
            _call("cat gate.md | head -12; ls build", 0),
            _call("uv run pytest -q t.py | tail -3", None, why="it ran in the background"),

### Call 10

Command:
    sed -n 894,935p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    # A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.
    CITED_COPIED = (
        "the session ran none of what it cites, and the reply repeats the one it replaced: run each "
        "command in this session and cite those runs"
    )


    # The harness's words for a Bash call it refused before the command started (322 R1), each the
    # start of the call's `why` as a record writes it: an auto mode classifier's denial
    # (`tests/fixtures/stream-bash-calls.jsonl`) and its no-verdict for a call sent beside others
    # (2026-12-08-19). Only these: an unknown wording stays a run with no exit (`CITED_NO_EXIT`).
    REFUSED_BEFORE_RUN = (
        "Permission for this action was denied by the Claude Code auto mode classifier",
        "The server-side auto mode classifier gave no verdict",
    )
    # The start `session_calls()` gives the `why` of a call its stream marks as never executed (424):
    # a `permission_denied` event for its id, or a `non_execution_kind` on its result's
    # `tool_result_meta`, whatever the result's own words, which follow it
    # (`tests/fixtures/stream-powershell-calls.jsonl`'s call pwsh couldn't parse).
    NOT_EXECUTED = "Claude Code never ran it: "

### Call 11

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "moves_later or still_refuses_a_part" 2>&1 | tail -15
Exit: 0
Output:
            behaviour check, in the main checkout or a worktree; a `!` before it still expects non-zero."""
            _change(tmp_path)
            cited = f"cd <path-to-clone> && {SCRATCH}"
            for role in ("builder", "behaviour"):
    >           assert _parted(tmp_path, cited, [_call(SCRATCH, 0)], role) == [], role
    E           AssertionError: builder
    E           assert ['build/round...never ran it'] == []
    E
    E             Left contains one more item: 'build/round-1.md: `cd <path-to-clone> && S=$PWD/scripts/sdlc.py; D=$(mktemp -d); cd $D && git init -q && uv run --script $S setup-commit`: the session never ran it'
    E             Use -v to get more diff

    tests/test_evidence_record.py:1877: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cd_home_matches_a_whole_call_that_moves_later
    1 failed, 1 passed, 86 deselected in 1.95s

### Call 12

Command:
    grep -n "    return home$" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    578:    return home

### Call 13

Command:
    grep -n "_expected_run(_home_calls" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1026:    call, part, _ = _expected_run(_home_calls(calls, own), rest, name)
    1098:            found = _expected_run(_home_calls(calls, own), rest, folder.name)

### Call 14

Command:
    sed -n 1014,1020p plugins/factory/scripts/evidence.py; grep -rn "_home_calls" plugins tests | grep -v "evidence.py"
Exit: 0
Output:
        return None


    def _ran_in(calls: list[dict], key: str, own: str, name: str) -> bool:
        """Whether `calls` ran citation `key`, whole, as a part, or, for one led by a `cd` home, as
        the rest of it at home (`_home_cd()`, `_home_calls()`)."""
        call, part, _ = _expected_run(calls, key, name)
    tests/test_modules.py:226:    "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open",

### Call 15

Command:
    sed -n 200,260p tests/test_modules.py
Exit: 0
Output:
        "_park", "busy_of", "busy_line", "park_fields", "park_text", "read_park", "capped_park",
        "park_now", "_gate_busy", "cmd_park",
        "cmd_ready", "ready",
    }  # fmt: skip

    # 338 R1: what a change waits on, the overlap measure, the hold's record and question, and its
    # release and command.
    HOLDING_NAMES = {
        "waits_on", "dep_states", "_change_trees", "change_texts",
        "named_paths", "named_symbols", "symbol_spans", "_md_spans", "_string_after", "_code_spans",
        "_hunks", "overlap_of", "_names_span", "_tracked",
        "held", "held_record", "held_approves", "held_question", "wait_text", "_measure_text",
        "wait_lines",
        "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
        "set_depends", "_id_key",
    }  # fmt: skip

    # 338 R3: the hold's neighbours that stay in `factory.py`, each called from outside the seam.
    HOLD_STAYS = {
        "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "gate_dependents",

### Call 16

Command:
    sed -n 44,62p plugins/factory/scripts/evidence.py; grep -n "cd.*home\|leading .cd\|_home_cd" plugins/factory/README.md
Exit: 0
Output:
    so it never borrows a run in the main checkout or another change's worktree.

    A `cd` home (305, 322). A citation no call ran as written, led by `cd <dir> && ` with `<dir>`
    the session's own checkout (`_own_checkout()`: its path as the record writes it, or a bare
    `<path-to-clone>`), is judged as the rest of its chain (`_home_cd()`) against the calls that ran
    at home (`_home_calls()`): each `## Run` starts there, a call that moves elsewhere leaves it, where
    a recorded bare `<path-to-clone>` is the main checkout alone, so a worktree's session that ran
    there left home, and the harness's `Shell cwd was reset to <own>` as a call's last line of output
    (`CWD_RESET`), or a move only home, brings it back. A move with no reset line keeps it away. A
    `cd` into any other directory still has to have run.

    A move inside the checkout (337, D1). A call that exited non-zero, made at home, whose every move
    is home or plainly inside the checkout (`_inside()`: a path under it, or a relative one with no
    `..` part, no leading `~` or `-`, no `$`, backtick, backslash or `:` drive, and no other
    checkout's `.claude/worktrees/`), leaves the session at home: every committed record shows such a
    call's move never carrying into the next, as 327's `cd <own>/.sdlc/work/<name> && cat …; ls
    spec.md` didn't. The call itself still didn't run at home. The same move in a call that exited 0,
    or with no exit, or whose non-zero exit is only an echoed one (`; echo "exit: $?"`, the shell call
    itself exiting 0), takes the session away as before:
    614:  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home

### Call 17

Command:
    sed -n 610,620p plugins/factory/README.md
Exit: 75
Output:
    441-a-home-cd-citation-matches-a-call-that-moves-later: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 18

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
Exit: 1
Output:
        _change(tmp_path)
    tests/factory_helpers.py:95: in _change
        root.mkdir(parents=True)
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = PosixPath('<tmp>/pytest-of-<user>/pytest-2006/test_a_cd_home_matches_a_whole0/repo')
    mode = 511, parents = True, exist_ok = False

        def mkdir(self, mode=0o777, parents=False, exist_ok=False):
            """
            Create a new directory at this given path.
            """
            try:
    >           os.mkdir(self, mode)
    E           FileExistsError: [Errno 17] File exists: '<tmp>/pytest-of-<user>/pytest-2006/test_a_cd_home_matches_a_whole0/repo'

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileExistsError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cd_home_matches_a_whole_call_that_moves_later
    1 failed, 240 passed in 43.52s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 59%]
    ........................................................................ [ 89%]
    .........................                                                [100%]
    241 passed in 43.98s

### Call 20

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
Exit: 75
Output:
    441-a-home-cd-citation-matches-a-call-that-moves-later: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 21

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

## Run 2

Session: cf512d70-d49f-4bfc-8507-d6c1e91ed3d1
Task: fix

### Call 1

Command:
    grep -v "^\s*$" .sdlc/work/441-*/build/round-1.gate.md | grep -iE "FAIL|Error|assert|^#|would|exit" | head -40
Exit: 75
Output:
    441-a-home-cd-citation-matches-a-call-that-moves-later: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 2

Command:
    grep -n '"later"' tests/*.py
Exit: 75
Output:
    441-a-home-cd-citation-matches-a-call-that-moves-later: the machine's slots stayed short for 301s, so the command didn't run

### Call 3

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_rework_hands_the_builder_its_cheap_nits
Exit: 75
Output:
    441-a-home-cd-citation-matches-a-call-that-moves-later: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_rework_hands_the_builder_its_cheap_nits
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 36.43s

### Call 5

Command:
    uv run --group dev ruff check tests/test_factory_loop.py && uv run --group dev ruff format --check tests/test_factory_loop.py
Exit: 75
Output:
    441-a-home-cd-citation-matches-a-call-that-moves-later: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 6

Command:
    uv run --group dev ruff check tests/test_factory_loop.py && uv run --group dev ruff format --check tests/test_factory_loop.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

