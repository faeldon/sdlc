DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. It fixed the one change round 1 kept: `skills/status/SKILL.md:60` still told the model to quote the old `since HH:MM UTC` wording. Both the board and `status` call `idle_for`, so they report the same duration. The round-2 gate (`./check.sh --round`) passed. The reviewers' findings are minor nits, so I see nothing that would make the spec wrong. I read the reviews and the gate record only. I did not read the diff or run any tests.

**Open items:** None. The nits left are minor wording ones:
- code: `skills/status/SKILL.md:60` says `<n> minutes`, but `idle_for` also gives hours and days.
- code: `idle_for` has no test for a negative span. It clamps to 0.
- docs: the `docs/REFERENCE.md:1017-1019` paragraph is wrapped unevenly and reads awkwardly.

**Decisions to confirm:** None. The change folder has no `decisions.md`, so there are no ledger lines or open defaults to weigh.

**What the person should see at the landing:**
- SHOWN: The round-1 reviewers could not run shell commands (exit 75, machine slots short), so round 2 rests on reading the code. A reviewer did not run the printer against a real stalled change, and the UI reviewer did not read the 390px screenshot. The gate did run the tests.
- SHOWN: The board's Stalled card now says "Stalled at gate for 32 days" and carries no `/sdlc-factory:build` command, while the `status` line does. The UX reviewer judged this possibly intended and did not require a change.

**For the person at ship:** Look first at `idle_for` in `scripts/sdlc.py` and its use in `yours()` in `scripts/board.py`. Then look at the one-sentence change in `paintDeploy()` in `scripts/board.html`, which now reads `No open deploy for <change> now.`, and at the updated pins in `tests/test_board.py` and `tests/test_stalled.py`. The change touches no published interface. It changes wording only, and nothing parses either line.

- IMPACT: patch — a stalled change now reads "for 25 minutes" in place of a UTC clock time, and the deploy drawer stops naming a cause it can't know; nothing anyone holds needs to change.

There is no `notes.md`, so there are no `- UNDONE:` items to dispose of.
