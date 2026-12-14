Round 2 fixes both correctness bugs the code review found, fills the three test gaps, and makes every doc edit asked for. D2's "file the gate turn" is an open follow-up in `notes.md`. Nothing is committed and HEAD is unchanged.

There was no `verified.md` for round 1, so there were no `- KEPT:` lines to work from. I treated each reviewer's `- CHANGE:` as the work list.

## What changed

**Code review**
- **Two builders' checks could block each other.** A check run inside an agent's session (`held > 0`) now never waits on cores. Before, each could wait on the other's session until `SLOT_WAIT`. The slots its session holds already bound it. This replaces my D1 rule, which only left out the check's own change's holds.
- **The head of the queue could be starved on CPU.** A step that starts waiting for cores now writes its measured `cores` into its ticket. A fit step behind it adds the cores that `cpu`-waiting tickets ahead of it need (`_waiting_cores()`), so a light agent can't overtake a gate waiting for cores. Steps admitted by fixed weight read no CPU (R5), so they can still start beside such a head, as they can today.
- **Docstring nit:** `read_hold()`'s docstring now reads correctly in both copies.

**Test review**
- **R3's Linux branch:** `test_on_linux_cpu_pressure_says_stalled` covers pressure at 50.00, at 49.99 and an unreadable file. To make it testable, the path is now a constant, `CPU_PSI_FILE`.
- **Declared cores:** `test_declared_cores_count_above_the_load` covers holds declaring 5 and 4 (it waits, saying `9.0 of 10 in use`), 5 and 3 (an exact fit, it starts), and a dead hold declaring 100 (counts nothing).
- **A check inside an agent's session:** `test_a_check_inside_an_agent_never_waits_on_cpu` covers it with only its own session's hold and with another change's too. In both it takes `fit_weight() - 1` slots and reads CPU only on entry.
- I also added `test_a_later_step_never_overtakes_a_head_waiting_for_cores` and `test_a_step_waiting_for_cores_puts_them_in_its_ticket`.
- **Nit:** the `admitted` assertion now depends on `_children_usage()`, not on whether rows happen to exist.

**Docs review**
- **REFERENCE.md:**
  - The share is the "fixed weight" over the pool, and steps admitted by fit may be told more cores between them than the machine has.
  - Waits can now say `cores busy`, and there is a new `Machine` line in `status`.
  - The board strip's example includes the admission split.
  - `wait_pool` and `idle_pool` now include waits for cores.
  - A use row lists `admitted`.
- **Factory README:** `pool` in `runs/machine-waits.jsonl` includes waits for cores. The two new rules above are stated.
- **Nits:** AGENTS.md says `status` reads the holds too, and CONTRIBUTING.md covers the `SDLC_NO_CPU_READING` switch and the `real_cpu` marker.
- **UX nit:** the waiting line now ends `; CPU is stalled` when Linux's stall veto is the reason.

## Tests

- The new tests went red when I broke the code they cover. One at a time, I made four temporary edits: dropping the queued cores, removing the `held == 0` exemption, writing `total =` for `total +=`, and forcing `stalled` to False. Each was caught by its new test, and the file was restored after each.
- `tests/test_machine.py`, `tests/test_gate_queue.py` and `tests/test_modules.py` together: 461 passed.
- `tests/test_hand_gate.py`, `tests/test_windows.py` and `tests/test_board.py` with a `-k` filter: one failure. My new Linux test's helper wrote a file without `newline="\n"`. After the fix, `tests/test_windows.py` passed in full (255) and the new tests passed again (10).
- ruff check and format are clean, and all four `checks.md` checks pass.
- I did not run the whole suite this round.

## plan.md and notes.md

- **`plan.md`** now names `_waiting_cores()`, `CPU_PSI_FILE` and the exemption for a check inside an agent's session, which replaces D1.
- **`notes.md`** has four open `- [ ]` items:
  - The gate turn (D2): with the default `gate_jobs = 1`, two gates still can't run at once. The spec's Verification step 2 ("Gates sometimes run two at once") can't hold until that follow-up lands.
  - A minimum wall time before a run is added to the history (code review's nit).
  - Saying so when a failed reading mid-wait switches a step to its fixed weight (UX nit).
  - Wording the admission split as slots, not steps. R13 fixes the words, so I left them (UX nit).

- DECISION: [default] (supersedes D1) A check inside an agent's session (`held > 0`) never waits on cores; it takes its fit weight less what its session holds and starts once those slots are free. Going ahead unless told otherwise.
  - OPTION: exempt every nested check from the CPU wait — no two sessions can block each other's checks; the slots the session holds already bound it
  - OPTION: count only gate and accept holds for a nested check — keeps some CPU limit on nested checks; more rules, and any wait between two gates' checks still could run to `SLOT_WAIT`
  - WHY: the code review showed two builders' nested checks waiting on each other's sessions until `SLOT_WAIT`, which breaks R7's promise that a CPU wait ends

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_windows.py
$ uv run --group dev pytest -q tests/test_machine.py -k "linux_cpu or declared_cores or inside_an_agent_never or never_overtakes or puts_them or how_it_was"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script scripts/sdlc.py accept 366 | grep -c '"passed": true'

I fixed one of the two failures in the round-2 gate. The other came from a test this change doesn't touch, and it passed when rerun alone.

- **`test_agents_md_fits_100_columns`:** this one was mine. My round-2 edit to AGENTS.md's factory paragraph (adding `status`'s `Machine` line) made line 319 128 characters wide. I rewrapped the five lines around it to 100 columns, with the wording unchanged. The test now passes; the AGENTS.md acceptance check still passes too.
- **`test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo`:** it failed because `git commit` exited 128 in the test's own scratch repo. The test builds a fresh repo and touches nothing this change changed. Run alone it passes, so I made no change for it. If the gate trips on it again, it needs a look of its own.

I ran `tests/test_feature_map.py` in full plus that retro test (11 passed), and all four acceptance checks pass. I did not rerun the whole suite; the gate will. Nothing is committed and HEAD hasn't moved.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
$ uv run --quiet --script scripts/sdlc.py accept 366
