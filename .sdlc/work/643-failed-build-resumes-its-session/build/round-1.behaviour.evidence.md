# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fcbc6f70-11e2-4c4c-91b0-6c79e52ea32d
Task: review

### Call 1

Command:
    cd .sdlc/work/643-failed-build-resumes-its-session && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md
Exit: 1
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 5a0893e6c683a5f41bfad2ed2ef84bc8ec78346f
    Untracked: 1
    Changed: c37f7e1be8f89f77eed6cbffe3235d3bab82f85b0f842d747e864c831dbe2938
    Build: d52e681ec311b2f9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 463.2s, ended 2026-12-28T00:03:53Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)

### Call 2

Command:
    git log --oneline -3 && git diff $(git merge-base HEAD main) --stat | tail -15 && git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py plugins/factory/agents plugins/factory/README.md | head -300
Exit: 0
Output:
    +        if again:
    +            try:
    +                mark_failed_build(root, folder, f"{session} {rnd} resumed")
    +            except OSError as e:
    +                return emit({"refusals": [f"couldn't record the build's resume: {e}"]}, 1)
             # What a new session starts with, before it runs (454 R5): the last check that can refuse.
             if not resumed:
                 row = {"session": session, "role": role, "model": model, "effort": effort,
    @@ -12217,6 +12276,11 @@ def cmd_agent(
             if rerun:
                 # The rerun didn't happen, so it is still owed (468 R13).
                 _drop_line(folder / run_records.MENDED, f"{role} {rnd} {OUTSIDE}")
    +        # A build that failed is resumed by the next for its report (643); one unrecorded is
    +        # built afresh, as before.
    +        if task == "build" and not stopped and not again:
    +            with suppress(OSError):
    +                mark_failed_build(root, folder, f"{session} {rnd}")
             return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)
         target.parent.mkdir(parents=True, exist_ok=True)
         # The last reply that holds the role's answer, else the last: a background task's notice

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- tests | head -90; uv run --group dev pytest -q -n 2 tests/test_factory_agent.py tests/test_prompts.py -k "failed or report_again or report-again or resume" 2>&1 | tail -8
Exit: 0
Output:
    +    c.mp.setattr(factory, "failed_build", lambda root, folder, session, rnd: session == "s-b")
    +    return c.task(_state(), "build", "builder")
    +
    +
     def _state(**over) -> dict:
         state = {
             "next": "build", "round": 1, "missing": [], "rounds": [], "reworked": None,
    @@ -617,6 +626,7 @@ CASES: dict[str, Callable[[Case], str]] = {
         "build-restart-reconsider-words": lambda c: _restart(c, reconsider=True, words=True),
         "build-upgraded": lambda c: c.task(_state(round=2, upgraded=UPGRADE), "build", "builder"),
         "build-skip": _build_skip,
    +    "build-report-again": _build_report_again,
         "fix": lambda c: c.task(_state(next="fix", round=2), "fix", "builder"),
         "review": lambda c: c.task(_state(next="review", missing=["code"]), "review", "code"),
         "review-upgraded": lambda c: c.task(
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 1.67s

