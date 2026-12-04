DECISION: READY

**Why:** All five round-1 reviewers returned `VERDICT: PASS`, and the gate is green (`./check.sh`, exit 0). The build follows the intent's Approach: a `RECOVER` item's indented lines stay with it, commas inside `{…}` and `(…)` no longer split a subject, and a subject the script can't read is refused with the approver's line quoted. The reviews don't suggest the spec was wrong.

**Open items:**
- None. The only finding is security's Medium, which that reviewer rated non-blocking because the person sees the line in the preview before approving.

**Decisions to confirm:**
- SETTLED: D1: The build lists every uncovered path. Round 1's builder report shows this, and it is the intent's second open question. The Outcome's requirement that a covered change never be mis-refused over how its paths were written settles it, since it only changes refusal wording and publishes no interface.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py`. That covers the reading of `RECOVER` items with continuation lines, `unrecovered()`'s comma, brace and parenthetical splitting, and the refusal text.
- Then look at `RECOVER_RE` in `plugins/factory/scripts/factory.py` and the `- RECOVER:` line in `plugins/factory/agents/approver.md`.
- `landing.py` is a sensitive path.
- The change touches no published interface the person had to approve.

- IMPACT: patch — a factory landing now shows and commits a multi-line recovery in full, and no longer wrongly excludes a change whose brace-listed or glob-with-a-note paths are covered. Nothing anyone holding the previous release must do differently.

**Undone items:** `notes.md` doesn't exist, so there are none.
