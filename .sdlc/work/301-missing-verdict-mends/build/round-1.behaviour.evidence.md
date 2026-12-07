# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 829e8994-201d-4a48-b69d-9f4c657f5313
Task: review

### Call 1

Command:
    ls .sdlc/work/301-missing-verdict-mends .sdlc/work/301-missing-verdict-mends/build; git status --short; git log --oneline -5; git diff --stat main
Exit: 0
Output:
     M tests/test_factory_loop.py
     M tests/test_prompts.py
    ?? .sdlc/work/301-missing-verdict-mends/
    ?? tests/prompts/mend-no-decision.txt
    ?? tests/prompts/mend-no-verdict.txt
    3efe09ad File 2026-12-07-28
    e90673cc Close 294-open-a-waiting-seed-held
    695ed58e A seed waiting on opened seeds can be opened now and held on their changes
    f6d204ea Close 296-factory-test-gaps
    58a7c07d Close five gaps the factory's test reviewers left in its tests
     AGENTS.md                             | 11 +++---
     plugins/factory/README.md             |  5 ++-
     plugins/factory/prompts/mend.md       |  8 ++++
     plugins/factory/scripts/factory.py    | 57 ++++++++++++++++++---------
     plugins/factory/scripts/run_state.py  |  7 ++--
     plugins/factory/skills/build/SKILL.md |  6 +--
     tests/test_factory_agent.py           | 73 ++++++++++++++++++++++++++++++++---
     tests/test_factory_loop.py            |  7 +++-
     tests/test_prompts.py                 | 15 +++++++
     9 files changed, 149 insertions(+), 40 deletions(-)

### Call 2

Command:
    git diff main -- plugins AGENTS.md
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

### Call 3

Command:
    git diff main -- tests; head -50 tests/prompts/mend-no-verdict.txt tests/prompts/mend-no-decision.txt
Exit: 0
Output:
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
    ==> tests/prompts/mend-no-verdict.txt <==
    Your reply holds no VERDICT: line, so the script can't read your verdict: it reads only a line that starts with VERDICT: PASS or VERDICT: CHANGES, never one inside a sentence. Finish your review, then reply again, the whole reply, with one
    ==> tests/prompts/mend-no-decision.txt <==
    Your reply holds no DECISION: line, so the script can't read your decision: it reads only a line that starts with DECISION: READY or DECISION: ESCALATE, never one run on after a sentence. Reply again, the whole reply, with one DECISION: lin

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver tests/test_factory_agent.py::test_a_second_reply_never_replaces_the_verdict tests/test_factory_agent.py::test_a_verdict_after_prose_is_read tests/test_factory_loop.py::test_a_stop_names_its_way "tests/test_prompts.py"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 61.45s (0:01:01)

### Call 5

