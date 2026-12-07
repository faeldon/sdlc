# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3402cb3c-2999-4c38-889d-a2d9d3d79539
Task: land-review

### Call 1

Command:
    ls .sdlc/work/301-missing-verdict-mends .sdlc/work/301-missing-verdict-mends/build .sdlc/work/301-missing-verdict-mends/reviews/* && git status --short && git log --oneline -3 && git diff --stat 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    2 +
     .sdlc/work/301-missing-verdict-mends/runs/step.md  |    6 +
     AGENTS.md                                          |   11 +-
     plugins/factory/README.md                          |    5 +-
     plugins/factory/prompts/mend.md                    |    8 +
     plugins/factory/scripts/factory.py                 |   70 +-
     plugins/factory/scripts/landing.py                 |   16 +-
     plugins/factory/scripts/run_state.py               |    7 +-
     plugins/factory/skills/build/SKILL.md              |    6 +-
     .../board/changes/006-draft-purge/runs/stopped.md  |    2 +-
     .../board/changes/013-draft-rename/runs/stopped.md |    2 +-
     tests/prompts/mend-no-decision.txt                 |    1 +
     tests/prompts/mend-no-verdict.txt                  |    1 +
     tests/test_factory_agent.py                        |   73 +-
     tests/test_factory_loop.py                         |    7 +-
     tests/test_land.py                                 |   42 +-
     tests/test_prompts.py                              |   15 +
     55 files changed, 3277 insertions(+), 58 deletions(-)

### Call 2

Command:
    git diff 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD -- plugins tests AGENTS.md; ls .sdlc/work/301-missing-verdict-mends/checks.md
Exit: 1
Output:
    +    _ladder(root, capsys, claude, monkeypatch, "code", reply, "Reading the tests now.")
    +
    +
    +def test_an_approver_s_late_decision_is_mended_then_reasked_then_handed(
    +    tmp_path, capsys, claude, monkeypatch
    +) -> None:
    +    """301: an approver reply whose DECISION: runs on after a sentence of prose, so no line opens
    +    with it, is a `mend` for the approver, never a `rerun` that reads the same file again."""
    +    root = _change(tmp_path)
    +    folder = root / ".sdlc" / "work" / NAME
    +    _round(root, 1)
    +    decision = folder / "decision.md"
    +    decision.write_text("Every round passed. DECISION: READY\n\nFine.\n", encoding="utf-8")
    +    out = _verdicts(root, capsys)
    +    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    +    assert out["problems"] == [factory.NO_DECISION]
    +    _ladder(root, capsys, claude, monkeypatch, "approver", decision, "All good. DECISION: READY")


     def test_a_verifier_s_unread_answers_are_mended_once(tmp_path, capsys, claude, monkeypatch):

### Call 3

Command:
    git diff 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD -- plugins/factory/scripts plugins/factory/skills
Exit: 0
Output:
    +    if decision_preamble(folder) or factory.unanswered(folder / "decision.md", factory.DECISION_RE):
             mendable["approver"] = [factory.NO_DECISION]
         # A READY resting on an open default it may not carry to the landing: the approver's to give
         # again, a line it may give for each, or ESCALATE.
    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index c2e5bb50..4ca2cf98 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -723,9 +723,9 @@ the next step for that change. A `problem` is a stop, reported for that change a
          names: a missing `## Evidence`, or a cited command the session never ran, ran with no exit
          or, the builder's, ran red (the builder resumed, or a new behaviour check for that round,
          told each command and asked to run what its claims rest on again), a reviewer's verdict lines that
    -     disagree, none of them first (that reviewer resumed, asked to reply again with one
    -     `VERDICT:` line first), the approver's decision lines that disagree (`approver`, resumed for
    -     one `DECISION:` line first),
    +     disagree, none of them first, or no verdict line at all (that reviewer resumed, asked to reply
    +     again with one `VERDICT:` line first), the approver's decision lines that disagree, or none
    +     the script reads (`approver`, resumed for one `DECISION:` line first),
          or answers in `verified.md` the script couldn't read (`arbiter`, resumed with what the
          script found). Each reply is written over the old one.

### Call 4

Command:
    git diff 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD -- tests/test_land.py tests/test_factory_loop.py tests/test_prompts.py tests/prompts tests/fixtures
Exit: 0
Output:
    +        problems = [factory.NO_DECISION]
    +    else:
    +        c.write(f"reviews/round-1/{role}.md", "I'll start by reading the diff.\n")
    +        problems = [factory._no_verdict(1, role)]
    +    state = _reviewed(1, next="stop", problems=problems, mend=[role])
    +    return c.task(state, "mend", role)
    +
    +
     def _reask(c: Case, role: str) -> str:
         """264 R5: a role whose reply still won't read after its mend, asked afresh: its own task's
         prompt for the round, then what the script found, as its mend words it."""
    @@ -458,6 +471,8 @@ CASES: dict[str, Callable[[Case], str]] = {
         "mend-reason": _mend_reason,
         "mend-arbiter": lambda c: _mend(c, "arbiter"),
         "mend-verdict": lambda c: _mend(c, "code"),
    +    "mend-no-verdict": lambda c: _mend_unanswered(c, "code"),
    +    "mend-no-decision": lambda c: _mend_unanswered(c, "approver"),
         "mend-builder": lambda c: _mend(c, "builder"),
         "mend-behaviour": lambda c: _mend(c, "behaviour"),
         "reask-builder": lambda c: _reask(c, "builder"),

### Call 5

Command:
    grep -n -A45 "^def _change\b\|^def _round\b\|^def _review\b" tests/test_factory_agent.py tests/test_factory_loop.py | head -130; grep -n "^from\|^import\|_change\b.*=\|_round\b.*=" tests/test_factory_agent.py | head -30; grep -n '"verdicts"' -A6 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    223:    "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
    224-    "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
    225-    "restart", "upgrade", "move",
    226-    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    227-    "cases", "land-fix", "ready", "escapes", "report-dir", "score", "slice", "answer", "autopilot",
    228-)  # fmt: skip
    229-
    --
    3616:    "verdicts",
    3617-    "the review rounds, the decision, the next step",
    3618-    arg("id"),
    3619-    arg("--head", help="HEAD as `start` printed it; a move is a stop"),
    3620-    arg(
    3621-        "--record", action="store_true", help=f"write a stop to {STOPPED.as_posix()}, or remove it"
    3622-    ),
    --
    6803:        named = "verdicts" if task == REASK else "land-verdicts"
    6804-        if role is None:
    6805-            return emit({"refusals": [f"{task} needs --role: one `{named}` names in `reask`"]}, 1)
    6806-        if autopilot_running(root):

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver tests/test_factory_agent.py::test_a_verdict_after_prose_is_read tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_factory_loop.py::test_a_stop_names_its_way "tests/test_prompts.py" -k "mend or stop or verdict or decision or reply or approver or reviewer"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................                                                 [100%]
    24 passed, 79 deselected in 32.83s

### Call 7

Command:
    grep -n -B3 -A40 "^def _change(\|^def _round(\|^def _review(" <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/factory_helpers.py; sed -n 1,50p <path-to-clone>/.claude/worktrees/301-missing-verdict-mends/tests/factory_helpers.py
Exit: 0
Output:
    ---
    id: 008
    slug: reopen-drafts
    tier: {tier}
    impact: minor
    stage: {stage}
    created: 2026-10-01
    updated: 2026-10-02
    idea:
    ---

    # 008 — Reopen saved drafts

    ## Problem

    Real prose, not a template.
    """


    def _git(root: Path, *args: str) -> str:

### Call 8

Command:
    S=$(mktemp -d) && echo "$S" && mkdir -p "$S/bin" && cat > "$S/e2e.py" <<'EOF'
    import json, os, subprocess, sys
    from pathlib import Path
    tree, S = Path(sys.argv[1]), Path(sys.argv[2])
    sys.path.insert(0, str(tree / "tests"))
    import factory_helpers as h
    script = str(tree / "plugins/factory/scripts/factory.py")
    def run(root, *args):
        p = subprocess.run(["uv", "run", "--quiet", "--script", script, *args], cwd=root, capture_output=True, text=True, encoding="utf-8")
        try:
            return p.returncode, json.loads(p.stdout)
        except ValueError:
            return p.returncode, {"raw": p.stdout[-600:], "err": p.stderr[-600:]}
    def show(label, res):
        code, o = res
        keep = {k: o[k] for k in ("next", "way", "mend", "reask", "problems", "refusals", "to", "raw", "err") if k in o}
        print(label, code, json.dumps(keep))
    for role, name, text in (("code", "reviews/round-1/code.md", "I'll start by reading the diff.\n"),
                             ("approver", "decision.md", "Every round passed. DECISION: READY\n")):
        root = h._change(S / role)
        h._round(root, 1)
        folder = root / ".sdlc/work" / h.NAME
        (folder / name).write_text(text, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        agent = "approver" if role == "approver" else "reviewer-code"
        (folder / "runs" / f"{agent}.sessions").write_text("s-1\n", encoding="utf-8")
        print("=== ", role)
        show("verdicts", run(root, "verdicts", "008"))
        show("mend", run(root, "agent", "008", "--task", "mend", "--role", role))
        print("causes:", (folder / "runs/mend-causes").read_text() if (folder / "runs/mend-causes").exists() else sorted(p.name for p in (folder / "runs").iterdir()))
        show("verdicts", run(root, "verdicts", "008"))
        show("reask", run(root, "agent", "008", "--task", "reask", "--role", role))
        show("verdicts", run(root, "verdicts", "008"))
        (folder / name).unlink()
        show("reply removed", run(root, "verdicts", "008"))
    EOF
    cat > "$S/bin/claude" <<'EOF'
    #!/usr/bin/env python3
    import json, sys
    print(json.dumps({"type": "result", "subtype": "success", "is_error": False, "result": "Still reading. DECISION: READY", "session_id": "s-1", "total_cost_usd": 0, "usage": {}}))
    EOF
    chmod +x "$S/bin/claude" && PATH="$S/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py" "$PWD" "$S"
Exit: 0
Output:
    <tmp>/tmp.3wIUhMT071
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ===  code
    verdicts 0 {"next": "stop", "way": "mend", "mend": ["code"], "reask": [], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    mend 0 {"to": ".sdlc/work/008-reopen-drafts/reviews/round-1/code.md"}
    causes: code 1 verdict-lines

    verdicts 0 {"next": "stop", "way": "reask", "mend": [], "reask": ["code"], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    reask 0 {"to": ".sdlc/work/008-reopen-drafts/reviews/round-1/code.md"}
    verdicts 0 {"next": "stop", "way": "hand", "mend": [], "reask": [], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    reply removed 0 {"next": "review", "mend": [], "reask": [], "problems": []}
    ===  approver
    verdicts 0 {"next": "stop", "way": "mend", "mend": ["approver"], "reask": [], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    mend 0 {"to": ".sdlc/work/008-reopen-drafts/decision.md"}
    causes: approver 1 decision-lines

    verdicts 0 {"next": "stop", "way": "reask", "mend": [], "reask": ["approver"], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    reask 0 {"to": ".sdlc/work/008-reopen-drafts/decision.md"}
    verdicts 0 {"next": "stop", "way": "hand", "mend": [], "reask": [], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    reply removed 0 {"next": "approve", "mend": [], "reask": [], "problems": []}

## Run 2

Session: 62ccabf0-cf3f-45a6-a1a0-e0996dd0cec6
Task: land-mend

### Call 1

Command:
    git diff --stat 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD; git status --short
Exit: 0
Output:
     plugins/factory/scripts/factory.py                 |   70 +-
     plugins/factory/scripts/landing.py                 |   16 +-
     plugins/factory/scripts/run_state.py               |    7 +-
     plugins/factory/skills/build/SKILL.md              |    6 +-
     .../board/changes/006-draft-purge/runs/stopped.md  |    2 +-
     .../board/changes/013-draft-rename/runs/stopped.md |    2 +-
     tests/prompts/mend-no-decision.txt                 |    1 +
     tests/prompts/mend-no-verdict.txt                  |    1 +
     tests/test_factory_agent.py                        |   73 +-
     tests/test_factory_loop.py                         |    7 +-
     tests/test_land.py                                 |   42 +-
     tests/test_prompts.py                              |   15 +
     55 files changed, 3277 insertions(+), 58 deletions(-)
     M .sdlc/work/301-missing-verdict-mends/runs/costs.jsonl
     M .sdlc/work/301-missing-verdict-mends/runs/land-step.md
     M .sdlc/work/301-missing-verdict-mends/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/301-missing-verdict-mends/build/land-1.behaviour.evidence.md
    ?? .sdlc/work/301-missing-verdict-mends/build/land-1.gate.md
    ?? .sdlc/work/301-missing-verdict-mends/reviews/land-1/
    ?? .sdlc/work/301-missing-verdict-mends/runs/land-times.jsonl

### Call 2

Command:
    ls .sdlc/work/301-missing-verdict-mends .sdlc/work/301-missing-verdict-mends/build .sdlc/work/301-missing-verdict-mends/reviews/*
Exit: 0
Output:
    round-2.gate.md
    round-2.md
    round-2.restart.md

    .sdlc/work/301-missing-verdict-mends/reviews/land-1:
    behaviour.md

    .sdlc/work/301-missing-verdict-mends/reviews/round-1:
    behaviour.md
    code.md
    docs.md

    .sdlc/work/301-missing-verdict-mends/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    ui.md
    ux.md

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver tests/test_factory_agent.py::test_a_verdict_after_prose_is_read tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_factory_loop.py::test_a_stop_names_its_way "tests/test_prompts.py" -k "mend or stop or verdict or decision or reply or approver or reviewer"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................                                                 [100%]
    24 passed, 79 deselected in 12.70s

### Call 4

Command:
    git diff 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD -- plugins tests AGENTS.md; ls .sdlc/work/301-missing-verdict-mends/checks.md
Exit: 1
Output:
    +    _ladder(root, capsys, claude, monkeypatch, "code", reply, "Reading the tests now.")
    +
    +
    +def test_an_approver_s_late_decision_is_mended_then_reasked_then_handed(
    +    tmp_path, capsys, claude, monkeypatch
    +) -> None:
    +    """301: an approver reply whose DECISION: runs on after a sentence of prose, so no line opens
    +    with it, is a `mend` for the approver, never a `rerun` that reads the same file again."""
    +    root = _change(tmp_path)
    +    folder = root / ".sdlc" / "work" / NAME
    +    _round(root, 1)
    +    decision = folder / "decision.md"
    +    decision.write_text("Every round passed. DECISION: READY\n\nFine.\n", encoding="utf-8")
    +    out = _verdicts(root, capsys)
    +    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    +    assert out["problems"] == [factory.NO_DECISION]
    +    _ladder(root, capsys, claude, monkeypatch, "approver", decision, "All good. DECISION: READY")


     def test_a_verifier_s_unread_answers_are_mended_once(tmp_path, capsys, claude, monkeypatch):

### Call 5

Command:
    mktemp -d /tmp/behaviour301.XXXXXX
Exit: 0
Output:
    /tmp/behaviour301.vhptFN

### Call 6

Command:
    mkdir -p /tmp/behaviour301.vhptFN/bin && cat > /tmp/behaviour301.vhptFN/e2e.py <<'EOF'
    import json, subprocess, sys
    from pathlib import Path

    tree, S = Path(sys.argv[1]), Path(sys.argv[2])
    sys.path.insert(0, str(tree / "tests"))
    import factory_helpers as h

    script = str(tree / "plugins/factory/scripts/factory.py")


    def run(root, *args):
        p = subprocess.run(["uv", "run", "--quiet", "--script", script, *args], cwd=root,
                           capture_output=True, text=True, encoding="utf-8")
        try:
            return p.returncode, json.loads(p.stdout)
        except ValueError:
            return p.returncode, {"raw": p.stdout[-600:], "err": p.stderr[-600:]}


    def show(label, res):
        code, o = res
        keys = ("next", "way", "mend", "reask", "problems", "refusals", "to", "raw", "err")
        print(label, code, json.dumps({k: o[k] for k in keys if k in o}))


    for role, name, text in (("code", "reviews/round-1/code.md", "I'll start by reading the diff.\n"),
                             ("approver", "decision.md", "Every round passed. DECISION: READY\n")):
        root = h._change(S / role)
        h._round(root, 1)
        folder = root / ".sdlc/work" / h.NAME
        (folder / name).write_text(text, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        agent = "approver" if role == "approver" else "reviewer-code"
        (folder / "runs" / f"{agent}.sessions").write_text("s-1\n", encoding="utf-8")
        print("=== ", role)
        show("verdicts", run(root, "verdicts", "008"))
        show("mend", run(root, "agent", "008", "--task", "mend", "--role", role))
        causes = folder / "runs/mend-causes"
        print("causes:", causes.read_text() if causes.exists() else "none")
        show("verdicts", run(root, "verdicts", "008"))
        show("reask", run(root, "agent", "008", "--task", "reask", "--role", role))
        show("verdicts", run(root, "verdicts", "008"))
        (folder / name).unlink()
        show("reply removed", run(root, "verdicts", "008"))
    EOF
    cat > /tmp/behaviour301.vhptFN/bin/claude <<'EOF'
    #!/usr/bin/env python3
    import json
    print(json.dumps({"type": "result", "subtype": "success", "is_error": False, "result": "Still reading. DECISION: READY", "session_id": "s-1", "total_cost_usd": 0, "usage": {}}))
    EOF
    chmod +x /tmp/behaviour301.vhptFN/bin/claude
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    PATH="/tmp/behaviour301.vhptFN/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour301.vhptFN/e2e.py "$PWD" /tmp/behaviour301.vhptFN
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ===  code
    verdicts 0 {"next": "stop", "way": "mend", "mend": ["code"], "reask": [], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    mend 0 {"to": ".sdlc/work/008-reopen-drafts/reviews/round-1/code.md"}
    causes: code 1 verdict-lines

    verdicts 0 {"next": "stop", "way": "reask", "mend": [], "reask": ["code"], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    reask 0 {"to": ".sdlc/work/008-reopen-drafts/reviews/round-1/code.md"}
    verdicts 0 {"next": "stop", "way": "hand", "mend": [], "reask": [], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    reply removed 0 {"next": "review", "mend": [], "reask": [], "problems": []}
    ===  approver
    verdicts 0 {"next": "stop", "way": "mend", "mend": ["approver"], "reask": [], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    mend 0 {"to": ".sdlc/work/008-reopen-drafts/decision.md"}
    causes: approver 1 decision-lines

    verdicts 0 {"next": "stop", "way": "reask", "mend": [], "reask": ["approver"], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    reask 0 {"to": ".sdlc/work/008-reopen-drafts/decision.md"}
    verdicts 0 {"next": "stop", "way": "hand", "mend": [], "reask": [], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    reply removed 0 {"next": "approve", "mend": [], "reask": [], "problems": []}

### Call 8

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/301-missing-verdict-mends/runs/costs.jsonl
     M .sdlc/work/301-missing-verdict-mends/runs/land-step.md
     M .sdlc/work/301-missing-verdict-mends/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/301-missing-verdict-mends/build/land-1.behaviour.evidence.md
    ?? .sdlc/work/301-missing-verdict-mends/build/land-1.gate.md
    ?? .sdlc/work/301-missing-verdict-mends/reviews/land-1/
    ?? .sdlc/work/301-missing-verdict-mends/runs/land-times.jsonl

## Run 3

Session: adc844d3-6981-486a-b5b3-2cdbf43acc28
Task: land-reask

### Call 1

Command:
    git diff 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    2 +
     .sdlc/work/301-missing-verdict-mends/runs/step.md  |    6 +
     AGENTS.md                                          |   11 +-
     plugins/factory/README.md                          |    5 +-
     plugins/factory/prompts/mend.md                    |    8 +
     plugins/factory/scripts/factory.py                 |   70 +-
     plugins/factory/scripts/landing.py                 |   16 +-
     plugins/factory/scripts/run_state.py               |    7 +-
     plugins/factory/skills/build/SKILL.md              |    6 +-
     .../board/changes/006-draft-purge/runs/stopped.md  |    2 +-
     .../board/changes/013-draft-rename/runs/stopped.md |    2 +-
     tests/prompts/mend-no-decision.txt                 |    1 +
     tests/prompts/mend-no-verdict.txt                  |    1 +
     tests/test_factory_agent.py                        |   73 +-
     tests/test_factory_loop.py                         |    7 +-
     tests/test_land.py                                 |   42 +-
     tests/test_prompts.py                              |   15 +
     55 files changed, 3277 insertions(+), 58 deletions(-)

### Call 2

Command:
    ls -R .sdlc/work/301-missing-verdict-mends
Exit: 0
Output:
    test.md
    ui.md
    ux.md

    .sdlc/work/301-missing-verdict-mends/runs:
    approver.sessions
    builder.sessions
    costs.jsonl
    land-step.md
    land-times.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    step.md

### Call 3

Command:
    ls .sdlc/work/301-missing-verdict-mends/checks.md; git status --short; git diff 7deadbbee2918490e83bb348bf224f2c462eb1be...HEAD -- plugins tests AGENTS.md
Exit: 0
Output:
    ?? .sdlc/work/301-missing-verdict-mends/runs/mended
    diff --git a/AGENTS.md b/AGENTS.md
    index d4288ab3..c29091ad 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -384,11 +384,12 @@ the commands their claims rest on, which `evidence_problems()` alone judges agai
     own `exit:` lines, by the rules `plugins/factory/scripts/evidence.py`'s docstring states, loaded
     and bound as `landing.py` is; a reply whose evidence fails,
     holding verdict or decision lines that disagree, none of them first (`opening()`, `preamble()`,
    -`decision_preamble()`), a READY decision that leaves an open default it may not carry to the landing
    -(`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-
    -ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    -`factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    -mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    +`decision_preamble()`), or none at all (`unanswered()`), a READY decision
    +that leaves an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no
    +reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of
    +backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a
    ...
    </persisted-output>

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver tests/test_factory_agent.py::test_a_verdict_after_prose_is_read tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_factory_loop.py::test_a_stop_names_its_way "tests/test_prompts.py" -k "mend or stop or verdict or decision or reply or approver or reviewer"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................                                                 [100%]
    24 passed, 79 deselected in 22.85s

### Call 5

Command:
    ls -la /tmp/behaviour301.vhptFN /tmp/behaviour301.vhptFN/bin
Exit: 0
Output:
    /tmp/behaviour301.vhptFN:
    total 8
    drwx------@   6 <term>  wheel    192  7 Dec 21:09 .
    drwxrwxrwt  386 root       wheel  12352  7 Dec 21:11 ..
    drwxr-xr-x@   3 <term>  wheel     96  7 Dec 21:09 approver
    drwxr-xr-x@   3 <term>  wheel     96  7 Dec 21:09 bin
    drwxr-xr-x@   3 <term>  wheel     96  7 Dec 21:09 code
    -rw-r--r--@   1 <term>  wheel   1843  7 Dec 21:09 e2e.py

    /tmp/behaviour301.vhptFN/bin:
    total 8
    drwxr-xr-x@ 3 <term>  wheel   96  7 Dec 21:09 .
    drwx------@ 6 <term>  wheel  192  7 Dec 21:09 ..
    -rwxr-xr-x@ 1 <term>  wheel  213  7 Dec 21:09 claude

### Call 6

Command:
    S=$(mktemp -d /tmp/behaviour301.XXXXXX) && cp -R /tmp/behaviour301.vhptFN/bin /tmp/behaviour301.vhptFN/e2e.py "$S"/ && echo "$S"
Exit: 0
Output:
    /tmp/behaviour301.PunRwa

### Call 7

Command:
    PATH="/tmp/behaviour301.PunRwa/bin:$PATH" PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour301.PunRwa/e2e.py "$PWD" /tmp/behaviour301.PunRwa
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ===  code
    verdicts 0 {"next": "stop", "way": "mend", "mend": ["code"], "reask": [], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    mend 0 {"to": ".sdlc/work/008-reopen-drafts/reviews/round-1/code.md"}
    causes: code 1 verdict-lines

    verdicts 0 {"next": "stop", "way": "reask", "mend": [], "reask": ["code"], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    reask 0 {"to": ".sdlc/work/008-reopen-drafts/reviews/round-1/code.md"}
    verdicts 0 {"next": "stop", "way": "hand", "mend": [], "reask": [], "problems": ["reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)"]}
    reply removed 0 {"next": "review", "mend": [], "reask": [], "problems": []}
    ===  approver
    verdicts 0 {"next": "stop", "way": "mend", "mend": ["approver"], "reask": [], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    mend 0 {"to": ".sdlc/work/008-reopen-drafts/decision.md"}
    causes: approver 1 decision-lines

    verdicts 0 {"next": "stop", "way": "reask", "mend": [], "reask": ["approver"], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    reask 0 {"to": ".sdlc/work/008-reopen-drafts/decision.md"}
    verdicts 0 {"next": "stop", "way": "hand", "mend": [], "reask": [], "problems": ["decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)"]}
    reply removed 0 {"next": "approve", "mend": [], "reask": [], "problems": []}

