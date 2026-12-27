# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: feb301c0-ffe1-4e1f-86e1-20287bdbfdc6
Task: review

### Call 1

Command:
    cd .sdlc/work/636-unseen-cases-under-their-head && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -100; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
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
    34e9f168 Close 632-landing-runs-once-on-the-yes
    c9573fba The landing's one yes runs its cases and checks once, on the tree that lands
    35ccf91d Close 631-tunes-point-to-each-other
    00e60de2 The factory's tune and the retrospective point to each other's tune
    12d11359 Close 633-idea-case-passes-its-own-endings

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/636-unseen-cases-under-their-head && git status --short | head; git diff HEAD --stat | tail; git diff HEAD -- plugins AGENTS.md tests | head -250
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
    uv run --group dev pytest -q -n 2 tests/test_land.py -k "unseen or cases_result_is_seen or cases_unseen or single_line_land" 2>&1 | tail -8
    git stash list >/dev/null; grep -n "one place" AGENTS.md plugins/factory/README.md plugins/factory/scripts/landing.py | head
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 0.37s
    AGENTS.md:333:`checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it
    AGENTS.md:337:the one place it runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]`
    AGENTS.md:340:the one place it commits, through `sdlc`'s own `ship` and `close`, but for `tune --commit`, which
    plugins/factory/README.md:1984:(`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's
    plugins/factory/README.md:2088:`land-verdicts`, the one place
    plugins/factory/scripts/landing.py:3:What lives here is the factory's one place that commits: `land` (`cmd_land()`,
    plugins/factory/scripts/landing.py:18:`factory.py` keeps `agent` (the landing tasks included, the one place the factory runs `claude`, a

