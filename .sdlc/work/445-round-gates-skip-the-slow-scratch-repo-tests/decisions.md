# Decisions

- [x] D1 (builder round 1, default): List the script modules the left-out files reach beyond the intent's triggers as `UNTRIGGERED`, not as triggers? These are `closing.py`, `factory_records.py`, `metrics.py`, `evidence.py`, `holding.py`, `parking.py`, `retro.py` (for `test_land.py`) and `test_nothing_local.py`, along with `sdlc.py`, `factory.py` and the shared test helpers. Going ahead with listing them unless told otherwise. → settled by the approver: The intent's Outcome fixes the trigger list. `tests/round_gate.py` lists the extra modules as `UNTRIGGERED`, and `test_every_load_of_a_left_out_file_is_named` enforces that list. The code and security reviewers passed it, and a fault only a skipped test would catch is caught by the landing's full gate.
  - OPTION: list them as untriggered — the trigger list stays the intent's, and a round skips as often as measured; a change to, say, `closing.py` that breaks only a train test is caught at the landing
  - OPTION: make some triggers (e.g. `closing.py`) — a round catches more itself; rounds touching those files skip less, eating into the 160 s saved
  - WHY: the intent fixes the trigger list, and its own check ("loads the list doesn't name") would fail on today's tree unless these are listed somewhere
  - REASON: spec
