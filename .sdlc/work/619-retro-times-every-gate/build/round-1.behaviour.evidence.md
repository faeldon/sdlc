# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 62be429f-9130-4c64-b7ea-9848a992ae50
Task: review

### Call 1

Command:
    cd .sdlc/work/619-retro-times-every-gate && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md
Exit: 1
Output:
    prints a line for each. REFERENCE.md's *Retrospectives* names the new figures.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c43a3e8b7ac0b489af9187e13b46d660c6dc071d
    Changed: eb50daf5fc57ca6a62544ea2cdd0ed4af30642ea1e0e975b470e251edfa67fc0
    Build: 7e9e30c5daf04abb
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 526.9s, ended 2026-12-27T02:36:43Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)

### Call 2

Command:
    git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) HEAD | tail -15; git status --short | head; sed -n 1,12p .sdlc/work/619-retro-times-every-gate/build/round-1.gate.md; grep -n "accepts\|patch\|build" scripts/retro.py | grep -n "_gate_spreads\|accepts" | head -20
Exit: 0
Output:
    Scope: round
    Worktree: c43a3e8b7ac0b489af9187e13b46d660c6dc071d
    Changed: eb50daf5fc57ca6a62544ea2cdd0ed4af30642ea1e0e975b470e251edfa67fc0
    Build: 7e9e30c5daf04abb
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    14:2197:def _accepts(window: list[dict]) -> dict:
    16:2246:    the acceptance checks' times (`accepts`, 619);
    18:2322:        "accepts": _accepts(window),
    23:2349:                "total": sum(c["accepts"] for c in lands),
    24:2350:                "changes": sum(1 for c in lands if c["accepts"]),
    25:2351:                "per_change": _share(sum(c["accepts"] for c in lands), n),
    27:2385:                "accepts": c["counts"]["accepts"],
    38:3619:        *_accepts_text(pipeline.get("accepts")),
    39:3648:def _accepts_text(accepts: dict | None) -> list[str]:
    40:3652:    if not accepts:
    41:3654:    untimed = accepts["untimed"]
    42:3659:        for r in accepts["slowest"]
    43:3663:        f"- Acceptance checks: {_spread_text(accepts['seconds'])}{before}; the landing's checks "
    44:3664:        f"step {_spread_text(accepts['step'])}{named}."

### Call 3

