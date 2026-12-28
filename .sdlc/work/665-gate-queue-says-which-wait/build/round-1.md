I've built the change to all 16 requirements; it's uncommitted on its branch. The full-suite `check` came back red, and the single failure doesn't look like mine (details below). Each waiting ticket now records which wait it is, and `status` and the board show that in place of the four cause words. A ticket from older code still shows its cause's words.

## Slices built
1. **The pure rules (`scripts/run_records.py`).** This holds the list of wait kinds, the step names, and `read_wait()`. `take_plan()` and the new `slot_wait()` now share one walk of the queue. Also here: `step_label()`/`step_words()`, `wait_moved()`, `shown_wait()`, `wait_words()`, and `urgent_by` in `queue_order()`. `read_ticket()` returns `wait`, `step` and `task`; `read_hold()` returns `label`.
2. **The factory's pool (`plugins/factory/scripts/machine_pool.py`).** A new ticket starts as `deciding` and names its step and task. Cause and wait are written in one rewrite. Each poll works out the slots wait first, so a step behind in line reads `behind`/`turn-kept` whatever memory and CPU say; otherwise the memory or CPU branch decides the wait. `factory.py` passes `fallback` at the two fallback sites and `task` through `agent_hold()`.
3. **The hand gate and `status` (`scripts/sdlc.py`).** The hand gate writes `deciding`, every slots kind, and `mem-unread` for memory. `gate_queue()` gives each row `said`, `step` and `urgent_by`, and the `status` line prints them in the spec's order.
4. **The board.** Each row shows the step's words after its kind and the wait where the cause words were; the hover adds `urgent (marked)`/`(aged)` and the full wait. A waiting card's title uses the wait's words. The icon still comes from the cause.
5. **Docs and `checks.md`.** `MACHINE.md` has a new *Which wait it is* section, and its worked case now reads `CPU busy`. `REFERENCE.md`'s gate queue paragraph and the factory README's *The gate queue* name the kinds of wait. The README's list of what `sdlc` reads of the factory's notes the wait. `outside_pressure()`'s docstrings now name `memory_wait()` among its readers.

## Proof each test can fail
For each one I broke the code with an Edit, ran the test by name, saw it fail on its assertion, and put the code back.
- **R1:** `read_ticket()` took `wait` raw. `test_a_wait_that_wont_read_leaves_the_ticket` went red (`'deciding' is None`).
- **R2:** `shown_wait()` returned any wait whatever its cause. `test_an_older_ticket_reads_as_its_cause` went red (`'memory press…' == 'slots full'`).
- **R3:** I dropped `deciding` from both `_take_ticket()`s. Both `test_a_new_ticket_says_deciding` tests went red. They first failed on a `KeyError`, so I made them read with `.get()` and they then failed on their assertions.
- **R4:** `slot_wait()` used `>` for `>=`. `test_slot_wait_agrees_with_take_plan` went red.
- **R5:** `turn-kept` was always written as `behind`. `test_each_slots_wait_names_itself[turn-kept]` went red.
- **R6:** I dropped the `in_line or` before the memory and CPU waits. Both cases of `test_a_step_behind_in_line_says_so_under_pressure` went red (`mem-unread`, `cpu-behind`).
- **R7:** I dropped the kept turn's `left -= set(kept)` from the shared walk. 370's existing `test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind` went red.
- **R8:** `memory_wait()` skipped `outside_pressure()`. `test_each_memory_wait_names_whose` went red.
- **R9:** the `cpu-booked` test became `booked > load + 100`. `test_each_cpu_wait_names_itself` and `test_the_cores_booked_wait_of_2026_12_28_is_written` went red.
- **R10:** `wait_moved()` always returned True. `test_a_wait_is_written_when_it_changes` went red (one wait written many times).
- **R11:** `step_label()` always gave `round-check`, so `test_each_step_names_itself` went red. Without the gate's `fallback: True`, and with `check`'s `fallback=False`, `test_a_fallback_says_so` went red each time.
- **R12:** I made age win over the mark. `test_urgent_says_marked_or_aged` went red.
- **R13:** I cut `room-full`'s words and dropped `(marked)`. `test_each_wait_has_its_words` and `test_status_says_which_wait` went red.
- **R14:** I dropped `said` from the row and the card. `test_a_queue_row_says_which_wait` and `test_a_machine_wait_is_one_line` went red.
- **R15:** the hand gate wrote a fixed `short`. `test_the_hand_gate_says_which_wait` went red.
- **R16:** proved by the `checks.md` section `## The docs name each kind of wait`, which passes when run by hand.

