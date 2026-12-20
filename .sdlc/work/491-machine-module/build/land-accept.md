ACCEPT: PASS

## Attempt 1

Held: The docs name where the machine code lives: `grep -qF 'plugins/factory/scripts/machine_pool.py' plugins/factory/MACHINE.md && ! grep -qF 'plugins/factory/scripts/factory.py' plugins/factory/MACHINE.md && ! cat scripts/sdlc.py scripts/factory_records.py | tr -s '[:space:]' ' ' | grep -qE '`factory\.py`.s `(_machine|machine_of|step_weight|read_ticket|read_urgent|queue_order|gate_turns|slot_range|slot_pick|take_plan|gate_dependents|_take_ticket|_drop_ticket|_drop_pair|_live_tickets|gate_queue_at|_take_place|_slots_text|_use_text|_place_line|machine_slots|_whole|read_hold|_note_cause|_note_ticket|_take_hold|_clear_dead_holds|_append_wait|_children_usage|_use_start|_use_end|_append_history|_history_rows|usable_cores|machine_share|held_weight|_row_cores|measured_cores|fit_weight|_read_cpu|_cpu_busy|_waiting_cores|_read_memory|_short_of_memory|pressure_of|memory_pressure|figures_of|memory_figures|processes_of|memory_split|outside_pressure|process_list|_factory_roots|cpu_of|cpu_reading)\(\)`'` isn't read-only: `!` isn't a read-only program the list names
Build: 7d60f790146d65a7
By: precheck

- held: The docs name where the machine code lives: `grep -qF 'plugins/factory/scripts/machine_pool.py' plugins/factory/MACHINE.md && ! grep -qF 'plugins/factory/scripts/factory.py' plugins/factory/MACHINE.md && ! cat scripts/sdlc.py scripts/factory_records.py | tr -s '[:space:]' ' ' | grep -qE '`factory\.py`.s `(_machine|machine_of|step_weight|read_ticket|read_urgent|queue_order|gate_turns|slot_range|slot_pick|take_plan|gate_dependents|_take_ticket|_drop_ticket|_drop_pair|_live_tickets|gate_queue_at|_take_place|_slots_text|_use_text|_place_line|machine_slots|_whole|read_hold|_note_cause|_note_ticket|_take_hold|_clear_dead_holds|_append_wait|_children_usage|_use_start|_use_end|_append_history|_history_rows|usable_cores|machine_share|held_weight|_row_cores|measured_cores|fit_weight|_read_cpu|_cpu_busy|_waiting_cores|_read_memory|_short_of_memory|pressure_of|memory_pressure|figures_of|memory_figures|processes_of|memory_split|outside_pressure|process_list|_factory_roots|cpu_of|cpu_reading)\(\)`'` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: 7d60f790146d65a7

- The docs name where the machine code lives: exit 0, passed
    (no output)
- The move changes no code: exit 0, passed
    against HEAD: 671 definitions, 0 problems
- The tests changed only their reach: exit 0, passed
    against HEAD: 93 files, 0 problems

## Attempt 3

Verdict: PASS
Build: be3fb1c022ab6608
By: train

- The docs name where the machine code lives: exit 0, passed
    (no output)
- The move changes no code: exit 0, passed
    against HEAD~1: 672 definitions, 0 problems
- The tests changed only their reach: exit 0, passed
    against HEAD~1: 93 files, 0 problems
