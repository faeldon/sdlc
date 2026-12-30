# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bbba4937-a15a-471b-924f-89f8c712f019
Task: patch

### Call 1

Command:
    ls .sdlc/work/691-landing-tests-split-by-subject/build/; cat .sdlc/work/691-landing-tests-split-by-subject/build/patch-1.md 2>/dev/null | head -30; grep -n "D2" .sdlc/work/691-landing-tests-split-by-subject/decisions.md; grep -n 'raised by {r' plugins/factory/scripts/landing.py; uv run --group dev pytest -q "tests/test_land_question.py::test_an_assumed_default_names_each_line_it_replaced" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    3:- [x] D1 (builder round 1, default): Show who raised a replaced default in the ledger's own words (`raised by security round 1`) rather than reworded (`the security reviewer in round 1`)? Going ahead with the ledger's words. → settled by
    8:- [x] D2 (code round 1, default): The intent asks for "the ledger's own words" for who raised a replaced default, and the builder showed `raised by security round 1`. I agree and don't override it. → decided: the assumed default, confirme
    1204:        replaced = "; ".join(f"{r['id']}, raised by {r['source']}" for r in d["replaces"])
    1 passed in 0.28s

### Call 2

Command:
    cat .sdlc/work/691-landing-tests-split-by-subject/build/patch-1.ask.md | head -40
Exit: 0
Stages: 0 0
Output:
    ANSWER: D2
    BASE-TREE: 2f4ea292c67420ff67f5d65b177e2575b81adfa0
    UNTRACKED: tests/land_helpers.py
    UNTRACKED: tests/test_close_lock.py
    UNTRACKED: tests/test_land_base.py
    UNTRACKED: tests/test_land_checks.py
    UNTRACKED: tests/test_land_question.py
    UNTRACKED: tests/test_train_gate.py
    UNTRACKED: tests/test_train_loop.py
    UNTRACKED: tests/test_train_marshal.py
    UNTRACKED: tests/test_train_patch.py
    UNTRACKED: tests/test_train_resolve.py
    UNTRACKED: tests/train_helpers.py

