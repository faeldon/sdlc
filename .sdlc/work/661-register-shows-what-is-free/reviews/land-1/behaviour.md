VERDICT: PASS

The register drawer now opens on **Not taken**, and that filter agrees with the Seeds button. The tests I ran passed. I didn't run the drawer in a browser.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The gate record `build/round-2.gate.md` is green, with `Scope: round` and exit 0. The gate's own `Scope: round` attempts are the only suite evidence I'm resting on, and I didn't rerun the gate.
- The intent's open question, whether Not taken is the default on every open or only until the person picks another filter, is settled by the code. `seedFilter` starts as `"free"` and holds the person's pick across polls, as the intent asks.
- Nothing in this change's diff looked wrong to me, and I found no preexisting failures.

## Evidence
- **Code read:** I read the whole `scripts/` diff against 508f115.
  - `next_up()` builds one `holds` map from the drafts' ids and from the nits an open change takes in. `taken_ids` is that map's keys, so `startable`, which the button reads, and `taken_by` on each row come from one reading.
  - `_next_themes()` copies each row and sets `taken_by` from that map.
  - `board.html` lists Not taken first in `SEED_FILTERS` and makes it the default. Its predicate is a row with no `taken_by`.
  - A taken row shows `held by <taken_by>` and no copy button.
  - An empty Not taken filter with open seeds shows "nothing free to start…". An empty register still shows "no open seeds".
- **Tests run:** `pytest tests/test_next_up.py tests/test_board.py -k "taken or free or held or startable or seeds"` ran 42 tests, and all passed. The last round's behaviour review recorded the empty-state tests as passing too.
