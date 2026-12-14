I fixed the last review finding: a step alone in the pool could still start ahead of the queue head while the head was waiting for cores. Now it waits. One thing is still open: `spec.md`'s R7 and R6 have not been amended (DECISION below). The named tests and ruff pass. I did not run the full suite; the gate will.

## Round 3 report

**Slice: a lone step never overtakes a head waiting for cores** (decision-1, the code review's F18 kept as UNDONE)
- **Red first.** I moved the body of `test_a_later_step_never_overtakes_a_head_waiting_for_cores` into a helper, `_behind_a_head_waiting_for_cores`. The existing test runs it with a live hold. A new test, `test_a_lone_step_never_overtakes_a_head_waiting_for_cores`, runs the same helper with no hold. Before the fix the new test failed for the expected reason ("it overtook the head waiting for its cores"). It is a separate test rather than a no-hold case inside the existing one: the existing test always declares a hold for its "starts" assertion.
- **Green.** In `machine_slots()`, `_waiting_cores(where, queue[:place])` is now read on every CPU check.
  - When `_cpu_busy()` is None (no other live hold) and some step ahead in line is waiting for cores, the step waits.
  - With nothing waiting ahead, the lone step starts whatever the reading says, as before.
  - The first waiting head has nothing ahead of it, so it starts, and every CPU wait still ends.
  - In the lone case the `waiting for cores` line shows the load plus the cores owed. It no longer appends "CPU is stalled", because a stall isn't why that step waits.
- **F20.** `test_a_step_never_counts_the_cores_a_step_behind_it_waits_for` puts a `cpu`-waiting ticket behind a landing's agent and asserts the agent starts at once, with a live hold and without. I briefly changed `queue[:place]` to `queue`: both cases failed. I then restored the file and checked the slice was back.
- **Docs.** I updated the matching sentences in the `machine_slots()` and `_cpu_busy()` docstrings and in `plugins/factory/README.md`.
- **plan.md.** It now notes the round-3 rule in the `_waiting_cores()` entry, and the R7/R9 lines in Tests list the new tests.

**Decision-1's next steps**
- **Amend R7, and write D3 into R6:** not done by me. The builder never edits `spec.md`, so this is raised below.
- **Reviewer's fix (wait when `busy` is None and something ahead waits for cores):** done.
- **No-hold case added:** done, as its own test (above).
- **F20 test:** done.
- **Docstring and README:** done.

Nothing new in `notes.md`.

- DECISION: [default] Build the rule decision-1 gives (a lone step starts whatever the reading says only when no step ahead of it in line is waiting for cores) over R7's current text, and leave the wording change in `spec.md`'s R7 and R6 (R6 also gets the D3 nested-check exemption) to the person or a spec-writer. Going ahead with that unless told otherwise.
  - OPTION: build to decision-1's rule now and amend the spec's words separately — the code meets R9 and the intent's queue order; until it's amended, R7's text says less than the code does
  - OPTION: hold the build until `spec.md` is amended — the spec and code match at every point; costs another stop for wording the person already gave
  - WHY: the person sent this back for the build that decision-1 describes, and a builder must never edit `spec.md`

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py -k "overtakes or behind_it or lone or cpu or cores or fit"
$ uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py
