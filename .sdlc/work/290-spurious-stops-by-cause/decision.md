DECISION: READY

**Why:** All four reviewers returned PASS in round 1, and the gate record is `GATE: PASS` (`./check.sh`, exit 0). They found every requirement (R1–R11) built and tested. The only findings are three low NITs, all about wording. `runs/mended` is unchanged, and `runs/mend-causes` decides nothing, which the tests pin. Nothing suggests the spec was wrong.

I read the reviews and `intent.md`. I did not open `spec.md`, `plan.md` or the code, so the requirement coverage is the reviewers' account. The change folder has no `notes.md` and no `decisions.md`.

**Open items:**
- NIT (code): `scripts/retro.py` `_stops_by` words its line "by cause, a mend with two counted under each: …", and the spec's example says "by cause: …". Both satisfy R7.
- NIT (test): `test_autonomy_text_names_stops_by_cause` pins that wording, so the test and the text have to change together.
- NIT (docs): `docs/REFERENCE.md:1492` doesn't list `runs/mend-causes` among the records `autonomy` reads, though the by-cause paragraph below it does. `docs/REFERENCE.md:1507` is about 180 characters over the wrap its neighbours keep.

**Decisions to confirm:** None. There is no ledger, so no blocking or open default exists.

**For the person at ship:**
- Look first at `cmd_agent` in `plugins/factory/scripts/factory.py`. It now writes the cause line before the `runs/mended` line and after the failed-session return.
- Then look at `mend_causes()` and its classifier. The order matters: `READ_NOT_RUN` is matched before `CITED_NEVER_RAN`.
- Then look at `autonomy_counts()` and `_stops_by`, and the two names added to the pinned `factory_records.py` copies.
- The behaviour brief `plugins/factory/agents/reviewer-behaviour.md` no longer names a `cat` of the gate record.
- No published interface the person hasn't approved is touched. The `autonomy.spurious_stops` output gains `by_cause` and `by_role`. A mend from before the change reads as `unknown`.

- IMPACT: patch — the retrospective's autonomy figures gain a by-cause and by-role split, and the behaviour reviewer stops being told to cite a `cat`. Nobody holding the previous release has to do anything differently.

**Undone items:** `notes.md` has no unticked `- [ ]` items, so none need a disposition.
