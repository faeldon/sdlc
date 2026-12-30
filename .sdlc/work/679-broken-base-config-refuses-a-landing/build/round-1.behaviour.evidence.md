# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 80d135e3-f34f-4a14-b77a-c50ad1471354
Task: review

### Call 1

Command:
    cd .sdlc/work/679-broken-base-config-refuses-a-landing && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 653c19b9d44c656e04312e770a48a6a6f5f52f04
    Changed: 04c445eaf3860705e1e3d1644df6fc6b1a18a37f084f25d58c47b43473c84f34
    Build: f8f90dc760564035
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 440.2s, ended 2026-12-30T00:19:36Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    f4c53204 Status shows its seed counts whenever a seed is in progress
    453adaf5 File 2026-12-30-10
    c1fdf2a6 File 2026-12-30-3, 2026-12-30-4, 2026-12-30-5, 2026-12-30-6, 2026-12-30-7, 2026-12-30-8

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/679-broken-base-config-refuses-a-landing && git status --short | head; git diff HEAD --stat | tail -12; git diff HEAD -- scripts plugins | head -400
Exit: 0
Stages: 0 0
Output:
         pubs: list[dict] = []  # each unit's tag and command, the implicit unit's alone before units
         if named:
    @@ -12229,6 +12259,8 @@ def cmd_register_move(
             refusals.append(f"the main checkout ({home}) has uncommitted changes: commit them or set "
                             "them aside, and run it again")  # fmt: skip
         land = report["land"] = _base_land(home, cfg)
    +    if not in_flight and (why := _base_land_refusal(home, cfg)):
    +        refusals.append(why)
         if refusals:
             return emit(1)
         repo = _move_repo(home, cfg)
    @@ -16416,6 +16448,8 @@ def cmd_setup_commit(
         elif not report["commit"]:
             refusals.append("nothing to commit: no path named differs from HEAD")
         land, in_flight = _base_land(home, cfg), "setup" in record_proposals(home)
    +    if not in_flight and (why := _base_land_refusal(home, cfg)):
    +        refusals.append(why)
         if check_only:
             report["land"] = land
         if land != LAND_MODES[0] or in_flight:

### Call 3

Command:
    git diff HEAD -- tests | grep '^+def test\|^+    def test'; uv run --group dev pytest -q -n 2 tests/test_pull_request.py tests/test_release_pull_request.py tests/test_record_pull_request.py tests/test_register_move.py tests/test_land_pr.py tests/test_land.py -k "parse or unread or broken" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    +def test_an_unparsable_base_config_refuses_the_close(
    +def test_an_unparsable_base_config_refuses_a_drop(
    +def test_a_base_with_no_config_still_lands_locally(
    +def test_an_unparsable_base_config_is_refused(tmp_path, fake, remote, capsys, kind) -> None:
    +def test_an_unparsable_base_config_refuses_the_move(tmp_path, fake, remote, capsys) -> None:
    +def test_an_unparsable_base_config_refuses_the_release(tmp_path, fake, remote, capsys) -> None:
    +def test_publish_refuses_on_an_unparsable_base_config(tmp_path, fake, remote, capsys) -> None:
    bringing up nodes...
    bringing up nodes...

    ..........................                                               [100%]
    26 passed in 5.68s

