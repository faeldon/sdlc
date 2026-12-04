DECISION: READY

**Why:** Every requirement R1–R12 has a test that would fail without it. The code, test, docs and behaviour reviewers all returned PASS in round 1. The gate is green on attempt 2. Attempt 1's failures were the `test_archive` helper, which the rework fixed. Only two nits remain, both logged as `minor` in `findings.md`. Nothing suggests the spec was wrong, and no diff touches `plugins/factory/`. The behaviour reviewer did not run the end-to-end path in a scratch repo. It read the tests in place of that run.

**Open items:**
- Code reviewer, nit: `scripts/sdlc.py:4343` `_tick_confirmed` re-reads the ledger after `open_ledger` has parsed it. A check that `lines[i]` still matches `LEDGER_RE` would close that gap.
- Docs reviewer, nit: `docs/REFERENCE.md:~947` has a run-on `decisions` sentence.
- Test reviewer, nit: no test pushes the preview past 40 lines with a long `Assumed decisions:` block.

**Decisions to confirm:** `decisions.md` and `notes.md` do not exist for this change, so no decision line is open and none needs a ruling.

**For the person at ship:**
- Look first at `cmd_ship()`, `_ledger_refusal` and `_tick_confirmed` in `scripts/sdlc.py`. This is the one new core write to `decisions.md`, made at Step 6 after the yes. Check that the tick is the same expression `landing.py` uses.
- Look at `skills/ship/assumed.md` and the `factory.md` split.
- This change edits the AGENTS.md sentence that says core only reads a run's files. The spec's *Contracts touched* names that edit as the person's to approve with the spec. It is built as the spec describes, so it is shown here and is not a reason to escalate.
- `sdlc.py run-cases` for `ship` is the person's paid run, because the diff touches `skills/ship/`.

- IMPACT: minor — someone shipping a stopped factory change by hand now sees its assumed decisions, can confirm or change each one, and gets them ticked in the commit.

No `- [ ]` items in `notes.md`, so no undone dispositions.
