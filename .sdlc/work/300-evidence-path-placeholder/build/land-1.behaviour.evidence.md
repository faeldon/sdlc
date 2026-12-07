# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f55f096d-69a4-43ac-87c4-05b88815bf36
Task: land-review

### Call 1

Command:
    git diff 3efe09ad8989da0a16ce727ef38347df8ade0b37...HEAD --stat; ls .sdlc/work/300-evidence-path-placeholder .sdlc/work/300-evidence-path-placeholder/build .sdlc/work/300-evidence-path-placeholder/reviews .sdlc/work/300-evidence-path-placeholder/reviews/*; git status --short; git log --oneline -3
Exit: 0
Output:
    .sdlc/work/300-evidence-path-placeholder/reviews/land-1:

    .sdlc/work/300-evidence-path-placeholder/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    verified.md

    .sdlc/work/300-evidence-path-placeholder/reviews/round-2:
    behaviour.md
    code.md
    docs.md
     M .sdlc/work/300-evidence-path-placeholder/runs/land-step.md
     M .sdlc/work/300-evidence-path-placeholder/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/300-evidence-path-placeholder/build/land-1.gate.md
    ?? .sdlc/work/300-evidence-path-placeholder/runs/land-times.jsonl
    4aec5838 The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28
    e90673cc Close 294-open-a-waiting-seed-held

### Call 2

Command:
    git diff 3efe09ad8989da0a16ce727ef38347df8ade0b37...HEAD -- plugins tests; git diff -- .sdlc/work
Exit: 0
Output:
    +++ b/.sdlc/work/300-evidence-path-placeholder/runs/land-step.md
    @@ -1,6 +1,6 @@
    -STEP: ship
    -ROUND:
    +STEP: review
    +ROUND: 1
     MOVES: 0
     LIMIT: 3
    -SINCE: 2026-12-07T12:29:54Z
    +SINCE: 2026-12-07T12:35:39Z
     TRAIN: 1 of 1
    diff --git a/.sdlc/work/300-evidence-path-placeholder/runs/reviewer-behaviour.sessions b/.sdlc/work/300-evidence-path-placeholder/runs/reviewer-behaviour.sessions
    index 8d0f283c..2de9ce1f 100644
    --- a/.sdlc/work/300-evidence-path-placeholder/runs/reviewer-behaviour.sessions
    +++ b/.sdlc/work/300-evidence-path-placeholder/runs/reviewer-behaviour.sessions
    @@ -1,3 +1,4 @@
     4adb7121-f91f-4a5a-82d1-694650df53fc
     56405894-d9a8-4039-b684-c92cb9b66423
     b69ac6b3-4417-4bad-acfe-198467b87e3f
    +f55f096d-69a4-43ac-87c4-05b88815bf36

### Call 3

Command:
    ls .sdlc/work/300-evidence-path-placeholder/checks.md .sdlc/work/300-evidence-path-placeholder/spec.md 2>&1
Exit: 1
Output:
    ls: .sdlc/work/300-evidence-path-placeholder/checks.md: No such file or directory
    ls: .sdlc/work/300-evidence-path-placeholder/spec.md: No such file or directory

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "placeholder or worktree_citation or negated_pipefail or behaviour_brief or piped_part or mend_markers"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed, 32 deselected in 1.92s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "evidence"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........                                                                [100%]
    9 passed, 85 deselected in 0.45s

### Call 6

Command:
    grep -n -A30 "^def _placeholders" plugins/factory/scripts/factory.py; grep -n -A45 "^def _change\b\|^def _change(\|^def _parted\|^def _call(" tests/test_evidence_record.py; sed -n 575,625p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        text = reply.read_text(encoding="utf-8")
        record = evidence_record(folder, reply)
        unchecked = "no command it cites can be checked"
        if (why := unrecorded(folder, reply)) is not None:
            return [f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): {unchecked}"]
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}"]
        if not factory.vouched(root, folder, record):
            return [
                f"{where}: its {EVIDENCE_NO_RECORD}{named}, isn't one the script wrote: {unchecked}"
            ]
        calls = read_evidence_record(record.read_text(encoding="utf-8"))
        cited = cited_commands(factory._placeholders(text, root))
        if cited is None:
            return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip
        printed = {_command_key(line) for call in calls for line in call["output"].splitlines()}
        last = {_command_key(call["command"]): call for call in calls}
        problems, citing = [], 0

### Call 7

Command:
    mkdir -p /tmp/bhv300 && cat > /tmp/bhv300/e2e.py <<'EOF'
    import importlib.util, subprocess, sys, tempfile
    from pathlib import Path

    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("factory", Path(sys.argv[1]).resolve())
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)

    NAME = "008-reopen-drafts"
    base = Path(tempfile.mkdtemp(dir="/tmp/bhv300"))
    main = base / "repo"
    main.mkdir()
    git = lambda *a: subprocess.run(["git", "-C", str(main), *a], check=True, capture_output=True)
    git("init", "-q", "-b", "main")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "--allow-empty", "-m", "i")
    tree = main / ".claude" / "worktrees" / NAME
    git("worktree", "add", "-q", "-b", NAME, str(tree))
    folder = tree / ".sdlc" / "work" / NAME
    reply = folder / "reviews" / "round-1" / "behaviour.md"
    reply.parent.mkdir(parents=True)


    def judge(label, cited, runs, role="behaviour"):
        reply.write_text(f"VERDICT: PASS\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        record = factory.evidence.evidence_record(folder, reply)
        record.unlink(missing_ok=True)
        calls = [{"command": c, "exit": e, "why": None, "output": ""} for c, e in runs]
        factory.evidence.write_evidence_record(tree, folder, reply, "s-1", "build", calls)
        found = factory.evidence.evidence_problems(tree, folder, reply, role)
        print(f"{label}: {found or 'accepted'}".replace(str(base), "BASE"))


    s = "uv run --quiet --script {}/scripts/sdlc.py config"
    t = "<path-to-clone>/.claude/worktrees/" + NAME
    judge("bare mark, ran in worktree", s.format("<path-to-clone>"), [(s.format(tree), 0)])
    judge("spelled mark, ran in worktree", s.format(t), [(s.format(tree), 0)])
    judge("raw path, ran in worktree", s.format(tree), [(s.format(tree), 0)])
    judge("bare mark, ran in main", s.format("<path-to-clone>"), [(s.format(main), 0)])
    judge("mark for unrelated path", s.format("<path-to-clone>"), [(s.format("/opt/elsewhere"), 0)])
    judge("mark for other worktree", s.format("<path-to-clone>"), [(s.format(main / ".claude/worktrees/999-x"), 0)])
    judge("worktree citation, red there, green in main", s.format(t), [(s.format(tree), 1), (s.format(main), 0)], "builder")
    x = "git grep -q nothing-here"
    judge("negated, pipefail red", "! " + x, [(f"set -o pipefail; {x} | head -3", 1)], "builder")
    judge("negated, run alone red", "! " + x, [(x, 1)], "builder")
    judge("plain, pipefail red", x, [(f"set -o pipefail; {x} | head -3", 1)], "builder")
    EOF
    uv run --group dev python /tmp/bhv300/e2e.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bare mark, ran in worktree: accepted
    spelled mark, ran in worktree: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/s
    raw path, ran in worktree: accepted
    bare mark, ran in main: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script BASE/repo/scripts/sdlc.py config`']
    mark for unrelated path: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script /opt/elsewhere/scripts/sdlc.py config`']
    mark for other worktree: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script BASE/repo/.claude/worktrees/999-x/scripts/sdlc.py config`']
    worktree citation, red there, green in main: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script BAS
    negated, pipefail red: ["reviews/round-1/behaviour.md: `! git grep -q nothing-here`: it ran only as part of `set -o pipefail; git grep -q nothing-here | head -3`, whose exit doesn't tell for it: run it on its own"]
    negated, run alone red: accepted
    plain, pipefail red: ['reviews/round-1/behaviour.md: `git grep -q nothing-here`: its last run exited 1']

### Call 8

Command:
    sed -i '' 's|base = Path(tempfile.mkdtemp(dir="/tmp/bhv300"))|base = Path(tempfile.mkdtemp(dir="/tmp/bhv300")).resolve()|' /tmp/bhv300/e2e.py && uv run --group dev python /tmp/bhv300/e2e.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bare mark, ran in worktree: accepted
    spelled mark, ran in worktree: accepted
    raw path, ran in worktree: accepted
    bare mark, ran in main: accepted
    mark for unrelated path: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script /opt/elsewhere/scripts/sdlc.py config`']
    mark for other worktree: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script <path-to-clone>/.claude/worktrees/999-x/scripts/sdlc.py con
    worktree citation, red there, green in main: ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: its last run exited 1']
    negated, pipefail red: ["reviews/round-1/behaviour.md: `! git grep -q nothing-here`: it ran only as part of `set -o pipefail; git grep -q nothing-here | head -3`, whose exit doesn't tell for it: run it on its own"]
    negated, run alone red: accepted
    plain, pipefail red: ['reviews/round-1/behaviour.md: `git grep -q nothing-here`: its last run exited 1']

### Call 9

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/300-evidence-path-placeholder/runs/land-step.md
     M .sdlc/work/300-evidence-path-placeholder/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/300-evidence-path-placeholder/build/land-1.gate.md
    ?? .sdlc/work/300-evidence-path-placeholder/runs/land-times.jsonl