Command:
    git diff plugins/factory/scripts/factory.py scripts/run_records.py | head -250; grep -n "land-accept\|passed" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    +    """Each check line of `LAND_ACCEPT`'s `text`, every attempt's, oldest first, as `{"name",
    +    "seconds"}`: seconds None for a line written before they were kept (619), never 0."""
    +    found = []
    +    for m in map(ACCEPT_CHECK_RE.match, text.splitlines()):
    +        if m:
    +            found.append({"name": m.group(1), "seconds": float(m.group(2)) if m.group(2) else None})
    +    return found


     def gate_seconds(text: str) -> list[float]:
    2124:    warning (605): a line shell can't split is passed over, never guessed at."""
    4628:        report = {"change": path.name, "checks": [], "passed": False, "timed_out": False,
    4675:                "passed": code == 0 and not left,
    4684:    passed = not found["problems"] and all(r["passed"] for r in results)
    4685:    slow = not passed and not found["problems"] and all(
    4686:        r["passed"] or r["timed_out"] for r in results
    4688:    report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
    4692:    return 0 if passed else 1
    6282:# A test runner's count in a gate's output, `3309 passed` or `2 failed, 10 passed`.
    6283:RUNNER_COUNT_RE = re.compile(r"\b\d+ (?:passed|failed)\b")

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py retro --help 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py retro [-h] [--metrics] [--report] [--insights]

    options:
      -h, --help  show this help message and exit
      --metrics   each change's measured numbers too, from its Close commit's
                  trailers
      --report    the report retro-commit would write, as Markdown
      --insights  each synthesis question with its pillar's figures, as JSON; runs
                  no host command

### Call 5

Command:
    sed -n 12620,12640p plugins/factory/scripts/factory.py; git diff --stat | tail -3; uv run --group dev pytest -q -n 2 tests/test_retro.py tests/test_land.py tests/test_board.py -k "patch or accept or build or gate or check_times or 619" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
                late.append(f"{check.get('name')} ({check.get('timeout')}s)")
            # Each check's time, for the retrospective (619, `run_records.accept_check_times()`).
            if isinstance(check.get("seconds"), int | float):
                mark += f", {check['seconds']}s"
            left = f", left {', '.join(check['left'])}" if check.get("left") else ""
            lines.append(f"- {check.get('name')}: {mark}{left}\n")
            output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
            lines += [f"    {line}\n" for line in output[-GATE_TAIL:]] or ["    (no output)\n"]
        lines += [f"- problem: {_placeholders(str(w), root)}\n" for w in found.get("problems") or []]
     tests/test_land.py                 | 23 +++++++--
     tests/test_retro.py                | 95 ++++++++++++++++++++++++++++++++++++++
     9 files changed, 266 insertions(+), 51 deletions(-)
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 28%]
    ..ssss.................s...s.s.....sss..s.......sssssssss..s..........ss [ 57%]
    ....s...s..s..s...sss..s.s..ss..s....................................... [ 85%]
    ....................................                                     [100%]
    217 passed, 35 skipped in 36.13s

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py retro --report 2>&1 | grep -n -i "gate\|accept\|slow\|patch" | head -20
Exit: 0
Stages: 0 0 0
Output:
    84:Lead time's shares: queued 14% (of 73), agents working 15% (of 73), idle 31% (of 73), ready and waiting 20% (of 73), landing 20% (of 72). Ready and waiting by cause (of 72): its checks 0%, the person asked 7%, a train 17%, the machine's
    124:- Round gates, this window: median 500.7s, 85th percentile 663.8s, over 74; core-seconds median 8260.3, 85th percentile 11073.6, over 74; slot wait median 0s, 85th percentile 816.2s, over 74; 54 more taken from a check.
    127:- Landing gates, this window: median 558.8s, 85th percentile 650.4s, over 80; core-seconds median 9073.8, 85th percentile 11262.6, over 80; slot wait median 0s, 85th percentile 5s, over 80.
    130:- Round check gates, this window: median 500.7s, 85th percentile 663.8s, over 74; core-seconds median 8260.3, 85th percentile 11073.6, over 74; slot wait median 0s, 85th percentile 816.2s, over 74.
    133:- Patch round gates, this window: median 418.2s, 85th percentile 495.5s, over 25; core-seconds median 7243.2, 85th percentile 8919, over 25; slot wait median 0s, 85th percentile 0s, over 25.
    136:- Slow build gates, this window: none recorded; slot wait none recorded.
    137:- Round gates, the last: median 345.05s, 85th percentile 415.4s, over 80; core-seconds median 3450.5, 85th percentile 4154, over 80; slot wait median 25.1s, 85th percentile 312.3s, over 80.
    138:- Landing gates, the last: median 437.7s, 85th percentile 569.7s, over 49; core-seconds median 4377, 85th percentile 5697, over 49; slot wait median 0s, 85th percentile 227s, over 49.
    139:- Round check gates, the last: median 345.05s, 85th percentile 415.4s, over 80; core-seconds median 3450.5, 85th percentile 4154, over 80; slot wait median 25.1s, 85th percentile 312.3s, over 80.
    140:- Patch round gates, the last: median 277.7s, 85th percentile 347.8s, over 15; core-seconds median 2777, 85th percentile 3478, over 15; slot wait median 0s, 85th percentile 467s, over 15.
    141:- Slow build gates, the last: none recorded; slot wait none recorded.
    142:- Round gates: 45% slower than the last window: class eb898ffd 45% slower.
    143:- Landing gates: 28% slower than the last window: class eb898ffd 49% slower.
    144:- Round check gates: 45% slower than the last window: class eb898ffd 45% slower.
    145:- Patch round gates: 51% slower than the last window: class eb898ffd 52% slower.
    146:- Landing gates: 80 over 72 factory landings (1.11 per change).
    147:- Ejections: 20 (gate 14, review 3, refusal 0, stop 3, patch 0, marshal 0), in 13 of 72 landings.
    150:- Accept stops: 59 (0.82 per change), in 38 of 72.
    152:- Landings gated: full 34, reused 0, rest 1, train 37, none 0, unknown 0, of 72; alone 12 of 72; landing gates ran check median 594.85s (36), land_rest median 211.1s (1), land_remote median 558.8s (26); saved about 383.75s (an estimate)
    153:- Acceptance checks: none recorded (310 untimed, from before their seconds were kept); the landing's checks step median 30s, 85th percentile 296s, over 38.

