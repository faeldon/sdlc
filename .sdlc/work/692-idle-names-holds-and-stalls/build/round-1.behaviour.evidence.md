# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b28cc029-278d-4492-9185-bfa271f496f8
Task: review

### Call 1

Command:
    cd .sdlc/work/692-idle-names-holds-and-stalls && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat checks.md decisions.md 2>/dev/null
Exit: 1
Output:
    - The 135-change figure in the Outcome is checked once by the builder over this repo's history and
      reported, not kept as a test.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: b0d7d05caacc68db241354954e36aa3e81d3cbfb
    Changed: 4754665da0b5f2369f9b9b0d5e6d07584fcae0a22e1f8b28780ed7da6941853a
    Build: e2e2e1218eb76d94
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 368.9s, ended 2026-12-30T13:16:33Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd .sdlc/work/692-idle-names-holds-and-stalls && cat build/round-1.md | head -60; cat build/round-1.files; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15; ls runs
Exit: 0
Output:
     scripts/metrics.py        | 74 +++++++++++++++++++++++++++++++++---------
     scripts/retro.py          | 14 ++++----
     scripts/run_records.py    | 32 ++++++++++++++++--
     tests/test_archive.py     | 55 +++++++++++++++++++++++++++++--
     tests/test_metrics.py     | 82 ++++++++++++++++++++++++++++++++++++++++++++---
     tests/test_modules.py     | 50 ++++++++++++++++++++++++++++-
     tests/test_retro.py       | 29 +++++++++++++++++
     10 files changed, 328 insertions(+), 41 deletions(-)
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    step.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/692-idle-names-holds-and-stalls && uv run --group dev pytest -q -p no:cacheprovider tests/test_metrics.py tests/test_retro.py -k "hold or stall" 2>&1 | tail -5; git diff scripts/metrics.py | head -200
Exit: 0
Stages: 0 0
Output:
    +    out = dict.fromkeys((c for c in IDLE_CAUSES if c not in ("hold", "stall") or c in kept), 0.0)
    +    gaps = _without([(first, ready)], agents)
         left = max(0.0, (ready - first).total_seconds() - _length(agents))
    -    out.update(_claim(first, ready, timed, IDLE_TIMED, agents))
    +    taken = [list(s) for s in agents]
    +    out.update(_claim(first, ready, timed, IDLE_TIMED, taken))
         left -= sum(out[c] for c in IDLE_TIMED)
         for cause, seconds in (("gate", gate), ("slot", slot)):
             out[cause] = min(max(0.0, float(seconds)), left)
             left -= out[cause]
    +    for cause, seconds in _claim(first, ready, timed, late, taken).items():
    +        out[cause] = min(seconds, max(0.0, left))
    +        left -= out[cause]
    +    if stalls:
    +        out_of = [*taken, *busy]
    +        found = [piece for gap in gaps if _length(piece := _without([gap], out_of)) > stall_after]
    +        out["stall"] = min(sum(_length(p) for p in found), max(0.0, left))
    +        left -= out["stall"]
         out["rest"] = left
         return out

### Call 4

Command:
    ls /tmp/692-measure/measure.py 2>&1; cd <path-to-clone>/.claude/worktrees/692-idle-names-holds-and-stalls && timeout 300 uv run --quiet --with python-frontmatter python3 -I /tmp/692-measure/measure.py "$PWD" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    /tmp/692-measure/measure.py
    changes 135 (lines with idle_rest recorded: 135)
    old rest 9252 min; new rest 394 min (4% of old)
    hold 3209 min over 12; stall 5648 min over 33

