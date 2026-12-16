I've built the change. Once the approver's decision is in, `agent --task decided` is now refused, and `verdicts` stops on any builder report written after `decision.md`. Every requirement has its test or check, and none of it is committed.

My one full-gate run (`factory.py check 406`) went red on 2 tests out of 6,388, both in `tests/test_machine.py` (`test_a_sessions_bash_timeouts_make_room_for_the_wait`). That test reads `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` from the environment it runs in, and my session's values leaked in. With those two unset it passes (3 passed). It touches no code I changed, but the gate I ran myself was not green; the factory's gate in `build/round-1.gate.md` gives the result that counts.

**Slices**
1. **The refusal (R1–R4, R8).** `_task_prompt()`'s `decided` branch now refuses when `decision.md` exists, through a new `decided_after_decision()` in `factory.py`. The check comes after the existing upgrade, `move` and not-a-decided-line refusals, so those keep their order and words. The message names `decision.md`, says the answer stays in `decisions.md`, and points to `/sdlc-factory:decide <NNN>`. A READY also gets `/sdlc:ship <NNN>`, an ESCALATE gets `/sdlc-factory:build <NNN>`, and an unreadable decision gets both. A restart's `decision-<n>.md` doesn't count as a decision.
2. **The stop (R5, R6).** In `run_state.loop_state()`, a `decision.md` plus a builder report no review has read adds one problem. It names `build/round-<N>.md` and `/sdlc:ship <NNN>`, so the reading is `stop` (way `rerun`), never `handback`, `precheck` or `done`.
3. **Docs (R9, R10).** The build skill's `decide` step has a new paragraph, "An answer after the decision" (prose only). The factory README has a sentence beside **Default** and a paragraph under *The loop's states* table. `checks.md` has both checks, and both pass through `sdlc.py accept`.

**Tests added**
- `tests/test_factory_decisions.py`:
  - `test_decided_is_refused_once_a_decision_is_in[READY|ESCALATE|unreadable]` (R1, R2): no session starts, the change folder is byte for byte unchanged, and the refusal has the right words.
  - `…_under_autopilot` (R8): the refusal is word for word the same.
  - `test_decided_runs_again_after_a_restart_archives_the_decision` (R4).
  - `test_direct_is_refused_once_a_decision_is_in` (R7).
- `tests/test_factory_loop.py`:
  - `test_a_build_after_the_decision_stops_the_run[build|test × READY|ESCALATE]` (R5), including a report no round has reviewed and a change with a `checks.md`.
  - `test_369_a_default_answered_after_ready_never_hands_back_unreviewed` (R6).

**Red first.** The four refusal tests failed before the guard because the builder session ran. The R5/R6 tests went green the first time I could run them, because the machine was short of slots until after I'd written the stop. So I turned the stop off for one run: all five failed, with `verdicts` naming a step instead of a stop, and then I turned it back on.

**Other runs**
- The touched test files plus park, skills, prompts and autopilot: 1078 passed, with `SDLC_FACTORY_AGENT_SESSION` unset. Run inside this session, 4 `tell` tests are refused by that variable.
- ruff check and format on the changed files: clean.

**`plan.md`:** written before the code. The one change since: the README's stop sentence went into prose under the table, not into the `stop` row, whose stage column says `build` while this stop also happens at `test`.

**`notes.md`:** nothing.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q test_factory_decisions.py -k "decision_is_in or after_a_restart" -p no:cacheprovider 2>&1 | tail -30
$ uv run --group dev pytest -q test_factory_loop.py -k "after_the_decision or 369" -p no:cacheprovider 2>&1 | tail -30
$ cd .. && uv run --quiet --script scripts/sdlc.py accept 406 2>&1 | tail -20
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_skills.py tests/test_prompts.py tests/test_autopilot.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_decisions.py tests/test_factory_loop.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_factory_decisions.py tests/test_factory_loop.py
$ env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
