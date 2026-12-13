# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 472a0999-d200-4839-a7f6-e6252f318bd8
Task: review

### Call 1

Command:
    ls -R .sdlc/work/352-evidence-heredoc-parts && git log --oneline -8 && git status --short
Exit: 0
Output:
    .sdlc/work/352-evidence-heredoc-parts/runs:
    arbiter.sessions
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    5d65179e Retire 2026-12-13-1
    a4ef4e68 Close 350-landing-fix-in-own-folder
    82cc9a00 A landing fix to the change's own documents counts as a fix
    903714a7 Close 345-surface-supervised-calls
    705fc76e The retrospective never calls a command unused when it runs where no record shows it
    77047417 Close 349-train-tests-in-process
    7589aa36 The train and landing tests run their steps in-process
    e5853e5d File 2026-12-13-2
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/352-evidence-heredoc-parts/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/.sdlc/work/352-evidence-heredoc-parts && cat intent.md build/round-2.gate.md reviews/round-1/behaviour.md build/round-2.md; ls; cat decisions.md checks.md 2>/dev/null
Exit: 1
Output:
    **Runs:**
    - Before the fix, both heredoc tests failed for the expected reason: the call stayed whole.
    - `tests/test_evidence_record.py`: 64 passed.
    - `test_modules.py`, `test_factory_agent.py`, `test_land.py` and `test_round_tests.py`: 564 passed.
    - `ruff check` and `ruff format --check` are clean on both changed files.

    Nothing is left in `notes.md`.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_evidence_record.py
    $ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
    $ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory_agent.py tests/test_land.py tests/test_round_tests.py
    build
    intent.md
    reviews
    runs

### Call 3

Command:
    git diff; sed -n 480,800p plugins/factory/scripts/evidence.py
Exit: 0
Output:
                    untelling = untelling or (call, None, piped)
        return untelling


    NEGATED = "! "


    def _expected_run(
        calls: list[dict], key: str, name: str | None = None
    ) -> tuple[dict | None, tuple[dict, int | None, bool] | None, bool]:
        """The record's latest run of citation `key` (255, 263): `(call, part, flip)`, `call` the last
        call run whole as `key` and `part` None, or `call` None and `part` the last call with `key` as
        a part, as `_part_run()` gives it, whichever ran later; a part whose exit the call doesn't
        tell never outranks a whole run, and is found only when no whole run is. A citation led by
        `NEGATED` expects the command after it to exit non-zero, so it matches a run of that command
        too, `flip` True when the run found is one. A bare `<path-to-clone>` in it may stand for
        change `name`'s own worktree too (`_cloned()`, 300)."""
        bare = key.removeprefix(NEGATED).strip() if key.startswith(NEGATED) else None
        keys = {k: False for k in _cloned(key, name)}
        keys.update({k: True for k in (_cloned(bare, name) if bare else [])})

### Call 4

Command:
    mkdir -p /tmp/sdlc352-behaviour-r2 && cat > /tmp/sdlc352-behaviour-r2/probe.py <<'PY'
    import importlib.util, subprocess, sys
    sys.dont_write_bytecode = True
    s = importlib.util.spec_from_file_location("ev", sys.argv[1])
    ev = importlib.util.module_from_spec(s)
    s.loader.exec_module(ev)
    W = "cat > x.py <<'EOF'"
    B = "\nprint('ran-x')\nEOF"
    cases = {
        "344": f"{W}{B}\npython3 x.py",
        "open-and": f"cd .\n{W} && python3 x.py{B}\necho after",
        "open-semi": f"{W}; python3 x.py{B}\necho after",
        "open-pipe": f"cd . && python3 - <<'EOF' 2>&1 | tail -5{B}\necho after",
        "dash-quoted": 'cat <<-"E"\n\tx\n\tE\necho after',
        "plus": "cat <<EOF+\nEOF\necho BODY\nEOF+",
        "prefix": "cat <<END+1\nfoo\nEND\necho BODY\nEND+1",
        "unclosed": "cat <<EOF\nx\necho BODY",
        "trail-and": "cd .\ncat <<EOF &&\nx\nEOF\necho after",
        "trail-semi": "cd .\ncat <<EOF;\nx\nEOF\necho after",
        "comment-open": "cd .\ncat <<EOF # note\nx\nEOF\necho after",
        "continued-body": "cat <<EOF\nfoo \\\nEOF\necho BODY\nEOF",
    }
    for name, c in cases.items():
        out = subprocess.run(["bash", "-c", c], capture_output=True, encoding="utf-8")
        print(f"== {name}: bash exit {out.returncode}; stdout {out.stdout!r}")
        print("   parts", ev.command_parts(c))
    PY
    echo ok
