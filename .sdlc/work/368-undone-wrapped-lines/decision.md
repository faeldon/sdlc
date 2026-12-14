DECISION: READY

**Why**

Every outcome in the intent is built and tested by the reviewers' account. All five round 2 reviews are `VERDICT: PASS`, and the one kept change from round 1 (a test for a backticked `- UNDONE:` line) was made. I read `read_proposals()`, `item_lines()`, `read_recover()` and the new sentence in `approver.md`, and they match the intent's Approach.

**Open items**

None. There are no unresolved CHANGE lines and no `notes.md`.

**Decisions to confirm**

None. The change has no `decisions.md`.

**For the person at ship**

- **Look first at `plugins/factory/scripts/landing.py`:** `item_lines()` is now the one continuation walk that `read_proposals()` and `read_recover()` share.
- **Deeper-indented asides are now joined:** an indented line under a one-line `- UNDONE:` item, even after a blank line, becomes part of its seed title or drop reason. The intent's continuation rule asks for this, and the landing's question shows the result before the yes.
- **`read_recover()` changed too:** it now stops at any `- UNDONE:` line, including a wrapped one, as the intent's Approach says.
- **Approved format change:** `decision.md` items may now wrap, and a line in one pair of backticks reads as the bare line. The intent's Approach names both, and `approver.md` now says items may wrap.
- **Gate scope:** both round gates ran at round scope (`./round-check.sh`), so the full check is still the landing's.
- **Two minor nits left, neither carried in `notes.md`:**
  - The paragraph in `approver.md` around line 140 needs rewrapping.
  - No test covers an indented `- UNDONE:` item followed by a plain line at its own indent.

- IMPACT: patch — the factory's landing now reads a wrapped `- UNDONE:` disposition that it used to replace with a default seed; nobody with the previous release has to do anything differently.
