# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c73cc2fc-4cd9-4deb-8398-5c48d671dae1
Task: review

### Call 1

Command:
    cd .sdlc/work/718-*; ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -20; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
      the other figures as they were;
    - the existing expected figures stay unedited.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: cb243d49ed39fd5a4dec64a6bcfa08599a9b5eaf
    Changed: 1146572757b6c00f232dfb22b462e97195d14435e7758dfd549699fb2043fce2
    Build: b9c1f20025c57516
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 343.9s, ended 2026-12-30T15:00:56Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/718-*; git status --short | head; git diff $(git merge-base HEAD HEAD~0) --stat | tail; git log --oneline -3; cat .sdlc/work/718-*/build/round-1.files; grep -n "workflow" -i scripts/metrics.py | head -60
Exit: 0
Output:
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules
    af9179eeb5969b5df9c91e85d6b9e1a74efdec337b68beeec73b42f7bc37b183  docs/REFERENCE.md
    fc18c502c8f4918167cedc5920efc4452943dfd352b6e9b52d75346cdcd76df6  plugins/factory/README.md
    0de8756182d47d62a0a87d3844c554c42c0d107db3c434614492c44faeb5a73e  scripts/metrics.py
    df06e338c1eaeaccb1089e00cbc825c71e8350f337bf2aaa27e402797b4322b7  tests/test_metrics.py
    121:the counted entries by the call that started it, and a workflow's agents by the `Workflow` call
    123:`workflow-subagent` unless the workflow named another.
    685:# A workflow run's id, as its launch records it: the name of its agents' folder, so nothing else.
    686:WORKFLOW_RUN_RE = re.compile(r"wf_[A-Za-z0-9-]+")
    692:    each `subagents/workflows/<runId>/agent-*.jsonl` of a run launched in `entries`, by the
    693:    `runId` on the result (`toolUseResult`) of a `Workflow` call in them (718). A run resumed
    695:    `WORKFLOW_RUN_RE`, a missing folder or an unreadable `.meta.json` gives nothing."""
    705:    workflows: set[str] = set()
    712:            workflows.update(str(b.get("id")) for b in blocks if b.get("name") == "Workflow")
    716:        if not isinstance(run, str) or not WORKFLOW_RUN_RE.fullmatch(run):
    719:        if answered & workflows:
    722:        found.extend(sorted((session / "subagents" / "workflows" / run).glob("agent-*.jsonl")))
    1890:    workflow's by its launch's `runId`), all of theirs. `sessions` counted, `elapsed` (each

### Call 3

Command:
    sed -n 680,740p scripts/metrics.py; git diff scripts/metrics.py | grep -n '^[-+]' | sed -n 1,200p | cut -c1-160 | head -150
Exit: 0
Stages: 0 0 0 0 0
Output:
    116:+                events.extend(_subagent(sub, branch, check or None) or [])
    124:-    after `since` (an ISO time), whatever branch the session started on, and the sub-agents a
    125:-    counted entry's tool call started (`<session>/subagents/agent-*.jsonl`, its `.meta.json`'s
    126:-    `toolUseId`), all of theirs. `sessions` counted, `elapsed` (each session's first counted entry
    127:-    to its last) and `agent` (its turns, and each sub-agent's span) in minutes, and the tokens,
    128:-    each message once. None when no entry is on the branch since then. A lower bound: what the
    129:+    after `since` (an ISO time), whatever branch the session started on, and the agents the counted
    130:+    entries started (`_agent_transcripts()`: a sub-agent by its `.meta.json`'s `toolUseId`, a
    131:+    workflow's by its launch's `runId`), all of theirs. `sessions` counted, `elapsed` (each
    132:+    session's first counted entry to its last) and `agent` (its turns, and each agent's span, so
    133:+    agents side by side add up to more than the clock) in minutes, and the tokens, each message
    134:+    once. None when no entry is on the branch since then. A lower bound: what the
    142:-            for sub in sorted((folder / path.stem / "subagents").glob("agent-*.jsonl")):
    143:-                try:
    144:-                    meta = json.loads(sub.with_suffix(".meta.json").read_text(encoding="utf-8"))
    145:-                except (OSError, ValueError):
    146:-                    continue
    147:-                if not isinstance(meta, dict) or str(meta.get("toolUseId")) not in started:
    148:-                    continue
    149:+            for sub in _agent_transcripts(folder / path.stem, counted, started):

### Call 4

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_metrics.py -q -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    ..............                                                           [100%]
    302 passed in 3.07s

