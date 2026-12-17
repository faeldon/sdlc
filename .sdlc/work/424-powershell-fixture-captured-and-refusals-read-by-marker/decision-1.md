DECISION: ESCALATE

**Why**
The build does what the Outcome asks, all three round-1 reviewers passed it, and `./check.sh` is green. But D1 is a scope call only you can make: the intent's Constraints say "No change to how a `Bash` call … is read", and as built a `Bash` call with a non-hook not-executed marker is now read differently. That also loosens evidence judging, because a permission-denied `Bash` call after a green run of the same command no longer stops a citation.

**Open items**
- None. The code reviewer's nit (no test pins a marked, non-hook `Bash` call) is recorded as minor in `findings.md` F1. The behaviour reviewer's finding about the hand-written fixture parts is ticked by you as D2.

**Decisions to confirm**
- ESCALATED: D1: This decides whether an explicit Constraint of the approved intent ("No change to how a `Bash` call … is read") yields to its tool-agnostic Outcome. That is scope, and it loosens when an evidence citation stops for `Bash`, so neither the code nor a reviewer can settle it.

**For the person at ship**
- Look first at `plugins/factory/scripts/evidence.py`: `session_calls()`, `_not_executed()` and `_refused()`. The marker is read for both shells, with hook-marked refusals left out.
- If you keep "both tools, as built", no code change is needed, though no test pins the `Bash` case (F1). If you choose "`PowerShell` only", it needs another build.
- `tests/fixtures/stream-powershell-calls.jsonl` is only partly captured. The init lines, the second init and result turn, the sub-agent and `Bash` calls, the refused call's `tool_use` line and the exit-75 stderr were written or rewritten by hand (D2, which you marked seen).
- No published interface changes.

- IMPACT: patch — a Windows host's run that cites a call Claude Code never ran now stops with the right cause and way on, and nobody has to do anything differently
