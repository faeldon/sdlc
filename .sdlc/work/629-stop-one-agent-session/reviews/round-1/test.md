VERDICT: PASS

The tests map to every requirement R1–R14, and the new tests pass when I run them (17 passed in 4.71s). The gate record `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round --remote`, with `Scope: round`. I did not run the gate myself.

## Notes

- **R1, R2, R4:** `test_stop_ends_a_running_build_and_records_it` runs a real `factory.py agent` under a stand-in `claude`, then runs a real `factory.py stop`. It asserts `ended: true`, exit 1, and `PERSON_STOPPED` in the problem. It checks that the busy, session and stop globs are empty, and that the record's lines are vouched. The test would fail without the code.
- **R3:** `test_a_cut_stream_is_counted_once_a_message_with_no_cost` is built from `stream-two-replies.jsonl`, both cut and whole. It checks that a message's usage is counted once and that the cut stream has no cost. `test_a_stopped_session_always_records_its_row` covers a cut stream, a whole one and an empty one, and asserts `run_cost()["unknown"] >= 1`.
- **R4:** `test_a_first_spec_draft_stopped_at_plan_leaves_no_record` covers the no-record case at `stage: plan`.
- **R5–R7:** `verdicts` is read in all three record states. After `--record` the tests check that `owed` reads `person` and that `sweep` doesn't list the change as stalled. `start` is checked with and without `stopped`. `rerun` has its spend and one case per refusal, and each refusal asserts the file's bytes are unchanged.
- **R8, R9:** The refusal cases are covered:
  - an agent's session and autopilot's child;
  - an id that names no change;
  - no live session;
  - a lock whose record is free (a dead record);
  - an unknown `--role`;
  - two live sessions with no `--role`;
  - a landing task and a patch task.
  - A gate's lock with no session record is refused, and another change's session is untouched. A two-reviewer end-to-end test stops one and lets the other file its reply.
- **R10:** The check walks the call graph from `cmd_stop` and fails on subprocess, kill and pid names. It also asserts the walk reached the expected functions, so it can't pass by matching nothing.
- **R11, R12:** The tests are marked `portable`. They run `_claude()` on `sys.executable -c` with a sleeping child, one with a stop request in place and one with `AGENT_TIMEOUT` patched. Both can fail, and R12 asserts exit 124, the same problem text and no figures.
- **R13:** `test_no_skill_grants_the_stop` is parametrized over every skill and asserts the build skill holds the `rerun` rule. The R13 changes to `BUILD_GUARDS`, `BUILD_COMMANDS` and `FACTORY_BUDGETS` in `tests/test_skills.py` are consistent with it.
- **R14:** Dead and held tokens are tested side by side.
- **`checks.md`:**
  - **`## The build skill runs the person's stop on their word`:** I expect this to pass. It joins and squeezes the prose before grepping each phrase and awks the bash fences, so a rewrap doesn't break it. Neither check writes to the tree.
  - **`## The factory README names the stop`:** I expect this to pass for the same reasons. It greps the README's *Mechanism* and *Autopilot* sections.
  - I did not run either check.
- This change adds no reader of agent-written text beyond the stream parser. The stream shape comes from a real fixture.
- **Not covered:** the paid-run verification (whether `claude -p` writes a `result` event after `SIGINT`) is the person's, as the spec says.

Test command run: `uv run --group dev pytest -q tests/test_factory_stop.py -n 2` (17 passed).
