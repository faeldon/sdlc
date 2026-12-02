
**Open questions answered:**
- **How memory pressure is read, and what counts:** see R6.
  - macOS: `kern.memorystatus_vm_pressure_level` at 2 (warn) or more, not `vm.memory_pressure`.
  - Linux: PSI `some avg10 ≥ 10`, else `MemAvailable` under 10% of `MemTotal`.
  - Windows: `GlobalMemoryStatusEx` load ≥ 90.
  - Every failure counts as no reading. The thresholds are a judgment, listed under *Ask first* so
    you can move them.
- **Shared bound, or a resource of its own?** Both, in different senses. The memory wait shares
  `SLOT_WAIT`'s clock (one total wait per gate), but its park and refusal name `memory`
  (`MEMORY_BUSY`, `MemoryWaitExpired`), as the intent's constraint asks. The park format and its
  readers don't change.
- **`os.cpu_count()` or `os.process_cpu_count()`?** `process_cpu_count()` where Python has it
  (3.13+), else `sched_getaffinity`, else `cpu_count()`, since the scripts support 3.11. This
  respects affinity but not a cgroup CPU quota, which none of the three reads.
- **Same share for agents as for gates?** Yes, as the intent's Outcome says. Agents already leave
  the full suite to `factory.py check`, which holds a slot (the README's *Agents leave the whole
  suite to the gate*), so the share mostly caps a builder that runs `./check.sh` directly. A
  tighter share for agents would need a count of live agents, and slots for agents are out of
  scope.
- **Does `factory.py check` wait on memory?** Yes, because it goes through `gate_slot()`. It is
  the gate's own command, run by an agent in a gate slot, not a wait "outside the gate".

**Left for the person:**
- **Should the hand gate without the factory also wait on memory?** As drafted it doesn't: it
  takes no slot today, and the memory wait lives in the slot helper.
  - Keeping that leaves a hand-only host exactly as today.
  - Adding it means a wait (and a 30-minute refusal) where there was none, and a memory reading
    path outside a slot.
- **The thresholds.** macOS warn rather than critical will wait more often under heavy but
  survivable load. Critical waits only once the machine is already thrashing.
