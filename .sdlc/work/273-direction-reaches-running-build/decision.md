DECISION: READY

**Why:** R1–R13 each have code and a named test in the reviewers' accounts. The final gate record shows attempt 2 passing, after attempt 1 failed on a stale recorded prompt copy. All six round-1 reviews are `VERDICT: PASS`, with only low NITs. The paid host run is a real-host check that the tests can't replace: the spec's tests cover the rework prompt, the directed record and the re-raise handling. Nothing in the reviews suggests the spec was wrong.

**Open items:**
- None. NIT (code): a `direct` before `approve` when rounds are exhausted adds a round with no matching review; the README should say so.
- NIT (code): `record_directed` returning False leaves `direct` repeating until the retry limit; a comment should say that is intended.
- NIT (docs): the README's "never asked again" paragraph could name the table's `direct` row.
- NIT (test): `test_autopilot_holds_a_change_at_direct` fakes `run_step`, so it proves the hold text but not that no agent step is reachable.
- NIT (ui, ux): the board fixtures have no card at `direct`, so the "directed" pill was never seen rendered.

**Decisions to confirm:** none. There is no `decisions.md`, so no blocking decision and no open default.

**For the person at ship:**
- Look first at `plugins/factory/scripts/run_state.py`'s `loop_state` (the `directing` reading) and at `factory.py`'s `reraise_of` and `record_directed`. The new `direct` step overrides `gate`, `parked` and `approve`, so the naming order is what matters.
- Then read `skills/build/SKILL.md`'s new section, *Words for a running change*. It lets the supervisor write the person's words into `decisions.md`.
- Check that the `agents/builder.md` rule says a departure from the spec becomes a `[blocking]` decision.
- Your paid run: give a direction mid-review, then check the next `rework` prompt in `runs/`, `build/round-<N>.directed.md`, and that `decide` never asks an answered question again.
- No published interface needing prior approval is touched. `autopilot.py` and `landing.py` are unchanged.

- IMPACT: minor — a host running the factory can now give a direction to a running build and no longer gets an answered decision asked twice; nothing existing changes for anyone.

**Undone items:**
- UNDONE: `decisions` matches a re-raise only by words, or by options and why. A builder that rewords a decided question and changes its options still reaches the person (the spec's choice, R5); if that shows up in hosts, `builder.md` and the `again` part are where to press harder, never a match by meaning. → dropped: the spec chose this on purpose (R5, Alternatives rejected); revisit only if hosts show it, with new evidence.
- UNDONE: `direction_text()` puts `decided.again` (in `decided.md`) into every builder prompt that carries an answer asked again, so `_task()` also checks `decided.md` with `prompt_refusal()` then. Moving `again` into `common.md` would drop that extra check, but the spec names `decided.md`. → dropped: it follows the spec as written and costs one extra refusal check.