Command:
    grep -n "VERDICT_RE =\|DECISION_RE =\|NO_DECISION\b\|def _no_verdict\|def preamble\|def opening\|MEND_MARKERS\|decision.md\"\|def decision_preamble" plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py | head -60; grep -n "def _change\b\|def _round\b\|def _verdicts\b\|def _run\b\|def _review\b\|def claude\b\|^from\|^import\|^factory\|spec_from_file" tests/test_factory_agent.py tests/test_factory_loop.py
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:850:    decision = folder / "decision.md"
    plugins/factory/scripts/landing.py:231:    path = folder / "decision.md"
    plugins/factory/scripts/landing.py:318:    path = folder / "decision.md"
    plugins/factory/scripts/landing.py:343:    path = folder / "decision.md"
    tests/test_factory_agent.py:8:from __future__ import annotations
    tests/test_factory_agent.py:10:import json
    tests/test_factory_agent.py:11:import re
    tests/test_factory_agent.py:12:import subprocess
    tests/test_factory_agent.py:13:import sys
    tests/test_factory_agent.py:14:from datetime import datetime
    tests/test_factory_agent.py:15:from pathlib import Path
    tests/test_factory_agent.py:17:import pytest
    tests/test_factory_agent.py:18:from factory_helpers import (
    tests/test_factory_loop.py:8:from __future__ import annotations
    tests/test_factory_loop.py:10:import copy
    tests/test_factory_loop.py:11:import inspect
    tests/test_factory_loop.py:12:import re
    tests/test_factory_loop.py:13:from pathlib import Path
    tests/test_factory_loop.py:15:import pytest
    tests/test_factory_loop.py:16:from factory_helpers import (

### Call 6

Command:
    grep -n "^def \|^NAME\|^factory\|FAKE_CLAUDE\|^@" tests/factory_helpers.py | head -70; sed -n 295,310p plugins/factory/scripts/factory.py; sed -n 1961,2050p plugins/factory/scripts/factory.py; sed -n 2285,2320p plugins/factory/scripts/factory.py; sed -n 2695,2735p plugins/factory/scripts/factory.py; sed -n 225,330p plugins/factory/scripts/run_state.py
Exit: 0
Output:
            out["next"], out["round"] = "build", 1
        elif unreviewed and out["directing"] and not (gate and gate["current"] == "FAIL"):
            # A build no review has started on is sent the person's words first; a red gate's fix
            # carries them itself (273 R4, R6).
            out["next"], out["round"] = "direct", built
        elif waiting and park and now < factory._stamp_time(park["retry"]):
            out["next"], out["round"] = "parked", built
        elif waiting:
            out["next"], out["round"] = "gate", built
        elif unreviewed and gate and gate["current"] == "FAIL":
            out["next"], out["round"] = "fix", built
        elif unreviewed:
            # A round only answers wrote is reviewed by the list its delta calls for (257).
            expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
            out["next"], out["round"], out["missing"] = "review", built, list(expected)
        elif not last["complete"]:
            out["next"], out["round"] = "review", last["round"]
            reading = _docs_at(docs, last["round"]) or run["answered"].get(last["round"])
            expected = (reading or run)["reviewers"]
            out["missing"] = [r for r in expected if r not in last["reviews"]]

### Call 7

Command:
    d=$(mktemp -d /tmp/b301.XXXXXX) && cat > $d/e2e.py <<'EOF'
    import subprocess, sys, json, tempfile
    from pathlib import Path
    W = Path(sys.argv[1])
    sys.path.insert(0, str(W / "tests"))
    sys.dont_write_bytecode = True
    from factory_helpers import _change, _round, NAME

    F = str(W / "plugins/factory/scripts/factory.py")

    def verdicts(root):
        p = subprocess.run(["uv", "run", "--quiet", "--script", F, "verdicts", "008"], cwd=root,
                           capture_output=True, text=True, encoding="utf-8")
        try:
            o = json.loads(p.stdout)
        except ValueError:
            return p.returncode, p.stdout, p.stderr
        return p.returncode, {k: o.get(k) for k in ("next", "way", "mend", "reask", "missing", "problems")}

    def case(label, rel, text, mended=None):
        root = _change(Path(tempfile.mkdtemp(dir=W_TMP)))
        folder = root / ".sdlc/work" / NAME
        _round(root, 1)
        path = folder / rel
        if text is None:
            path.unlink(missing_ok=True)
        else:
            path.write_text(text, encoding="utf-8")
        print(label, verdicts(root))
        if mended:
            (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs/mended").write_text(f"{mended} 1\n", encoding="utf-8")
            print(label, "after mend", verdicts(root))

    W_TMP = sys.argv[2]
    case("code-no-verdict", "reviews/round-1/code.md", "I'll start by reading the diff.\n", "code")
    case("code-empty", "reviews/round-1/code.md", "")
    case("behaviour-truncated", "reviews/round-1/behaviour.md", "I'll start by reading.\n")
    case("decision-late", "decision.md", "Every round passed. DECISION: READY\n\nFine.\n", "approver")
    case("code-missing", "reviews/round-1/code.md", None)
    case("changes-no-change", "reviews/round-1/code.md", "VERDICT: CHANGES\n")
    EOF
    uv run --group dev python -B $d/e2e.py "$PWD" $d
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    code-no-verdict (0, {'next': 'stop', 'way': 'mend', 'mend': ['code'], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)']})
    code-no-verdict after mend (0, {'next': 'stop', 'way': 'reask', 'mend': [], 'reask': ['code'], 'missing': [], 'problems': ['reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gi
    code-empty (0, {'next': 'stop', 'way': 'mend', 'mend': ['code'], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)']})
    behaviour-truncated (0, {'next': 'stop', 'way': 'mend', 'mend': ['behaviour'], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/behaviour.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it
    decision-late (0, {'next': 'stop', 'way': 'mend', 'mend': ['approver'], 'reask': [], 'missing': [], 'problems': ['decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)']})
    decision-late after mend (0, {'next': 'stop', 'way': 'reask', 'mend': [], 'reask': ['approver'], 'missing': [], 'problems': ['decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)']
    code-missing (0, {'next': 'review', 'way': None, 'mend': [], 'reask': [], 'missing': ['code'], 'problems': []})
    changes-no-change (0, {'next': 'stop', 'way': 'rerun', 'mend': [], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/code.md says VERDICT: CHANGES but lists no - CHANGE: line']})

### Call 8

Command:
    sed -n 205,224p plugins/factory/scripts/run_state.py; sed -n 6470,6500p plugins/factory/scripts/factory.py; git status --short
Exit: 0
Output:
            for p in problems
        } or {"other"}
        return [c for c in MEND_CAUSE_NAMES if c in found]


    def mend_problems(
        root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path
    ) -> list[str]:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_factory_agent.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
    ?? .sdlc/work/301-missing-verdict-mends/
    ?? tests/prompts/mend-no-decision.txt
    ?? tests/prompts/mend-no-verdict.txt

### Call 9

Command:
    d=$(mktemp -d /tmp/b301base.XXXXXX) && git archive main plugins scripts templates defaults guide .claude-plugin tests pyproject.toml uv.lock | tar -x -C $d && cp tests/test_factory_agent.py $d/tests/ && uv run --project $d --directory $d --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed
Exit: 1
Output:
            """301: an approver reply whose DECISION: runs on after a sentence of prose, so no line opens
            with it, is a `mend` for the approver, never a `rerun` that reads the same file again."""
            root = _change(tmp_path)
            folder = root / ".sdlc" / "work" / NAME
            _round(root, 1)
            decision = folder / "decision.md"
            decision.write_text("Every round passed. DECISION: READY\n\nFine.\n", encoding="utf-8")
            out = _verdicts(root, capsys)
    >       assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...SS', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision': None,
    E       assert ('stop', 'rerun', []) == ('stop', 'mend', ['approver'])
    E
    E         At index 1 diff: 'rerun' != 'mend'
    E         Use -v to get more diff

    tests/test_factory_agent.py:668: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed
    FAILED tests/test_factory_agent.py::test_an_approver_s_late_decision_is_mended_then_reasked_then_handed
    2 failed in 3.02s

### Call 10

Command:
    ls -d /tmp/b301.*/e2e.py
Exit: 0
Output:
    /tmp/b301.2cEqR8/e2e.py

### Call 11

Command:
    uv run --group dev python -B /tmp/b301.2cEqR8/e2e.py <path-to-clone>/.claude/worktrees/301-missing-verdict-mends /tmp/b301.2cEqR8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    code-no-verdict (0, {'next': 'stop', 'way': 'mend', 'mend': ['code'], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)']})
    code-no-verdict after mend (0, {'next': 'stop', 'way': 'reask', 'mend': [], 'reask': ['code'], 'missing': [], 'problems': ['reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gi
    code-empty (0, {'next': 'stop', 'way': 'mend', 'mend': ['code'], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)']})
    behaviour-truncated (0, {'next': 'stop', 'way': 'mend', 'mend': ['behaviour'], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/behaviour.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it
    decision-late (0, {'next': 'stop', 'way': 'mend', 'mend': ['approver'], 'reask': [], 'missing': [], 'problems': ['decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)']})
    decision-late after mend (0, {'next': 'stop', 'way': 'reask', 'mend': [], 'reask': ['approver'], 'missing': [], 'problems': ['decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the only answer it gives)']
    code-missing (0, {'next': 'review', 'way': None, 'mend': [], 'reask': [], 'missing': ['code'], 'problems': []})
    changes-no-change (0, {'next': 'stop', 'way': 'rerun', 'mend': [], 'reask': [], 'missing': [], 'problems': ['reviews/round-1/code.md says VERDICT: CHANGES but lists no - CHANGE: line']})

