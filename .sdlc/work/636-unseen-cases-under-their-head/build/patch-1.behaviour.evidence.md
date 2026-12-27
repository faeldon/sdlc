# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 83b79c3c-1d5a-44d5-b52d-9ed2b6b6702a
Task: patch-review

### Call 1

Command:
    git diff a5cce61b9fe83a69a2bb04e2835eb21a84851bd7 -- AGENTS.md plugins/factory/README.md plugins/factory/scripts/landing.py; cat .sdlc/work/636-unseen-cases-under-their-head/build/patch-1.md; ls .sdlc/work/636-unseen-cases-under-their-head .sdlc/work/636-unseen-cases-under-their-head/build
Exit: 0
Output:
    build
    decision.md
    decisions.md
    findings.md
    intent.md
    notes.md
    reviews
    runs

    .sdlc/work/636-unseen-cases-under-their-head/build:
    patch-1.ask.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    head -20 .sdlc/work/636-unseen-cases-under-their-head/build/patch-1.gate.md; grep -n "_claude(\|def cmd_seed_spec\|def cmd_autopilot_agent\|cmd_seed_spec(\|cmd_autopilot_agent(" plugins/factory/scripts/*.py | head -20; python3 -c "import ast;ast.parse(open('plugins/factory/scripts/landing.py').read())" && echo ok
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6730:    (`cmd_autopilot_agent()`) and a seed's spec draft (`cmd_seed_spec()`, which `open-seed` and
    plugins/factory/scripts/factory.py:7340:    (332). Nor a session's own `CLAUDE_CODE_SHELL_PREFIX` (363): a wrapper `_claude()` wrote is
    plugins/factory/scripts/factory.py:9882:# around its `_claude()` call alone, so a stand-in for `_claude()` keeps its two arguments.
    plugins/factory/scripts/factory.py:9962:def _claude(
    plugins/factory/scripts/factory.py:10062:# audit of its stream found (R11). What `_claude()` tells the session, and how it starts it.
    plugins/factory/scripts/factory.py:10117:# the run's own scratch file beside it, `<this name>.<hex>` (611 R5), which `_claude()` reads once
    plugins/factory/scripts/factory.py:10199:    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    plugins/factory/scripts/factory.py:10538:    for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
    plugins/factory/scripts/factory.py:12233:            # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
    plugins/factory/scripts/factory.py:12234:            code, replies, problem, figures, *streamed = _claude(argv, root)
    plugins/factory/scripts/factory.py:12274:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    plugins/factory/scripts/factory.py:12375:        return cmd_autopilot_agent(root, args.task, args.seed)
    plugins/factory/scripts/factory.py:12382:        return cmd_seed_spec(root, args.id, args.revise, args.recheck)
    plugins/factory/scripts/factory.py:12416:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    plugins/factory/scripts/factory.py:12473:            code, replies, problem, figures, *_ = _claude(argv, main)
    plugins/factory/scripts/factory.py:14278:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    plugins/factory/scripts/factory.py:14358:        code, replies, problem, figures, *_ = _claude(argv, main)
    plugins/factory/scripts/landing.py:19:through `_claude()`, reached from `agent`, which calls `cmd_seed_spec()` for a seed's spec draft
    plugins/factory/scripts/landing.py:20:and `cmd_autopilot_agent()` for autopilot's sessions), `gate` and `check` (`_run_check()`, the one
    ok