## Existing tests I edited
- **The four `_note_cause` stand-ins** (`test_a_wait_that_switches_cause…`, and three in `test_machine.py`): only their signatures changed, so the new `wait` argument passes through. No assertion changed, as R7 requires.
- **`test_status_names_each_waits_cause` (359):** its setup now writes its tickets without `wait`, as an older writer's. Its assertions are unchanged; a new ticket reads `deciding` under R3.
- **`test_a_ticket_without_a_weight_reads_as_one_gate_slot` (355):** its expected dict gains `"wait": None, "step": None, "task": None`. This one is an assertion edit, outside R7's list, because R1 extends what `read_ticket()` returns.

No `plan.md` was written; the scaffold is left unfilled. No `notes.md`.

- DECISION: [default: spec] `urgent_by` is None for a `land` ticket, even one whose change is marked: it only says why a row ranks `urgent`. Going ahead unless told otherwise.
  - OPTION: None for `land` — the reason shows only where `urgent` is shown; R12's literal wording differs
  - OPTION: `marked` on a land ticket too — literal; it would describe a level the ticket doesn't rank at
  - WHY: status and the board show it after `urgent` alone
- DECISION: [default: spec] A hold's step key is a new field, `label`, because a hold's `step` is already the history's step name, which `measured_cores()` keys on. Going ahead unless told otherwise.
  - OPTION: `label` — keeps the history's key and the hand gate's hold unchanged
  - OPTION: reuse `step` — one name for both, but it splits the history the spec protects
  - WHY: the spec's *Rename the fallback's step* rejection
- DECISION: [default: spec] A waiting card's title keeps its `waiting for the machine: place … · kind · wait ·` prefix, with the wait's words where the cause's were. Going ahead unless told otherwise.
  - OPTION: prefix kept — the hover still says the place and the time waited
  - OPTION: the wait's words alone — R14's literal "title is said"; the place and time are lost from the hover
  - WHY: R14's check fails only when the cause's words show where `said` is given
- FINDING: Under R5's order, a gate on its turn with the whole pool held reads `gates' turn held by …`, never `slots full: … held by …`. Only a step without a turn (a fit gate, an accept, an agent) reaches `pool-full`.
- FINDING: A slots wait is rewritten only when its kind or the names in it change (R10), so a `short` wait's free count (`needs 13 slots, 5 free`) can lag behind the slots actually free.
- FINDING: 661 hasn't landed yet. The spec asks for this change to be built after it; 661 edits `board.html` and `tests/test_board.py`, so whichever lands second rebases.
- UNTESTABLE: none

## Evidence
- **New tests by name** (`uv run --group dev pytest -q -p no:randomly tests/test_gate_queue.py -k "wont_read or older_ticket or behind_shows or agrees or names_itself or urgent_says or has_its_words"`, plus the named tests in `test_machine.py`, `test_hand_gate.py` and `test_board.py`): all pass, after a red first run on the missing names.
- **Whole files:** `tests/test_gate_queue.py` + `tests/test_hand_gate.py`: 293 passed. `tests/test_machine.py` + `tests/test_factory_gate.py`: 889 passed, plus the one fixed above. `tests/test_board.py` + `tests/test_run_records.py` + `tests/test_board_browser.py`: 708 passed, 87 skipped. `tests/test_modules.py` + `tests/test_feature_map.py`: 226 passed. `pytest --static`: 8 passed.
- **Lint:** `uv run --group dev ruff check .`: clean. `ruff format --check .`: 526 files already formatted.
- **Full suite** (`factory.py check 665`): exit 1, 11268 passed, 94 skipped, 1 failed. The failure was `test_static_gate.py::test_the_set_passes_within_its_budget`: the static set took 16.96s against its 5s budget while the machine's load average was about 45. Rerun by name it passed in 3.06s (one rerun at the same load failed after 88s). None of my changes are in that set.
- **Docs search:** `git grep` for `cause unknown|cores reserved|slots full` across `README.md`, `docs/`, the factory README, `MACHINE.md` and `AGENTS.md`, and for `"cause"` and `Gate queue|gate_queue` in the docs. That found the worked case in `MACHINE.md` and the README's shared-files list, both updated; retro's time-by-cause still reads `cause`, so its line stays.
- **Acceptance check:** the `checks.md` block run by hand under `sh -e`: CHECK-OK.
- **Tree:** `git diff` holds none of the proof's broken edits, and `HEAD` is unchanged.
