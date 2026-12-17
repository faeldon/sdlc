VERDICT: PASS

## Notes

The intent's Approach names no user-facing command, so the end-to-end path is the change's own tests, run with `SDLC_FACTORY_AGENT_SESSION=1` as in a factory agent's session.

- **The `tell` tests run inside an agent session.** The selected `tell`, direction and person's-write tests in `test_factory_edits.py`, `test_factory_decisions.py` and `test_factory_loop.py` passed with the variable set (23 passed).
- **`tell` still refuses an agent.** `test_an_agent_session_is_marked_and_tell_refuses_inside_one` passed, and the new `as_the_person` fixture is named, not autouse.
- **A stop straight after `land` offers no undo.** `test_a_stop_straight_after_land_offers_no_undo` passed beside 422's test. I didn't repeat the deletion of either half of `committed`, since that means editing a file. The unpinned `pre` half is settled in `decisions.md` (D1, D2).
- **Both reviewer briefs carry the clause.** I read the added text in the diff. Its pinning in `checks.md` rather than the suite is settled (D3).
- **`checks.md`, "The code and test reviewers ask for real-reply tests of an agent-text reader"** (read, not run): I expect exit 0. Both briefs contain all three phrases it greps for once whitespace is squeezed, including `reader of agent-written text` inside the code brief's bold markers, and the command writes nothing.
- **Suite.** I didn't run it. `build/round-1.gate.md` records `./check.sh` passing for the build round.

## Evidence

```
$ env SDLC_FACTORY_AGENT_SESSION=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_agent.py -k "tell or told or direction or persons_write or agent_session or test_land"
$ env SDLC_FACTORY_AGENT_SESSION=1 uv run --group dev pytest -v -p no:cacheprovider tests/test_land.py -k "test_a_stop_straight_after_land_offers_no_undo or test_a_stop_offers_no_undo_that_would_drop_a_landed_commit"
$ env SDLC_FACTORY_AGENT_SESSION=1 uv run --group dev pytest -v -p no:cacheprovider tests/test_factory_agent.py -k "agent_session or tell"
```