Exit: 0
Output:
    ok

### Call 5

Command:
    mkdir -p /tmp/sdlc352-behaviour-r2/run && cd /tmp/sdlc352-behaviour-r2/run && python3 /tmp/sdlc352-behaviour-r2/probe.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
Exit: 0
Output:
       parts [('', "cat > x.py <<'EOF'\nprint('ran-x')\nEOF"), (';', 'python3 x.py'), (';', 'echo after')]
    == open-pipe: bash exit 0; stdout 'ran-x\nafter\n'
       parts [('', 'cd .'), ('&&', "python3 - <<'EOF' 2>&1\nprint('ran-x')\nEOF"), ('|', 'tail -5'), (';', 'echo after')]
    == dash-quoted: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cat <<-"E"\n\tx\n\tE'), (';', 'echo after')]
    == plus: bash exit 0; stdout 'EOF\necho BODY\n'
       parts [('', 'cat <<EOF+\nEOF\necho BODY\nEOF+')]
    == prefix: bash exit 0; stdout 'foo\nEND\necho BODY\n'
       parts [('', 'cat <<END+1\nfoo\nEND\necho BODY\nEND+1')]
    == unclosed: bash exit 0; stdout 'x\necho BODY\n'
       parts [('', 'cat <<EOF\nx\necho BODY')]
    == trail-and: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cd .\ncat <<EOF &&\nx\nEOF\necho after')]
    == trail-semi: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cd .\ncat <<EOF;\nx\nEOF\necho after')]
    == comment-open: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cd .\ncat <<EOF # note\nx\nEOF\necho after')]
    == continued-body: bash exit 0; stdout 'foo EOF\necho BODY\n'
       parts [('', 'cat <<EOF\nfoo \\\nEOF'), (';', 'echo BODY'), (';', 'EOF')]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 6

Command:
    cat > /tmp/sdlc352-behaviour-r2/cont.sh <<'SH'
    cat <<EOF
    foo \
    EOF
    echo BODY-LINE
    SH
    bash /tmp/sdlc352-behaviour-r2/cont.sh
Exit: 0
Output:
    foo EOF
    echo BODY-LINE

### Call 7

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 28.64s

### Call 8

Command:
    python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py"); ev=importlib.util.module_from_spec(s); s.loader.exec_module(ev); c=open("/tmp/sdlc352-behaviour-r2/cont.sh").read(); print(ev.command_parts(c)); print(ev._part_run([{"command":c,"exit":0,"run":1}], "echo BODY-LINE"))'
Exit: 0
Output:
    [('', 'cat <<EOF\nfoo \\\nEOF'), (';', 'echo BODY-LINE')]
    ({'command': 'cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\n', 'exit': 0, 'run': 1}, 0, False)

### Call 9

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/352-evidence-heredoc-parts/

### Call 10

Command:
    grep -n "def _heredoc_end\|if (line.lstrip\|pending.append((m.group" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    599:def _heredoc_end(command: str, at: int, ends: list[tuple[str, bool]]) -> int | None:
    613:            if (line.lstrip("\t") if tabs else line) == word:
    663:            pending.append((m.group(3), m.group(1) == "-"))

## Run 2

Session: 09c56af3-f0da-492f-b5d8-0b5810878457
Task: mend
Replaced: fb2e3ba36e153c4e

### Call 1

