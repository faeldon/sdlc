# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 038267f2-f239-44ae-8747-f982ce9f6379
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/636-unseen-cases-under-their-head; ls .sdlc/work/636-unseen-cases-under-their-head; cat .sdlc/work/636-unseen-cases-under-their-head/intent.md; cat .sdlc/work/636-unseen-cases-under-their-head/checks.md; git diff 8fa7f01d4df3f14aa2b2cfcf08fb32b65ef1d242...HEAD --stat; cat .sdlc/work/636-unseen-cases-under-their-head/build/round-*.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 590.4s, ended 2026-12-27T12:56:31Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 63b4798db98397bc3f65ca826258873b769bd74d
    Changed: 4468dc01399d059ab13620cf630c3d91b1f707ef53bc51323c188c7cc548065c
    Remote: round_remote
    Build: a8310e7040772d2d
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/636-unseen-cases-under-their-head; git diff 8fa7f01d4df3f14aa2b2cfcf08fb32b65ef1d242...HEAD -- plugins/factory/scripts/landing.py tests/test_land.py plugins/factory/README.md AGENTS.md | head -250
Exit: 0
Stages: 0 0
Output:
    +    unseen, as no record or no entry does."""
    +    folder = tmp_path / "001-a"
    +    folder.mkdir()
    +    factory._note_line(folder, factory.CASES_RE, "Skill evals: skipped, declined at landing")
    +    result = "skipped: declined at landing"
    +    head = ["001-a — a title", "  Impact: none proposed"]
    +    elsewhere = [*head, "  Shown at landing:", f"  - {result}"]
    +    under = [*head, "  Skills' cases (at most $5): one", f"  - {result}"]
    +
    +    def unseen(lines: list[str] | None) -> list[str]:
    +        record = None if lines is None else {"changes": {"001-a": {"lines": lines}}}
    +        return factory.landing.unseen_cases(tmp_path, folder, record)
    +
    +    assert unseen(elsewhere) == [result]
    +    assert unseen(under) == []
    +    assert unseen(None) == [result]
    +    assert unseen([]) == [result]
    +
    +
     # ------------------------------------------------------- landing through a pull request (527)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/636-unseen-cases-under-their-head; uv run --group dev pytest tests/test_land.py -q -k "seen_only_under or single_line_land_blocks" -p no:cacheprovider 2>&1 | tail -5; grep -n "cmd_seed_spec\|cmd_autopilot_agent" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 347 deselected in 0.55s
    6730:    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    12375:        return cmd_autopilot_agent(root, args.task, args.seed)
    12382:        return cmd_seed_spec(root, args.id, args.revise, args.recheck)
    12416:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    14278:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:

