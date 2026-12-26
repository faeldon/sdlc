VERDICT: PASS

No Critical or Required findings. I read the diff and the tests. I ran no tests and didn't rerun the gate, which passed on the remote runner in round 1.

**Correctness**
- `_record_left_out()` runs only after the "everything left out" refusal. A begin that refuses outright therefore records nothing, as the intent requires.
- Each left-out change gets an `eject` record with `AFTER: begin` and a problem holding the reason and the way on. It also gets a `refusal` row in `runs/ejections.jsonl` carrying the train's `began`.
- `_record_land()`'s new `after` parameter fixes the stale `recheck` value the old record would have carried. The test seeds exactly that older record, so it would fail without the fix.
- `needs_of()` words only begin's stop from its problem. The commas become `;`, since `status` joins needs with a comma. The board test checks both `test` and `shipped` while the loop runs, and checks that the need goes once a later step is recorded.
- A rerun that leaves the change out again writes a fresh `eject` record, which answers the intent's open question: the newest reason replaces the first.
- A failure to write the `ejections.jsonl` row comes back in `problems` and doesn't block the begin.

**Contract**
- `BEGIN_AFTER` fits the existing `AFTER_RE` (`[a-z]+`), so the `runs/land-step.md` shape is extended, not redefined.
- The code comments and docstrings name `583`. The docs cited in the round-1 build report (`docs/REFERENCE.md`, the factory README) were updated in the same change.

**Decisions**
- D1 and D2 (the open defaults) seem reasonable and I have no objection.

**Notes**
- NIT: `scripts/sdlc.py:15968`: Landing's `rebase and ship again` mark still shows for a shipped change with no need. The builder's note says the mark is already dropped once a need exists, so this only matters if a begin stop is somehow unread. {robustness S low}
- The builder deferred one thing, noted in `notes.md`: after 580 lands, a conflict git can't settle stays in the train for the resolver, so begin's stop will only cover the other refusals.
- Done well:
  - The test seeds a stale `recheck` record, so ignoring `after` would fail it.
  - The test also covers the begin that refuses outright.
  - The comma constraint is handled and tested.
