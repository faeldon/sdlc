# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4adb7121-f91f-4a5a-82d1-694650df53fc
Task: review

### Call 1

Command:
    ls .sdlc/work/300-evidence-path-placeholder .sdlc/work/300-evidence-path-placeholder/build; git log --oneline -3; git status --short; git diff main --stat
Exit: 0
Output:
    60e1d2cc Close 295-docs-and-style-paydown
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/300-evidence-path-placeholder/
     .sdlc/work/inbox.md                          |  17 ++
     docs/REFERENCE.md                            |   8 +-
     plugins/factory/README.md                    |   8 -
     plugins/factory/agents/reviewer-behaviour.md |   4 +-
     plugins/factory/scripts/evidence.py          |  56 ++++--
     plugins/factory/scripts/factory.py           | 183 ++++--------------
     plugins/factory/skills/build/SKILL.md        |  49 ++---
     scripts/sdlc.py                              |  54 +-----
     skills/intent/SKILL.md                       |  14 +-
     tests/test_evidence_record.py                |  65 +++++++
     tests/test_factory_seed.py                   | 269 +--------------------------
     tests/test_modules.py                        |   5 +-
     tests/test_next_up.py                        | 123 +-----------
     13 files changed, 196 insertions(+), 659 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/300-evidence-path-placeholder/.sdlc/work/300-evidence-path-placeholder && cat intent.md decisions.md plan.md; cat build/round-1.gate.md build/round-1.md build/round-1.files; ls runs; git diff HEAD
