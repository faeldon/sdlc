# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 029e748d-7b19-47b2-b63c-6097137dddb1
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/352-evidence-heredoc-parts && git log --oneline c6d53b203fd82383dac370d13584102864fd83cd...HEAD && git diff --stat c6d53b203fd82383dac370d13584102864fd83cd...HEAD && git status --short
Exit: 0
Output:
     .../reviews/round-3/code.md                        |  12 +
     .../reviews/round-3/docs.md                        |  18 ++
     .../runs/approver.sessions                         |   2 +
     .../runs/arbiter.sessions                          |   2 +
     .../runs/builder.sessions                          |   2 +
     .../352-evidence-heredoc-parts/runs/costs.jsonl    |  17 ++
     .../352-evidence-heredoc-parts/runs/land-step.md   |   6 +
     .../352-evidence-heredoc-parts/runs/mend-causes    |   1 +
     .sdlc/work/352-evidence-heredoc-parts/runs/mended  |   1 +
     .../runs/reviewer-behaviour.sessions               |   4 +
     .../runs/reviewer-code.sessions                    |   3 +
     .../runs/reviewer-docs.sessions                    |   3 +
     .sdlc/work/352-evidence-heredoc-parts/runs/step.md |   6 +
     plugins/factory/scripts/evidence.py                |  68 ++++-
     tests/test_evidence_record.py                      |  88 ++++++
     tests/test_modules.py                              |   2 +-
     48 files changed, 2348 insertions(+), 7 deletions(-)
     M .sdlc/work/352-evidence-heredoc-parts/runs/land-step.md
     M .sdlc/work/352-evidence-heredoc-parts/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/352-evidence-heredoc-parts/runs/land-times.jsonl

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/.sdlc/work/352-evidence-heredoc-parts && cat intent.md decisions.md decision.md notes.md findings.md entries.md
Exit: 0
Output:
    Reason: weighed low value: below the factory's filing bar
    By: code

    ## F9. [important] [correctness] in an unquoted heredoc, bash joins a body line ending in `\` to the next line, so a delimiter line right after it doesn't close the heredoc.

    plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, bash joins a body line ending in `\` to the next line, so a delimiter line right after it doesn't close the heredoc. `_heredoc_end()` closes there anyway. For `cat <<EOF` / `f

    Evidence: plugins/factory/scripts/evidence.py:613
    Class: behaviour review, round 2
    Disposition: fixed
    By: behaviour
    # 352-evidence-heredoc-parts — entries

    ## [2026-12-13-10] [bug] A `#` comment stops command_parts() splitting the rest of the call, so a command that ran reads as never ran

    Found by the review of 352-evidence-heredoc-parts.
    pre-existing: plugins/factory/scripts/evidence.py:665: An unquoted `#` stops splitting for the rest of the whole call, not just its line. `# probe\ncat > x <<EOF\na\nEOF\npython3 x` is one part, so citing `python3 x` reads as never ran. A c

    Severity: med
    Paths: plugins/factory/scripts/evidence.py

### Call 3

Command:
    git diff c6d53b203fd82383dac370d13584102864fd83cd...HEAD -- plugins tests
