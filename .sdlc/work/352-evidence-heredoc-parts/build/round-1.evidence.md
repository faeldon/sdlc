# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1b4518d2-ce69-4840-a727-a88977db068e
Task: build

### Call 1

Command:
    ls .sdlc/work/352-evidence-heredoc-parts && cat .sdlc/work/352-evidence-heredoc-parts/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `<<<` here-strings keep whatever reading they have today.

    ## Open questions

    - Should a heredoc's body lines ever match a citation on their own? (Proposed: no; only with the
      command that opens it.)

    ## Approach

    Teach `command_parts()` to read a heredoc instead of giving up: at an unquoted `<<WORD` or
    `<<-WORD` (quoted or not, `HEREDOC_RE`), note the delimiter, and when the current line ends, carry
    on through the body to the line that is exactly the delimiter (tab-stripped for `<<-`), keeping all
    of it in the current part; then split as usual after it. A heredoc with no closing line returns the
    whole command, as today. Update the docstring's *Parts of a call* to say a heredoc is split around,
    not refused. Add the tests above, including an `evidence_problems()` case built from 344's or
    348's shape: a `cat > x <<'EOF' … EOF` then `python3 x` call, cited as two commands, read as run.
    ?? .sdlc/work/352-evidence-heredoc-parts/
    5d65179e Retire 2026-12-13-1
    a4ef4e68 Close 350-landing-fix-in-own-folder
    82cc9a00 A landing fix to the change's own documents counts as a fix

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py && grep -n "HEREDOC\|def command_parts\|Parts of a call\|263\|heredoc" plugins/factory/scripts/evidence.py && grep -rln "command_parts" tests plugins scripts
Exit: 0
Output:
        1093 plugins/factory/scripts/evidence.py
    76:Parts of a call (249, 263). A citation no call ran whole counts as run when it is one stage of a
    78:quotes respected; a substitution, subshell, heredoc or background `&` never split), but for the
    86:Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
    534:HEREDOC_RE = re.compile(r"<<(-?)\s*(['\"]?)([A-Za-z_][\w.-]*)\2")
    539:    (263): a `\\` ending it, a `'` or `"` quote not yet closed, by the quote rules
    540:    `command_parts()` applies, or an unquoted `<<WORD` heredoc whose body no line `WORD` has
    561:            elif m := HEREDOC_RE.match(line, i):
    574:    quote or a heredoc not yet closed, 263). None when the reply has no `## Evidence`."""
    597:def command_parts(command: str) -> list[tuple[str, str]]:
    602:    open quote, a substitution, a subshell, a heredoc, a `&` that runs in the background, a `|&`,
    655:    call (263): set by a part ahead of it that runs whatever came before (every separator up to
    672:    `set -o pipefail` on for it (`_pipefail()`), so the call's exit never tells its own (263)."""
    686:    Under `set -o pipefail` (`_pipefail()`, 263), every stage of a pipeline is read as its last,
    713:    all (263): `(call, known, piped)`, `known` the
    740:    """The record's latest run of citation `key` (255, 263): `(call, part, flip)`, `call` the last
    882:    run and a telling part run is the one judged (263). A citation led by `! `
    tests/test_evidence_record.py
    tests/test_modules.py
    plugins/factory/scripts/evidence.py

### Call 3

Command:
    grep -n "def _command_key" -A25 plugins/factory/scripts/evidence.py && grep -n "command_parts\|heredoc\|<<" tests/test_evidence_record.py | head -60 && grep -n "command_parts" tests/test_modules.py
Exit: 0
Output:
    423-    worktree, `<path-to-clone>/.claude/worktrees/<name>`. One way only: a citation that spells
    424-    out a worktree names only that worktree's runs, and another change's worktree is never its."""
    425-    if not name or not BARE_CLONE_RE.search(key):
    426-        return [key]
    427-    return [key, BARE_CLONE_RE.sub(f"<path-to-clone>/.claude/worktrees/{name}", key)]
    428-
    429-
    430-# A citation's leading `cd <dir> && ` (305), and every `cd`, `pushd` or `popd` a call runs, at its
    431-# start or after a separator or an opening subshell.
    270:        {"command": "cat <<'EOF' > a.txt\n## not a heading\n\nEOF", "exit": 0, "why": None,
    843:    parts = factory.evidence.command_parts
    853:    for whole in ("echo 'open | x", "a $(b | c)", "a `b | c`", "(a | b)", "cat <<EOF | x",
    1015:    """263: a citation whose quote or heredoc is still open at a line's end reads on until it
    1018:    heredoc = "cat <<'EOF' > a.txt\none $x\n## not a heading\nEOF"
    1020:    calls = [_call(PROBE, 0), _call(heredoc, 0), _call(single, 0), _call("git status", 0)]
    1022:    for cited in (PROBE, indented, heredoc, single, "cat <<-EOF\n\tx\n\tEOF"):
    1025:                        [*calls, _call("cat <<-EOF\n\tx\n\tEOF", 0)])  # fmt: skip
    1043:    assert factory.evidence.cited_commands('## Evidence\n\n$ cat <<< "x"\n$ ls\n') == [
    1044:        'cat <<< "x"',
    225:    "command_parts",

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "heredoc" 2>&1 | tail -15
Exit: 0
Output:
            call = _call(f"{written}\n{run}", 0)
            reply = f"Done.\n\n## Evidence\n\n$ {written}\n$ {run}\n"
            found = _judged(tmp_path, "reviews/round-1/behaviour.md", reply, [call], role="behaviour")
    >       assert found == [], found
    E       AssertionError: ["reviews/round-1/behaviour.md: `cat > /tmp/probe.py <<'EOF' import json print(json.dumps({1: 2})) EOF`: the session n...you ran, or name the file in prose", 'reviews/round-1/behaviour.md: `python3 /tmp/probe.py`: th
    E       assert ['reviews/rou...never ran it'] == []
    E
    E         Left contains 2 more items, first extra item: "reviews/round-1/behaviour.md: `cat > /tmp/probe.py <<'EOF' import json print(json.dumps({1: 2})) EOF`: the session ne...) EOF python3 /tmp/probe.py`; if you read it with Read, it is n
    E         Use -v to get more diff

    tests/test_evidence_record.py:891: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc - a...
    FAILED tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run
    2 failed, 62 deselected in 0.95s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -15
Exit: 0
Output:
    ................................................................         [100%]
    64 passed in 50.12s

### Call 6

Command:
    grep -rn "heredoc\|<<" plugins/factory/README.md docs/*.md plugins/factory/agents/*.md agents/*.md 2>/dev/null | grep -i "heredoc" | head; sed -n 215,235p tests/test_modules.py
Exit: 0
Output:
        "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
        "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",
        "REPLY_RE", "RECORD_EXIT_RE", "REDACTED", "SECRET_NAME", "SECRET_SHAPES",
        "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
        "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
        "write_evidence_record", "REPLACED", "RUN_FIELD_RE", "record_runs", "citations_digest",
        "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
        "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open",
        "cited_commands",
        "command_parts",
        "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
        "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
        "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
        "CITED_REFUSED", "CITED_COPIED", "REFUSED_BEFORE_RUN", "_refused", "_refused_why",
        "_ran_in", "_copied",
        "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",
        "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
    }  # fmt: skip

    # 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.

### Call 7

Command:
    sed -n 236,275p tests/test_modules.py | grep -n "EVIDENCE_NAMES" ; grep -n "EVIDENCE_NAMES" tests/test_modules.py
Exit: 0
Output:
    215:EVIDENCE_NAMES = {
    331:        EVIDENCE_NAMES,
    419:        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    554:    test_the_named_code_lives_in_its_module(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES)

### Call 8

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_evidence_record.py -k "evidence or heredoc or named_code"
Exit: 0
Output:
    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed, 124 deselected in 32.02s

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 10

Command:
    grep -ln "evidence_problems\|<<'EOF'\|<<EOF" tests/*.py
Exit: 0
Output:
    tests/test_evidence_record.py
    tests/test_factory_agent.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_round_tests.py

### Call 11

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_land.py tests/test_round_tests.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 17%]
    ........................................................................ [ 34%]
    ........................................................................ [ 51%]
    ........................................................................ [ 68%]
    ........................................................................ [ 85%]
    .............................................................            [100%]
    421 passed in 246.57s (0:04:06)

