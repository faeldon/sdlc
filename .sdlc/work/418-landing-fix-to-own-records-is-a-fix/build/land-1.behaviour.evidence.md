# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2ab6090c-1fb3-49d7-bee5-cd1933b2f14c
Task: land-review

### Call 1

Command:
    cd .sdlc/work/418-landing-fix-to-own-records-is-a-fix && ls; cat intent.md; ls build; git diff ba535dd84d072cafbae5638d72efe3e43bb9ddd5...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/code.md                        |  20 ++
     .../reviews/round-1/docs.md                        |   7 +
     .../reviews/round-1/security.md                    |  18 ++
     .../reviews/round-1/test.md                        |  19 ++
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   7 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  34 +++
     .../runs/machine-waits.jsonl                       |  20 ++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/landing.py                 |  18 +-
     tests/test_train.py                                |  43 ++++
     28 files changed, 763 insertions(+), 5 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/418-landing-fix-to-own-records-is-a-fix && git diff ba535dd84d072cafbae5638d72efe3e43bb9ddd5...HEAD -- plugins tests; ls .sdlc/work/418-landing-fix-to-own-records-is-a-fix/checks.md
Exit: 1
Output:
    +            f"{one}:builder": {"write": {f".sdlc/work/{one}/checks.md": shorter}},
    +            "approver": {"reply": "CHECKS: HARMLESS\n\nA check removed; the rest only tests.\n"},
    +        },
    +    )
    +    code, out, err = _loop(root, capsys)
    +    assert (code, out.get("done")) == (0, True), (out, err)
    +    assert out["landed"] == [one] and out["ejected"] == [], out
    +    steps = [ln.removeprefix("train: ") for ln in err.splitlines() if ln.startswith("train: ")]
    +    rest = [step.split()[0] for step in steps[steps.index(f"fix {one}") + 1 :]]
    +    assert "stopped" not in rest and rest.count("gate") == 1, steps
    +    assert rest.index("gate") < rest.index("checks"), steps
    +    assert [c["change"] for c in calls() if c["agent"] == "approver"] == [one], calls()
    +    own = _closes(root)[one]
    +    assert _git(root, "show", f"{own}:.sdlc/work/{one}/checks.md") == shorter.strip()
    +
    +
     @needs_uv
     def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):
         """185 R6: `agent --task land-checks` refuses a change no live train names, and one whose
    (eval):1: no matches found: .sdlc/work/418-landing-fix-to-own-records-is-a-fix/checks.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/418-landing-fix-to-own-records-is-a-fix && uv run --group dev pytest tests/test_train.py::test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate -q -p no:cacheprovider
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 46.97s