Exit: 0
Output:
    +        "a body line is no part of its own"
    +    )
    +
    +
     def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
         rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
         return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n$ {cited}\n", calls, role=role)
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index 88a3bf81..889b23bd 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -222,7 +222,7 @@ EVIDENCE_NAMES = {
         "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
         "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open",
         "cited_commands",
    -    "command_parts",
    +    "_heredoc_end", "command_parts",
         "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
         "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
         "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts && cat .sdlc/work/352-evidence-heredoc-parts/runs/land-step.md .sdlc/work/352-evidence-heredoc-parts/reviews/round-3/behaviour.md; head -20 .sdlc/work/352-evidence-heredoc-parts/build/round-3.gate.md; sed -n 520,740p plugins/factory/scripts/evidence.py; grep -n "HEREDOC_RE\|def _still_open\|def _part_run\|def _part_exit\|def evidence_problems\|def _command_key" -A14 plugins/factory/scripts/evidence.py
Exit: 0
Output:
    774-    for call in reversed(calls):
    775-        parts = command_parts(ECHO_EXIT_RE.sub("", call["command"]))
    776-        if len(parts) < 2:
    777-            continue
    --
    929:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    930-    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge.
    931-    With the reply's record there and vouched for
    932-    (`evidence_record()`, `vouched()`), each command its `## Evidence` cites is checked against
    933-    the record's last run of it (R8): never run, run with no exit, or, for the builder and the
    934-    resolver alone, exited non-zero; its `exit:` lines and copied output are never read, and a
    935-    `$ ` line that never ran but that a call printed is copied output. A citation no call ran
    936-    whole counts as run when it is a part of one (`_part_run()`, 249), for the builder and the
    937-    resolver only where that call's exit tells the part's (`_part_exit()`); the latest of a whole
    938-    run and a telling part run is the one judged (263). A citation led by `! `
    939-    expects a non-zero exit of the command after it, which the builder may have run bare or
    940-    negated (`_expected_run()`, 255). A file read never run (`_reads_a_file()`) is refused
    941-    in words saying a file read with the Read tool is no command (278). With no record it can
    942-    trust, or with its latest run's write failed (`unrecorded()`), the reply is one problem naming
    943-    the record, its own lines never read (280). Each problem starts with the reply's path."""

### Call 5

Command:
    mkdir -p /tmp/sdlc352-behaviour-land1/run && cat > /tmp/sdlc352-behaviour-land1/e2e.py <<'PY'
    import importlib.util, subprocess, sys
    spec = importlib.util.spec_from_file_location("factory", sys.argv[1])
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    ev = f.evidence
    w = "cat > x.py <<'EOF'\nprint('ran')\nEOF"
    cases = [
        f"{w}\npython3 x.py",
        f"cd . && {w}\npython3 x.py && echo after",
        "cat > x.py <<'EOF' && python3 x.py\nprint('ran')\nEOF\necho after",
        "cat <<-\"END\" > a.txt\n\tone\n\tEND\necho after",
        "cat <<EOF > x\nbody\necho never",
        "cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF",
        'cat <<< "x"\necho after',
    ]
    for c in cases:
        r = subprocess.run(["bash", "-c", c], capture_output=True, text=True, encoding="utf-8")
        print("CALL", repr(c), "\n  bash exit", r.returncode, "stdout", repr(r.stdout))
        for p in ev.command_parts(c):
            print("  part", repr(p))
    reply = f"Done.\n\n## Evidence\n\n$ {w}\n$ python3 x.py\n"
    cited = ev.cited_commands(reply)
    call = {"command": f"{w}\npython3 x.py", "exit": 0, "output": "ran"}
    for c in cited:
        got = ev._part_run([call], ev._command_key(c))
        print("CITED", repr(c), "->", None if got is None else got[1:])
    PY
    cd /tmp/sdlc352-behaviour-land1/run && python3 /tmp/sdlc352-behaviour-land1/e2e.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/factory.py
Exit: 0
Output:
      bash exit 0 stdout 'ran\nafter\n'
      part ('', "cat > x.py <<'EOF'\nprint('ran')\nEOF")
      part ('&&', 'python3 x.py')
      part (';', 'echo after')
    CALL 'cat <<-"END" > a.txt\n\tone\n\tEND\necho after'
      bash exit 0 stdout 'after\n'
      part ('', 'cat <<-"END" > a.txt\n\tone\n\tEND')
      part (';', 'echo after')
    CALL 'cat <<EOF > x\nbody\necho never'
      bash exit 0 stdout ''
      part ('', 'cat <<EOF > x\nbody\necho never')
    CALL 'cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF'
      bash exit 0 stdout 'foo EOF\necho BODY-LINE\n'
      part ('', 'cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF')
    CALL 'cat <<< "x"\necho after'
      bash exit 0 stdout 'x\nafter\n'
      part ('', 'cat <<< "x"\necho after')
    CITED "cat > x.py <<'EOF'\nprint('ran')\nEOF" -> (None, False)
    CITED 'python3 x.py' -> (0, False)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_call_splits_around_a_heredoc tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 49%]
    ........................................................................ [ 98%]
    ..                                                                       [100%]
    146 passed in 16.20s

### Call 7

