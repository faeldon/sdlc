- KEPT: code: C1: `plugins/factory/scripts/factory.py`, `hook_settings()`: the hook's `command` is the wrapper path unquoted, so a repo path with a space or shell character breaks the hook and the call's timeout isn't raised; quote it with `shlex.quote` and have the test run it through `sh -c` from such a path
- KEPT: test: C2: `tests/test_machine.py`: nothing tests the cap `_claude()` gives the timeout hook; set `BASH_MAX_TIMEOUT_MS`, send a timeout above the cap less the wait, and assert the capped value
- KEPT: behaviour: C3: `plugins/factory/scripts/factory.py`, `hook_settings()`: the same unquoted hook path as C1, which breaks R7/R8 for a repo path with a space; one fix and one test cover both
- KEPT: docs: C4: `docs/REFERENCE.md`, the board's machine strip: it still says a hand gate holds slots without a hold and isn't counted; drop that and say the holds come from running steps, a hand gate's among them
- KEPT: docs: C5: `docs/REFERENCE.md`, the gate queue: it still gives a hand gate as an example of `cause unknown`, though its ticket now says `slots` or `memory`
- KEPT: docs: C6: `docs/REFERENCE.md`, `Sdlc-Use` rows: the "unless it had to wait for the machine" clause is false now that a wait row is written only into an existing `runs/`
- KEPT: docs: C7: `plugins/factory/README.md`: the same false clause, and the wait-row sentence needs to say it covers only a change whose folder has `runs/`
- KEPT: docs: C8: `plugins/factory/README.md`, waiting on cores: "its session holds slots for it" is wrong by default, since per command the command running the check holds the slot

## Notes

- **What I read:** the intent, spec, plan, notes, the uncommitted diff of `factory.py`, `sdlc.py`, `REFERENCE.md` and the factory README, and the tests around the timeout hook.
- **Gate:** `build/round-1.gate.md` records PASS from `./round-check.sh` (round scope). I didn't run the gate.
- **Test run:** I ran `uv run --group dev pytest tests/test_machine.py -q -k per_command_session_raises_its_calls_timeouts`, which passed (1 test). It runs the hook file directly with `timeout: 1000`, so it catches neither the quoting defect (C1, C3) nor a wrong cap (C2).
- **C1 and C3:** I confirmed the defect by reading the code and didn't reproduce it with a path containing a space. A command hook is run by a shell, and the behaviour reviewer reports exit 127 for such a path.
- **C1's side claim:** C1 also says the hook goes through the session's prefix and splits there. Quoting the command covers that too, and I didn't check it against a live session.
