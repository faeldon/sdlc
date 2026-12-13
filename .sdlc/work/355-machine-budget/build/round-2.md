I've addressed all nine kept changes and all four nits from round 1, and the full gate is green: 5715 passed, 61 skipped, lint clean, both plugin validations passed. Nothing is committed.

**The one code bug.** A gate could only use the first `gate_jobs` × its weight slots (0–6 on a pool of 10). One agent left on slot 6 could hold a gate back even with 9 of 10 slots free.
- Now each gate holds one of the first `gate_jobs` slots as its turn, and takes the rest of its weight from any slot, non-turn slots first.
- `gate_jobs` still caps how many gates run at once. A gate or accept may now use any slot, as the spec's Design says, and no new lock file is needed.
- A gate waiting with no turn free claims nothing ahead of others, so agents behind it aren't blocked while another gate runs.
- The copy in `scripts/factory_records.py` matches and is pinned by a test. The hand gate uses that copy, so it changes too.

**Kept changes**
- **Gate slots:** fixed as above. New tests `test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back` (the reviewer's case, with an agent on slot `gate-1`) and `test_gate_jobs_gates_fit_and_one_more_waits`. The range and pool tests were updated: a gate's first slot is now its turn.
- **`SDLC_MACHINE_HELD` leaking into the suite:** a new autouse fixture, `no_machine_hold`, in `tests/conftest.py` clears it. The four tests the reviewer named pass with `SDLC_MACHINE_HELD=1` set.
- **Autopilot and seed holds:** `test_sessions_outside_a_change_wait_for_their_weight` (full pool: no session, nothing written, the problem names the machine's slots) and `test_sessions_outside_a_change_are_told_their_share` (3 cores of 18 in a pool of 6), each run for both the autopilot planner and the seed spec-writer.
- **UI review's hold:** `test_a_ui_review_holds_two_slots_before_its_screenshots` runs `cmd_agent` with a stand-in for the screenshots. With one slot of the agents' room free it takes no screenshots; once two are free it takes them while holding 2.
- **Agent past the wait:** that test now runs over build, land-review and mend, with spies on the landing and mend records. Nothing is recorded past the wait, and each record is made once the pool is free. A new `test_an_agent_past_a_memory_wait_names_the_memory` covers the memory wording.
- **Nested check:** `test_a_check_inside_an_agent_starts_past_a_gate_that_cannot`. A live gate ticket waits ahead, at landing level, needing 3 slots with 2 free. A check with `SDLC_MACHINE_HELD=1` still starts. Planned as an ordinary check, it waits: "no 2 gate slots came free".
- **Acceptance checks' share:** `test_the_acceptance_checks_are_told_their_share` calls the real `_sdlc()` with `subprocess.run` stubbed. With `SDLC_CPUS=77` already set, `cpus=12` gives 12; with no `cpus` given, 77 is left alone.
- **Agent wait message:** it now names the agents' own room first, e.g. `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`. Gate lines are unchanged.
- **README, past the wait:** reworded as the reviewer gave it. A build round's gate records no attempt and parks the change; a landing's gate stops the train; check, precheck and accept record nothing.
- **README, the gate queue:** now speaks of steps rather than gates (the 30-minute rise, nothing pre-empts a running step, the place line). `factory.py urgent` is described as moving a change's waiting steps, its gates and agent sessions included. Both bullets are reflowed, and the turn rule and the agent's wait line are added.

**Nits**
- **Agent prompts:** in the arbiter, reviewer-code, reviewer-docs, reviewer-security and reviewer-test prompts, the `check` sentence now ends "that gives you no leave to run it, which this file forbids you". I kept the phrase the R12 test requires rather than dropping it.
- **Levels:** `test_each_heavy_step_asks_its_level` checks that accept and a landing agent queue at `land`, and precheck and a build agent at `normal`.
- **README config block:** `# gate_jobs = 1` moved above the `[machine]` header.

**Seen failing:** I wrote these tests after the code. So I removed three protections on purpose (the nested check's priority rule, the `SDLC_CPUS` line in `_sdlc()`, and the UI weight of 2) and saw the UI, nested-check and acceptance-share tests fail. Then I restored `factory.py` and confirmed it matches the copy taken before.

**`plan.md`:** an "As built" entry for round 1 describes the slot rule and lists the new tests, and the earlier "How slots are taken" paragraph is corrected. `notes.md` is unchanged.

- DECISION: [default] A gate holds one of the first `gate_jobs` slots as its turn, and takes the rest of its weight from any slot, non-turn slots first. Going ahead with that.
  - OPTION: a turn slot plus the rest from anywhere — keeps the `gate_jobs` cap with no new lock name, and a stray agent never holds a gate back; with `gate_jobs > 1` and a crowded pool, a gate may take another gate's turn slot as part of its weight
  - OPTION: open the whole pool to a gate only when a second gate couldn't fit anyway — a smaller change; still fragments with `gate_jobs = 2` on 10 slots
  - WHY: the verified change's first suggestion, and the spec's Design ("a gate or accept may lock any slot")
- DECISION: [default] A gate waiting with no turn slot free claims no slots ahead of the steps behind it. Going ahead with that.
  - OPTION: claim nothing — agents keep starting while another gate runs; the waiting gate has to gather its slots once a turn frees
  - OPTION: claim its other slots anyway — the gate starts sooner after the turn frees; agents behind it stall for a whole gate run
  - WHY: R5's "one that couldn't start claims nothing"

- UNTESTABLE: none
- PERSON: run three builds and a landing in parallel on one machine, and check that the load average stays near the core count and that `status` and the board list agents and gates with their kinds; the maintainer

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ SDLC_MACHINE_HELD=1 uv run --group dev pytest -q -n auto tests/test_factory_park.py::test_a_memory_wait_past_its_bound_parks_on_memory tests/test_factory_park.py::test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1 tests/test_factory_gate.py::test_two_checks_with_one_slot_run_one_after_the_other tests/test_factory_gate.py::test_a_check_waits_for_a_gates_slot
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 355