Exit: 0
Output:
    ran it", and each cost a paid mend (2026-12-07-14). The session record itself is written through
    `_placeholders()`, which turns a worktree root into `<path-to-clone>` rather than into the worktree
    path the reviewer cited, so the two sides never meet.

    A smaller gap from 263 sits in the same judgement (2026-12-04-56): under `set -o pipefail` a red
    pipeline is read as each stage's red, which is right for a plain citation but wrong for a negated
    `! X` citation whose pipeline failed in a later stage.

    ## Outcome

    - A cited command that differs from the one the session ran only where the citation writes
      `<path-to-clone>` for the main checkout's own path, or for a path under it (a worktree included),
      matches it, and is judged on that run.
    - A `<path-to-clone>` that stands for any other path still doesn't match, so a citation can't
      borrow another command's run.
    - The behaviour reviewer's brief tells it to cite as it ran, with the placeholder allowed, in the
      one form the check reads.
    - A negated `! X` citation whose pipeline failed only in a stage after `X` is not read as `X`'s red;
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/300-evidence-path-placeholder && grep -n -A30 "def _placeholders" plugins/factory/scripts/factory.py; grep -n -B3 -A30 "def _parted\b\|def _change\b\|def _call\b" tests/test_evidence_record.py; grep -n "def evidence_problems" -A75 plugins/factory/scripts/evidence.py; grep -n "_placeholders\|def write_evidence_record" -A2 plugins/factory/scripts/*.py
Exit: 0
Output:
    --
    plugins/factory/scripts/factory.py:6905:    # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by
    plugins/factory/scripts/factory.py-6906-    # its full name (`_own_folder()`), and holds no shape the repo's scan refuses (`_defused()`).
    plugins/factory/scripts/factory.py:6907:    reply = _placeholders(_own_folder(reply, folder.name), root)
    plugins/factory/scripts/factory.py-6908-    if task == "spec":
    plugins/factory/scripts/factory.py-6909-        return emit({**out, **_file_draft(root, folder, reply)})
    --
    plugins/factory/scripts/factory.py:7059:    reply = _placeholders(reply, main)
    plugins/factory/scripts/factory.py-7060-    target.parent.mkdir(parents=True, exist_ok=True)
    plugins/factory/scripts/factory.py-7061-    target.write_text(reply if reply.endswith("\n") else reply + "\n", encoding="utf-8",
    --
    plugins/factory/scripts/factory.py:7460:        output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
    plugins/factory/scripts/factory.py-7461-        lines += [f"    {line}\n" for line in output[-GATE_TAIL:]] or ["    (no output)\n"]
    plugins/factory/scripts/factory.py:7462:    lines += [f"- problem: {_placeholders(str(w), root)}\n" for w in found.get("problems") or []]
    plugins/factory/scripts/factory.py-7463-    section = f"## Attempt {attempt}\n\nVerdict: {verdict}\nBuild: {build}\n\n" + (
    plugins/factory/scripts/factory.py-7464-        "".join(lines) or "- no checks\n"
    --
    plugins/factory/scripts/factory.py:8307:    return emit({**out, **_file_draft(main, folder, _placeholders(reply, main))})
    plugins/factory/scripts/factory.py-8308-
    plugins/factory/scripts/factory.py-8309-

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_placeholder_citation_matches_its_checkouts_run tests/test_evidence_record.py::test_a_negated_pipefail_red_tells_only_the_last_stage tests/test_evidence_record.py::test_the_behaviour_brief_names_the_placeholder_form tests/test_modules.py::test_the_evidence_docstring_holds_the_rules
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed in 19.08s

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
    import sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_evidence_record as t

    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        root = t._change(tmp)
        tree = root / ".claude" / "worktrees" / t.NAME
        other = root / ".claude" / "worktrees" / "999-other"
        run = "uv run --quiet --script {}/scripts/sdlc.py config"
        mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
        def show(label, cited, calls, role="builder"):
            print(label, "->", t._parted(tmp, cited, calls, role))
        c = t._call
        show("1 placeholder for worktree, ran there", run.format("<path-to-clone>"), [c(run.format(tree), 0)], "behaviour")
        show("2 placeholder, ran in /opt", run.format("<path-to-clone>"), [c(run.format("/opt/x"), 0)], "behaviour")
        show("3 cites my worktree, only main ran", run.format(mine), [c(run.format(root), 0)], "behaviour")
        show("4 cites my worktree, only another worktree ran", run.format(mine), [c(run.format(other), 0)], "behaviour")
        show("5 my worktree red, then main green, cites my worktree", run.format(mine), [c(run.format(tree), 1), c(run.format(root), 0)])
        show("6 cd worktree red, then cd main green, cites worktree", f"cd {mine} && ./check.sh", [c(f"cd {tree} && ./check.sh", 1), c(f"cd {root} && ./check.sh", 0)])
    EOF
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 placeholder for worktree, ran there -> []
    2 placeholder, ran in /opt -> ['reviews/round-1/behaviour.md: `uv run --quiet --script <path-to-clone>/scripts/sdlc.py config`: the session never ran it; it ran `uv run --quiet --script /opt/x/scripts/sdlc.py config`']
    3 cites my worktree, only main ran -> []
    4 cites my worktree, only another worktree ran -> []
    5 my worktree red, then main green, cites my worktree -> []
    6 cd worktree red, then cd main green, cites worktree -> []

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python - <<'EOF'
    import sys, tempfile
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_evidence_record as t

    ev = t.factory.evidence
    ev._cloned = lambda command: command  # the matching without 300's worktree rewrite
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        root = t._change(tmp)
        tree = root / ".claude" / "worktrees" / t.NAME
        run = "uv run --quiet --script {}/scripts/sdlc.py config"
        mine = f"<path-to-clone>/.claude/worktrees/{t.NAME}"
        print(t._parted(tmp, run.format(mine), [t._call(run.format(tree), 1), t._call(run.format(root), 0)]))
    EOF
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ['build/round-1.md: `uv run --quiet --script <path-to-clone>/.claude/worktrees/008-reopen-drafts/scripts/sdlc.py config`: its last run exited 1']

### Call 7

Command:
    grep -n "^WORKTREE_RE\|^def _cloned\|return WORKTREE_RE" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    300:WORKTREE_RE = re.compile(r"<path-to-clone>/\.claude/worktrees/[\w.-]+(?![\w.-])")
    303:def _cloned(command: str) -> str:
    307:    return WORKTREE_RE.sub("<path-to-clone>", command)

