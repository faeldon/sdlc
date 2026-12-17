# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 858e9b75-1d7f-42df-8f30-fa167f2c20f7
Task: review

### Call 1

Command:
    cd .sdlc/work/418-landing-fix-to-own-records-is-a-fix && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Waited: 426.8
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/418-landing-fix-to-own-records-is-a-fix && git diff $(git merge-base HEAD main) --stat | tail -5; git diff $(git merge-base HEAD main) -- plugins tests | head -150
Exit: 0
Output:
    +        {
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

### Call 3

Command:
    uv run --group dev pytest tests/test_train.py -q -k "fix_edits_only_its_checks or fix_that_removes_a_check" -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 287 deselected in 14.12s