Command:
    cat > /tmp/sdlc352-behaviour-land1/fuzz.py <<'PY'
    import importlib.util, itertools, random, subprocess, sys
    spec = importlib.util.spec_from_file_location("factory", sys.argv[1])
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    ev = f.evidence
    random.seed(int(sys.argv[2]))
    opens = ["cat <<EOF", "cat <<'EOF'", "cat <<-EOF", 'cat <<"EOF"', "cat <<A <<B", "cat<<EOF", "cat <<EOF >/dev/null", "true", "false"]
    body = ["x", "EOF", " EOF", "\tEOF", "A", "B", "x \\", "x \\\\", "$HOME", "it's", '"', "# c", "(", "<<EOF"]
    joins = ["\n", " && ", "; ", " || ", " | ", " &&\n", " # c\n", " \\\n"]
    split = ran = bad = 0
    for _ in range(2500):
        n = 0
        lines = []
        for k in range(random.randint(2, 4)):
            kind = random.choice(["here", "echo", "echo"])
            if kind == "echo":
                lines.append(f"echo M{k}M"); lines.append(random.choice(joins))
            else:
                lines.append(random.choice(opens)); lines.append(random.choice(joins))
                for b in range(random.randint(0, 3)):
                    lines.append(random.choice(body + [f"echo M{k}{b}M"])); lines.append("\n")
                lines.append(random.choice(["EOF", "EOF", "A\nB", "\tEOF"])); lines.append("\n")
        c = "".join(lines).strip()
        parts = ev.command_parts(c)
        if len(parts) < 2:
            continue
        split += 1
        r = subprocess.run(["bash", "-c", c], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=10)
        out = r.stdout.split("\n")
        for i, (_, text) in enumerate(parts):
            if text.startswith("echo M") and text.endswith("M") and ev._part_exit(parts, i, r.returncode) == 0:
                ran += 1
                if text[5:] not in out:
                    bad += 1
                    if bad < 6:
                        print("BAD", repr(c), repr(text), r.returncode)
    print("split", split, "echo parts read as exit 0", ran, "not run by bash", bad)
    PY
    cd /tmp/sdlc352-behaviour-land1/run && python3 /tmp/sdlc352-behaviour-land1/fuzz.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/factory.py 1
Exit: 0
Output:
    BAD 'echo M0M; echo M1M \\\necho M2M;' 'echo M1M \\\necho M2M' 0
    BAD 'echo M0M | echo M1M \\\necho M2M && echo M3M \\' 'echo M1M \\\necho M2M' 0
    BAD 'echo M0M && echo M1M \\\necho M2M;' 'echo M1M \\\necho M2M' 0
    BAD 'echo M0M && echo M1M && echo M2M \\\necho M3M' 'echo M2M \\\necho M3M' 0
    BAD 'echo M0M \\\necho M1M && echo M2M' 'echo M0M \\\necho M1M' 0
    split 527 echo parts read as exit 0 192 not run by bash 20
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 8

Command:
    sed -i '' 's/text.endswith("M") and ev/text.endswith("M") and "\\n" not in text and ev/' /tmp/sdlc352-behaviour-land1/fuzz.py && cd /tmp/sdlc352-behaviour-land1/run && python3 /tmp/sdlc352-behaviour-land1/fuzz.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/factory.py 1
Exit: 0
Output:
    split 527 echo parts read as exit 0 172 not run by bash 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 9

Command:
    cd /tmp/sdlc352-behaviour-land1/run && python3 /tmp/sdlc352-behaviour-land1/e2e.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/factory.py
Exit: 0
Output:
      bash exit 0 stdout 'ran\nafter\n'
      part ('', "cat > x.py <<'EOF'\nprint('ran')\nEOF")
      part ('&&', 'python3 x.py')
      part (';', 'echo after')
    CALL 'cat <<-"END" > a.txt\n\tone\n\tEND\necho after'
      bash exit 0 stdout 'after\n'
      part ('', 'cat <<-"END" > a.txt\n\tone\n\tEND')
      part (';', 'echo after')
    CALL 'cat <<EOF > x\nbody\necho never'
      bash exit 0 stdout ''
      part ('', 'cat <<EOF > x\nbody\necho never')
    CALL 'cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF'
      bash exit 0 stdout 'foo EOF\necho BODY-LINE\n'
      part ('', 'cat <<EOF\nfoo \\\nEOF\necho BODY-LINE\nEOF')
    CALL 'cat <<< "x"\necho after'
      bash exit 0 stdout 'x\nafter\n'
      part ('', 'cat <<< "x"\necho after')
    CITED "cat > x.py <<'EOF'\nprint('ran')\nEOF" -> (None, False)
    CITED 'python3 x.py' -> (0, False)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 10

Command:
    cd /tmp/sdlc352-behaviour-land1/run && python3 /tmp/sdlc352-behaviour-land1/fuzz.py <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts/plugins/factory/scripts/factory.py 1
Exit: 0
Output:
    split 527 echo parts read as exit 0 172 not run by bash 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/352-evidence-heredoc-parts

### Call 11

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/352-evidence-heredoc-parts/runs/land-step.md
     M .sdlc/work/352-evidence-heredoc-parts/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/352-evidence-heredoc-parts/runs/land-times.jsonl