Command:
    ls -la /tmp/sdlc352-behaviour-r2/ .sdlc/work/352-evidence-heredoc-parts/ .sdlc/work/352-evidence-heredoc-parts/reviews/* .sdlc/work/352-evidence-heredoc-parts/build
Exit: 0
Output:
    -rw-r--r--@ 1 jafaeldon  staff  3220 Dec 13 09:23 behaviour.md
    -rw-r--r--@ 1 jafaeldon  staff  2721 Dec 13 09:23 code.md
    -rw-r--r--@ 1 jafaeldon  staff  1810 Dec 13 09:22 docs.md
    -rw-r--r--@ 1 jafaeldon  staff  2057 Dec 13 09:24 verified.md

    .sdlc/work/352-evidence-heredoc-parts/reviews/round-2:
    total 24
    drwxr-xr-x@ 5 jafaeldon  staff   160 Dec 13 10:21 .
    drwxr-xr-x@ 4 jafaeldon  staff   128 Dec 13 10:20 ..
    -rw-r--r--@ 1 jafaeldon  staff  2889 Dec 13 10:21 behaviour.md
    -rw-r--r--@ 1 jafaeldon  staff  2053 Dec 13 10:21 code.md
    -rw-r--r--@ 1 jafaeldon  staff  2280 Dec 13 10:20 docs.md

    /tmp/sdlc352-behaviour-r2/:
    total 16
    drwxr-xr-x@  5 jafaeldon  wheel   160 Dec 13 10:20 .
    drwxrwxrwt  91 root       wheel  2912 Dec 13 10:21 ..
    -rw-r--r--@  1 jafaeldon  wheel    35 Dec 13 10:20 cont.sh
    -rw-r--r--@  1 jafaeldon  wheel  1171 Dec 13 10:20 probe.py
    drwxr-xr-x@  3 jafaeldon  wheel    96 Dec 13 10:20 run

### Call 2

Command:
    bash /tmp/sdlc352-behaviour-r2/cont.sh
Exit: 0
Output:
    foo EOF
    echo BODY-LINE

### Call 3

Command:
    mkdir -p /tmp/sdlc352-behaviour-r2/run && cd /tmp/sdlc352-behaviour-r2/run && python3 /tmp/sdlc352-behaviour-r2/probe.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/evidence.py
Exit: 0
Output:
       parts [('', "cat > x.py <<'EOF'\nprint('ran-x')\nEOF"), (';', 'python3 x.py'), (';', 'echo after')]
    == open-pipe: bash exit 0; stdout 'ran-x\nafter\n'
       parts [('', 'cd .'), ('&&', "python3 - <<'EOF' 2>&1\nprint('ran-x')\nEOF"), ('|', 'tail -5'), (';', 'echo after')]
    == dash-quoted: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cat <<-"E"\n\tx\n\tE'), (';', 'echo after')]
    == plus: bash exit 0; stdout 'EOF\necho BODY\n'
       parts [('', 'cat <<EOF+\nEOF\necho BODY\nEOF+')]
    == prefix: bash exit 0; stdout 'foo\nEND\necho BODY\n'
       parts [('', 'cat <<END+1\nfoo\nEND\necho BODY\nEND+1')]
    == unclosed: bash exit 0; stdout 'x\necho BODY\n'
       parts [('', 'cat <<EOF\nx\necho BODY')]
    == trail-and: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cd .\ncat <<EOF &&\nx\nEOF\necho after')]
    == trail-semi: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cd .\ncat <<EOF;\nx\nEOF\necho after')]
    == comment-open: bash exit 0; stdout 'x\nafter\n'
       parts [('', 'cd .\ncat <<EOF # note\nx\nEOF\necho after')]
    == continued-body: bash exit 0; stdout 'foo EOF\necho BODY\n'
       parts [('', 'cat <<EOF\nfoo \\\nEOF'), (';', 'echo BODY'), (';', 'EOF')]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 4

Command:
    python3 -c 'import importlib.util,sys; sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py"); ev=importlib.util.module_from_spec(s); s.loader.exec_module(ev); c=open("/tmp/sdlc352-behaviour-r2/cont.sh").read(); print(ev.command_parts(c)); print(ev._part_run([{"command":c,"exit":0,"run":1}], "echo BODY-LINE"))'
Exit: 0
Output:
    [('', 'cat <<EOF\nfoo \\\nEOF'), (';', 'echo BODY-LINE')]
    ({'command': 'cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\n', 'exit': 0, 'run': 1}, 0, False)

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 1.59s

### Call 6

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/352-evidence-heredoc-parts/

