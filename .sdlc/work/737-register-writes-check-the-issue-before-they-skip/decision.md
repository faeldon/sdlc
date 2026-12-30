DECISION: READY

**Why:** Every requirement (R1–R16) has code and a test. All five round-1 reviews are `VERDICT: PASS`, and the gate record is green. The open findings are four style and docs nits, all dispositioned `minor`. D1 and D2 are builder defaults that the build follows. The one Medium note, from security, is tied to D1 and is under D1 below for the person to weigh.

**Open items**
- None. The nits F1–F4 (code, docs) are `minor`, and only the two items in `notes.md` stay undone.

**Decisions to confirm**
- CONFIRM: D1: The build closes and unlabels the issue of any same-text copy when an entry is retired, which the spec doesn't name. This is a scope call. Security's Medium finding (`scripts/register_github.py:477`) bears on it: a member's hand-made copy of entry X sitting on idea Y's own issue would close Y's issue when X retires, and Y would leave the register. Only a member can cause that. The person's yes at the landing is enough because the person can see the trade-off and can reopen an issue. The narrower fix is to close a copy's issue only when it is X's own seed issue.
- CONFIRM: D2: A rename's rerun needs this edit's `file:` key on record in both of `plan()`'s cases, where the spec words it for the first case only. This is the safer side: a fresh filing never turns into editing an existing comment. R9's test passes at each stop point. The person's yes is enough to confirm it.

**What the person should see at the landing**
- SHOWN: Security's Medium on D1's retire path (a hand-made member copy on another entry's own issue would close that issue) — it is a member-only edge case, and the person's yes on D1 accepts it as built.
- SHOWN: `checks.md`'s `## The register's docs say a write is checked against its issue` is a line-by-line `grep -qF` of `read directly`. A rewrap of that phrase can fail it. Its negated `grep -cF … | grep -qx 0` half can never fail, because a rewrap would make it pass wrongly. Both halves should be rewritten before a train stacks this change. The first should grep the file whole with a whitespace class, as `grep -qzE 'read[[:space:]]+directly' docs/REFERENCE.md`. The second should compare against `"$SDLC_BASE"`, so it fails unless the base had the phrase and the change removed it. That is `git show "$SDLC_BASE:scripts/register_github.py"` matching `one[[:space:]]+\`done\`[[:space:]]+is[[:space:]]+skipped` while the working file doesn't.

**For the person at ship**
- Look first at `scripts/register_github.py`: `_Run.once()`, `_finish_move()`, `_retire()` with `_shut()`, and `_renames()` with `_renaming()`.
- No published interface is touched beyond what the spec names. The tracker and `closing.py` are untouched. The one doc edit is `docs/REFERENCE.md`'s register paragraph.

- IMPACT: patch — a register write is now skipped only when its issue shows it, so edits and moves across clones stop being lost. Nothing anyone receives changes in shape.

- UNDONE: `scripts/trackers/github.py`'s `issue()` docstring still names only 585's read of an issue someone filed; since 737, `register_github._Run._shown()` and `_post_once()` read through it too, to see whether a recorded write landed. Left alone: the spec keeps the tracker untouched. → nit: scripts/trackers/github.py: issue() docstring should name 737's reads {docs S low}
- UNDONE: `register_github._newest()` orders comments by id, then creation time, while `view()` orders them by creation time, then id. They agree on GitHub, where ids rise as comments are made. In the tests, `test_stopped_notes_are_posted_over_older_ones` seeds an "older" comment dated after the fake's clock, so R11's "passes unchanged" needed the id order there. One ordering for both would mean re-dating that test's comment. → seed: Use one comment ordering in `_newest()` and `view()`, re-dating the 621 test's comment
