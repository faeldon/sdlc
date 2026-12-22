DECISION: READY

**Why:** The round 3 reviewers (code, test, security, docs, behaviour) all return `VERDICT: PASS`, and `./check.sh --round` is green on round 3. Every Important finding (F6, F7, F8, F11) is fixed, and the three guard fixes (R11, R15, R16) are the ones the spec names. R19's look at the rendered diagrams doesn't replace a repo test, because a test already pins each diagram's text to its table and only GitHub's rendering is left to see.

**Open items:** none. No CHANGE is unresolved.

**Decisions to confirm:** none. There is no `decisions.md`, and no open default was named.

**Undone items:** none. The change folder has no `notes.md`, so there are no `- UNDONE:` lines to give.

**Seen at the landing**
- SHOWN: the spec asked for the whole suite's time before and after, and the build report has only "after" (455 s, 7,901 passed) — the "no real growth" claim rests on comparing it with other changes' landing gates (430 to 481 s).
- SHOWN: `factory.py fresh` also leaves a train member's branch unmoved (`held` or refused), though R11 names only `start --for build`, `patch` and `restart` — `plan.md` explains it, and it stops the build path moving a branch under a landing.
- SHOWN: `factory.py stage` now refuses jumps it used to allow, such as `design` to `test` — two existing tests made such moves and were changed to go through `build`.

**For the person at ship**
- **Read first:** the tables in `scripts/run_records.py`, then the three new refusals: `train_refusal()` and `cmd_stage()` in `factory.py`, and `cmd_ship()` in `sdlc.py`.
- **Approved behaviour:** the three refusals are in the spec's R11, R15 and R16, and *Contracts touched* says they reach the person through the refusals the skills already report.
- **Sensitive files:** `closing.py`, `landing.py` and `train.py` change which list their guards read. The spec says no function moves in or out of them.
- **Minor nits left as built, none blocking:**
  - `cmd_ship()` compares with a literal `"dropped"` (F1, code).
  - The `tables()` parametrized tests would skip, not fail, if no table were found (F5, test).
  - The CONTRIBUTING sentence on guards doesn't fit the (tier, stage) pairs in `starts` and `holds` (F9, docs).

- IMPACT: patch — the guards now refuse moves that were never meant to work (shipping a dropped change, moving a closed one, building under a landing train), and no command, config key or record shape changes.
