DECISION: READY

**Why:** `_wrong()` now takes `(text, run)`, its one caller matches, and `EVIDENCE_NOTE`'s middle sentence now says what 563 made true. All three round-1 reviews are PASS, and the round-scope gate passed. The builder proved both edits with `checks.md` checks, and the behaviour reviewer ran the evidence tests (168 passed). The diff touches only `evidence.py`, so no citation is judged differently.

**Open items:** none. The code reviewer's one nit is a style suggestion: split the note's long sentence in two. It is low value and is not in `notes.md`, so I'm not carrying it.

**Decisions to confirm:** none. There is no `decisions.md` ledger, so no blocking decision or open default exists.

- SHOWN: `build/round-1.md` says no test pins the note's words, so no test changed. Old behaviour-record fixtures in `tests/fixtures/` keep the old header, which the intent allows — it says records already written keep theirs.
- IMPACT: none — this removes a dead private parameter and corrects one header sentence in newly written evidence records. Nothing a release holder receives or must do has changed.

**For the person at ship:** look first at `plugins/factory/scripts/evidence.py`: the `_wrong()` signature (about line 1300), its call in `_judged()` (about line 1383), and `EVIDENCE_NOTE` (about line 190). This change touches no published interface.

I found no unticked `- [ ]` items, because `notes.md` doesn't exist. The builder reported "Nothing left in `notes.md`". So there are no `- UNDONE:` lines.
