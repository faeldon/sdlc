# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 63ad4d2c-11c2-4e17-b2de-f221dd16dd2b
Task: land-review

### Call 1

Command:
    git diff b19b9cd0b762ecdb8ddd4a9476c0a37e12039ee2...HEAD --stat && cat .sdlc/work/655-budget-warning-reads-again/intent.md && ls .sdlc/work/655-budget-warning-reads-again .sdlc/work/655-budget-warning-reads-again/build; cat .sdlc/work/655-budget-warning-reads-again/checks.md
Exit: 1
Output:
    `_billing_cache` and `_billing_calls`. Then CONTRIBUTING.md's paragraph: a warning is checked
    against a new read first, so a raise clears it at the next gate; `budget --fresh` remains for the
    figures.
    .sdlc/work/655-budget-warning-reads-again:
    build
    decision.md
    decisions.md
    findings.md
    intent.md
    reviews
    runs

    .sdlc/work/655-budget-warning-reads-again/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    [31m[bat error][0m: '.sdlc/work/655-budget-warning-reads-again/checks.md': No such file or directory (os error 2)

### Call 2

Command:
    cat .sdlc/work/655-budget-warning-reads-again/build/round-1.gate.md; git diff b19b9cd0b762ecdb8ddd4a9476c0a37e12039ee2...HEAD -- tests/remote_gate.py tests/test_remote_gate.py docs/CONTRIBUTING.md; cat .sdlc/work/655-budget-warning-reads-again/decisions.md
Exit: 0
Output:
         _plan(world, view=[{"out": view}])
    @@ -1811,9 +1853,10 @@ def test_budget_prints_the_figures_and_fresh_rereads(world, capsys, monkeypatch)
         assert OWNER not in out and "gate-mirror" not in out, out
         assert len(_billing_calls(world)) == 2
         _billing_world(world, budget=1000)
    -    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
    +    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4},
    +                   rechecked=True)  # fmt: skip
         assert remote_gate.main(["budget"]) == 0
    -    assert "warn: yes" in capsys.readouterr().out, "through the cache"
    +    assert "warn: yes" in capsys.readouterr().out, "through a rechecked cache"
         assert len(_billing_calls(world)) == 2
         assert remote_gate.main(["budget", "--fresh"]) == 0
         assert "warn: no" in capsys.readouterr().out
    # Decisions

    - [x] D1 (builder round 1, default): Remember "at most one recheck a day" with a `"rechecked"` mark in the cache, set only by the recheck itself. Going ahead with this unless told otherwise. OPTION: a mark set by the recheck. The first warn
      - WHY: the intent's Outcome asks for at most one recheck a day while a warning stands.
      - REASON: spec
    - [x] D2 (builder round 1, finding): the plain `budget` command (without `--fresh`) now also rechecks a warning cache that hasn't been rechecked yet, because it goes through `budget_figures()`. The intent's Downstream section expects this.

### Call 3

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_remote_gate.py -q -k "billing or budget or warning" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............................................                           [100%]
    46 passed in 23.18s

