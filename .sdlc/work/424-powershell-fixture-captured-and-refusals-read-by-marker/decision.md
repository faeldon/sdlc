DECISION: READY

**Why**
The build does what the intent's Outcome asks, and it follows your D1 answer: a call the stream marks as never run is refused for `Bash` as for `PowerShell`. Round 2 changed only tests, pinning the `Bash` case (F1, now fixed); code, behaviour and docs all passed it, and `./check.sh` is green on that round. Nothing from `decision-1.md` is still open.

**Open items**
- None. There is no `notes.md`, so no undone item needs a disposition.

**Decisions to confirm**
- None. You decided D1 (both tools, as built) and marked D2 seen, and no default is open.

**For the person at ship**
- Look first at `plugins/factory/scripts/evidence.py`: `session_calls()`, `_not_executed()` and `_refused()`. Per D1, a marked, non-hook `Bash` call is no run, so an earlier green run of the same command can decide a citation.
- `tests/fixtures/stream-powershell-calls.jsonl` is only partly captured. The init lines, the second init and result turn, the refused call's `tool_use` line and the exit-75 stderr were written or rewritten by hand (D2, which you marked seen).
- No published interface changes.

- IMPACT: patch — a Windows host's run that cites a call Claude Code never ran stops with the right cause and way on, and nobody has to do anything differently
