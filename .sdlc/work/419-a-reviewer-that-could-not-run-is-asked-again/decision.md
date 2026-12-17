DECISION: READY

**Why:** The reviewers' round 1 verdicts are all PASS, and the gate record is green (`./check.sh`, exit 0). D3's rerun happened: the behaviour check's targeted tests ran this time with no exit 75 and 146 passed. A few reviewers' own shell calls hit exit 75 and they judged from reading the code. The remaining items are nits and two follow-ups already written down in `notes.md`. Both of `checks.md`'s sections are greps that the reviewers expect to pass. The behaviour reviewer ran its own greps, but nobody ran `checks.md` itself.

**Open items:**
- No CHANGE is open.
- NIT (code): `unrun_replies()` silently drops a `runs/unrun` line with no `": "`.
- NIT (security): a `runs/unrun` file deleted after the ledger vouched for it reads as no note, where an edit would be `UNRUN_FORGED`.
- NIT (docs): in `plugins/factory/README.md`, the new unrun sentence splits the "And the session's Bash timeouts" sentence.
- UNSURE (docs): the README may list the malformed-verdict stops `mend` covers without naming the new `no-change` one. Nobody could grep for it.
- NIT (test): `test_an_unrun_pass_is_never_counted` bundles several assertions in one test.

**Decisions to confirm:**
- SETTLED: D1: `ROOM_LINE`/`ROOM_RE` is only a name. `BUSY_RE` already exists in `factory.py` and `parking.py` reads it for a different line. The code reviewer called the choice well done, and no round disputed it.

**For the person at ship:**
- **Where to look first:** `plugins/factory/scripts/factory.py`, at `unrun_reply()`, `_note_unrun()`, `unrun_replies()` and `bare_changes()`.
- **Also look at:** `plugins/factory/scripts/landing.py`, which is a sensitive path. It needs your look: this is the landing's own verdict reading, and a bare CHANGES now goes mend, reask, hand and never reaches `arbitrate`.
- **Published interfaces:** none touched. The change is internal to the factory.

- IMPACT: patch — a reviewer whose commands were all refused for the machine's slots is no longer counted as a PASS, and a bare `VERDICT: CHANGES` goes to mend instead of being rerun. Nobody who holds the previous release has anything to do differently.

- UNDONE: `runs/unrun` isn't in `WATCHED`: a builder or resolver session that deletes it would let an unrun reply's verdict read, where `runs/unrecorded` is guarded against that edit. A builder only runs after the unrun stop is mended, so the window is narrow; adding it is one entry in `WATCHED` and the landing's own-records list, left out as beyond the spec. → seed: Watch runs/unrun for deletion like runs/unrecorded
- UNDONE: The board's and `status`'s round counts (`factory_records.card_reading()`) still show an unrun PASS as PASS until it is mended (the spec's out-of-scope line). → seed: Show an unrun reviewer reply as unrun in the board and status round counts
