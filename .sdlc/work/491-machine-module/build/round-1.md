I moved the 55 machine functions out of `factory.py` into the new `plugins/factory/scripts/machine_pool.py`. It's uncommitted, and the full gate passed. `factory.py` went from 15,611 to 14,382 lines, and the module has 1,328. The suite run gave 7,410 passed and 69 skipped, with ruff and `claude plugin validate --strict` clean.

Two spec requirements didn't hold as written, so I went ahead on a default; the decision at the end needs your confirmation.

- **R6, two source pins.** Two pins compare a moved function's source text with core's copy: `read_hold()`/`_whole()` in `test_modules.py` and `memory_pressure()` in `test_hand_gate.py`. The moved code now reads `factory.<name>`, so the text no longer matches. Both pins now drop that `factory.` prefix before comparing, as the existing `landed_tip()` pin already does. The memory pin also ignores line breaks, because one line had to be rewrapped to stay under 100 columns.
- **R14, five more exemptions.** The check rewrites `factory.machine_pool` to `factory` and compares each test file with its base. Five definitions outside R14's six files reach the moved code in a way that rewrite can't show, so `reach_check.py` lists them in `EXEMPT`:
  - `conftest.py`'s `no_memory_reading`, which finds the module at run time;
  - `test_hand_gate.py`'s memory pin;
  - `test_hand_gate.py`'s `WAIT_TURN` child script, which reaches the module as `mod.machine_pool`;
  - `test_gate_queue.py`'s `test_a_long_wait_counts_as_urgent`, which now reads `URGENT_AFTER` from `factory` because the constant stayed in the script;
  - `test_gate_queue.py`'s `test_the_machine_doc_quotes_what_the_code_prints`, which now reads `machine_pool.py`'s file because the message moved there.

  With the list emptied, the check fails on exactly those five.

**What I built**
- **The module's line (R1–R6, R10, R11).** `tests/test_modules.py` gets `MACHINE_PY`, `MACHINE_NAMES` (the 55), `MACHINE_STAYS`, the `PAIRS` row, the sibling lists and the `[machine_pool]` cases. It also gets the six new tests the spec names, and `test_the_machine_records_names_stay_pinned` now covers all 19 names. `gate_dependents` left `HOLD_STAYS`, and `holding.py` still may not define it. All of these failed first because the module didn't exist yet.
- **The move (R13).** A throwaway script outside the repo did the mechanical part:
  - It moved the 55 functions in their original order, each with the comment lines directly above it.
  - It rewrote each shared name as `factory.<name>` in the module, and each call from code that stays as `machine_pool.<name>` in `factory.py`.
  - It used Python's `symtable` to tell globals from locals, because `stalled` is both a top-level name and a local in three moved functions. A plain name match would have broken them.

  The loader sits beside `_load_holding()`. `landing.py`'s only edit is the `factory.machine_pool.machine_slots(` call, and `autopilot.py` is untouched.
- **The tests' reach (R14).** 13 test files and `conftest.py` now reach moved names through `factory.machine_pool`. Child scripts held in test strings that now run past 100 columns carry `# noqa: E501` after the string, so their text still matches the base.
- **The lists (R7–R9).** `machine_pool.py` is now in `SCRIPTS`, `FILES`, `UNTRIGGERED` and `NO_REF_MOVES`, and I added `test_every_factory_script_is_checked_for_windows`. These were red first.
- **Heat indicator.** `TOP` in `.sdlc/function-heat.py` dropped from 11 to 10. With a tenth file, 11 put the rows at 21,619 characters, over the 20,000 limit. The next retrospective's rows will compare one fewer function per file, as the spec's Design anticipated.
- **Docs (R11, R12).** The factory README, `AGENTS.md` and `MACHINE.md` now name `machine_pool.py`. Core's docstrings that called a moved function "`factory.py`'s" now say `machine_pool.py`'s. I changed `read_hold()`'s docstring the same way in both copies so the pin still matches.
- **Acceptance checks.** `checks.md` has three sections: the R12 docs greps, `move_check.py` for R13 (671 definitions, 0 problems) and `reach_check.py` for R14 (93 files, 0 problems).

`plan.md` is written and has an "As built" section covering the departures above. Nothing is left in `notes.md`.

- DECISION: [default: spec] Let the move's checks allow for the reaches the spec's rewrite can't show? Going ahead with: the `read_hold()`/`_whole()` and `memory_pressure()` source pins compare with the `factory.` reach dropped (the memory one ignoring line breaks too), and R14's check exempts the five named definitions.
  - OPTION: exempt the five and normalise the two pins — each change is a reach, no assertion weakened; the check lists every exemption with its reason
  - OPTION: widen R14's rewrite to any `<x>.machine_pool` — covers `WAIT_TURN` without naming it; still needs the other four, and loosens the check for every file
  - OPTION: keep `memory_pressure()` and `read_hold()` in `factory.py` — the pins stay as they were; breaks R1 and R4, and the module would call back into the script
  - WHY: R6's pins and R14's rewrite assume a pin compares behaviour; these five compare source, a file or a run-time lookup
- PERSON: check that CI's Windows job is green on the pushed tip, the maintainer
- PERSON: optionally, once landed, watch one real factory gate and check the board's Machine strip and `status`'s `Machine` line show its slots and hold as before, the maintainer

## Evidence

```
$ uv run --quiet python .sdlc/work/491-machine-module/move_check.py
$ uv run --quiet python .sdlc/work/491-machine-module/reach_check.py
$ grep -qF 'plugins/factory/scripts/machine_pool.py' plugins/factory/MACHINE.md && ! grep -qF 'plugins/factory/scripts/factory.py' plugins/factory/MACHINE.md && ! cat scripts/sdlc.py scripts/factory_records.py | tr -s '[:space:]' ' ' | grep -qE '`factory\.py`.s `(_machine|machine_of|step_weight|read_ticket|read_urgent|queue_order|gate_turns|slot_range|slot_pick|take_plan|gate_dependents|_take_ticket|_drop_ticket|_drop_pair|_live_tickets|gate_queue_at|_take_place|_slots_text|_use_text|_place_line|machine_slots|_whole|read_hold|_note_cause|_note_ticket|_take_hold|_clear_dead_holds|_append_wait|_children_usage|_use_start|_use_end|_append_history|_history_rows|usable_cores|machine_share|held_weight|_row_cores|measured_cores|fit_weight|_read_cpu|_cpu_busy|_waiting_cores|_read_memory|_short_of_memory|pressure_of|memory_pressure|figures_of|memory_figures|processes_of|memory_split|outside_pressure|process_list|_factory_roots|cpu_of|cpu_reading)\(\)`'
$ uv run --group dev pytest -q tests/test_function_heat.py
$ uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_gate.py tests/test_factory_park.py tests/test_unrun.py tests/test_factory_ui.py tests/test_suite_shape.py tests/test_metrics.py tests/test_factory_sweep.py tests/test_board_browser.py
$ uv run --group dev ruff format .sdlc/work/491-machine-module/ && uv run --group dev ruff check .sdlc/work/491-machine-module/
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 491
```
