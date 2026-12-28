# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 67bc1673-6c84-4b39-b084-8b42a888a7da
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/659-tidy-after-trimmed-reviews/.sdlc/work/659-tidy-after-trimmed-reviews && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -20
Exit: 0
Stages: 0 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 18ca0dfe3824f4d45e09a1b1cf3beea60d5543cb
    Changed: 0ed37d61e872ece82adf0bd89024917d2c68df53cf9b43933b802976a8ebe809
    Build: ce7a3e78a9bcbdcb
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 657.2s, ended 2026-12-28T10:33:47Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, finding): Seed 2026-12-28-25's premise doesn't hold. `_record_land()` carries a round's `LEFT-OUT:` lines into every later step of that round, `close` included. The board reads them from that record until close re

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/659-tidy-after-trimmed-reviews && git status --short | head; git diff main --stat 2>/dev/null | tail -8; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index b5cecc53..7f392612 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -205,10 +205,11 @@ and `paths`):

     > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
     > runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    -> <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    -> builder's first report skips with a reason, plus one docs-only round when the last keeps only doc
    -> changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
    -> ux reviewers, which start <serve>, each left out of a round whose screenshots match the base's,
    +> <rounds> rounds (or <light reviewers> in up to <light rounds>, less the <skippable> reviewer, if
    +> its builder's first report skips it with a reason, plus one docs-only round when the last keeps
    +> only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>,
    +> the ui and ux reviewers, which start <serve>, each left out of a round whose screenshots match the
    +> base's,
     > an arbiter weighs each round's findings, the approver decides,
     > its acceptance checks run before stage: test when every command is on the read-only list, at most
     > <max_runs> agent runs, agents in <mode>, all left uncommitted at stage: test?`

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- tests/test_board.py tests/test_factory_depth.py | grep '^[+-]def\|^+.*less' | head; uv run --group dev pytest -q tests/test_factory_depth.py tests/test_board.py -k "skip or left_out or left or clause or light" -n 2 2>&1 | tail -5; python3 - <<'E'
    import importlib.util as u
    s=u.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=u.module_from_spec(s);s.loader.exec_module(m)
    print(m.skips_clause({"skippable":["behaviour"]}));print(m.skips_clause({"skippable":["behaviour","docs"]}));print(repr(m.skips_clause({})))
    E
    grep -c 'light=True' tests/test_train.py; grep -n 'def _repo\|def _three' tests/test_train.py
Exit: 0
Output:
    +        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
    +        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it "
    +        "(code and behaviour, less the behaviour reviewer, if its builder skips it), plus one "
    +        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
    +        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
    +    assert ", less " not in said and ", less " not in _preview(root, capsys)["preview"]
    +def test_the_build_question_names_one_skippable_reviewer_singly(tmp_path, capsys) -> None:
    +    builder's prompt names it; several read `less any of …` as before."""
    +        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
    bringing up nodes...

    ........................................................................ [ 54%]
    ............................................................             [100%]
    132 passed in 10.68s
    , less the behaviour reviewer, if its builder's first report skips it with a reason
    , less any of behaviour and docs its builder's first report skips with a reason
    ''
    0
    829:def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:
    1036:def _three(

