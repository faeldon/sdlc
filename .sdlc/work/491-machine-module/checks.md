# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs name where the machine code lives

R12: only a revert of the doc edits could put `factory.py` back as where the pool's code lives.

```sh
grep -qF 'plugins/factory/scripts/machine_pool.py' plugins/factory/MACHINE.md && ! grep -qF 'plugins/factory/scripts/factory.py' plugins/factory/MACHINE.md && ! cat scripts/sdlc.py scripts/factory_records.py | tr -s '[:space:]' ' ' | grep -qE '`factory\.py`.s `(_machine|machine_of|step_weight|read_ticket|read_urgent|queue_order|gate_turns|slot_range|slot_pick|take_plan|gate_dependents|_take_ticket|_drop_ticket|_drop_pair|_live_tickets|gate_queue_at|_take_place|_slots_text|_use_text|_place_line|machine_slots|_whole|read_hold|_note_cause|_note_ticket|_take_hold|_clear_dead_holds|_append_wait|_children_usage|_use_start|_use_end|_append_history|_history_rows|usable_cores|machine_share|held_weight|_row_cores|measured_cores|fit_weight|_read_cpu|_cpu_busy|_waiting_cores|_read_memory|_short_of_memory|pressure_of|memory_pressure|figures_of|memory_figures|processes_of|memory_split|outside_pressure|process_list|_factory_roots|cpu_of|cpu_reading)\(\)`'
```

## The move changes no code

R13: the moved functions parse as they did in `factory.py`, the reach aside; only an edit inside
one could fail it, and no later change reruns it.

```sh
uv run --quiet python .sdlc/work/491-machine-module/move_check.py
```

## The tests changed only their reach

R14: every test file outside the six that hold the module's line parses as it did, the reach
aside; only an edit to a test's logic could fail it.

```sh
uv run --quiet python .sdlc/work/491-machine-module/reach_check.py
```
