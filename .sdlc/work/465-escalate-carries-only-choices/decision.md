DECISION: ESCALATE

## Why
Every requirement (R1–R17) is built and tested by the reviewers' account. All seven round-1 reviewers returned `VERDICT: PASS`, with no Critical, High or Required finding open, and the round gate is green. One thing blocks READY. `decisions.md` holds an unticked ledger line, `D1 (ux round 1, finding): none.`, and a person has to tick it or confirm it is stray before the landing. The line looks like an artefact: the ux reviewer wrote `FINDING: none`, and the ledger filed it as a decision.

## Open items
None. The ux reviewer raised no CHANGE.

## Decisions to confirm
- D1: unticked, `(ux round 1, finding): none.` It has no options and nothing to decide. Tick it, or drop it, in /sdlc-factory:decide.

No default is open, so there is no SETTLED, CONFIRM or ESCALATED default line.

## Every other reason you escalate for
- ESCALATED: D1: an unticked ledger line from the ux reviewer's `FINDING: none`, which looks like a stray artefact. A person must tick or drop it, since I can't settle a ledger line that isn't a default.

## For the person at ship
- Look first at plugins/factory/scripts/landing.py: `_dispose()` and `look_filings()`. Both sit on a sensitive path, hold look filings in `entries.md`, and run only after the landing's yes.
- Next look at plugins/factory/scripts/autopilot.py: `hold_causes()` and `autopilot_answer()`. Autopilot must now refuse every look and hold a change with one open.
- Then look at scripts/factory_records.py. `tests/test_modules.py` pins its copies of the new regexes, `reasons()`, `reading()`, `unbuilt()` and `autonomy_counts()`.
- No published interface needs approval beyond what the spec's *Contracts touched* names.
- Nits F1–F6 in `findings.md` are minor. F3 is the one with a correctness edge: a look whose text quotes another's `look_mark()` would make a rerun skip that filing.
- After the first real factory run that writes SHOWN and RISK lines, copy a real `decision.md` into the fixtures (F2).
- The person's own checks are the ones the spec's Verification lists: a paid factory run, a landing with a SHOWN note, and ship's behaviour check.

- IMPACT: minor — a person deciding factory changes can newly file a look as a bug or seed, send it back for a fix, or restart on a reconsider. Information-only notes now reach the landing's yes instead of an escalation. `seen` is no longer offered on a look. Old ledgers still read.

## Each undone item's disposition
There is no `notes.md` in the change folder, so there are no unticked `- [ ]` items and no `- UNDONE:` lines.
