# Decisions

- [x] R1 (person, direction): Leave dur() and nit 2026-12-19-14 to 457: don't change dur() in this change.
- [x] D1 (builder round 1, default): Stale after 5 minutes (`MACHINE_STALE_SECONDS = 300`)? Going ahead with 300 unless told otherwise. → settled by the approver: The Approach and Open questions say about 5 minutes, and `MACHINE_STALE_SECONDS = 300` is a named, commented constant in `board.html`. A test probes it at 300 s and 301 s. The bound is a display choice only, and a board that can't import the factory's constants makes the alternative worse.
  - OPTION: 300 s — what the Approach suggests; a reading taken at the start of a long gate reads stale before the gate ends, which is true of what it knows
  - OPTION: tie it to `MEMORY_POLL`/`SLOT_GRACE_POLL` — follows the factory's poll rate; the board can't import the factory's constants, so a copy would need a pin
  - WHY: the intent's Approach and Open questions point to about 5 minutes, and a reading is only taken while a step waits, so a short poll interval says nothing about how often a reading is taken
- [x] D2 (builder round 1, default): Show the age once, on the memory label, and show a stale CPU label as `cpu stale` without its figure? Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: age on `mem` only; stale `cpu` drops the figure — the age isn't said twice; an hour-old load figure can't pass for a live one
  - OPTION: age on both labels, as the Approach says — repeats ` · 3m ago` twice on one line
  - WHY: the Outcome's example is `mem ok · 3m ago`, and both labels come from the same reading taken at the same time
- [x] R2 (person, direction): Remove the "Nits taken in: 2026-12-19-14." line from this change's intent.md Approach: 457 takes that nit.
- [x] D3 (code round 1, default): (D1 and D2 stay as the builder's open defaults.) A stale CPU label drops its figure and the age is said once, on the memory word. The intent's Approach said to put the age on both labels. The deviation is declared and reasonable. → decided: the assumed default, confirmed when landing
  - OPTION: age on `mem` only, with `cpu stale` showing no figure — the age isn't said twice, and an hour-old load can't pass for a live one
  - OPTION: age on both labels, as the Approach says — repeats the age on one line
  - WHY: both labels come from the same reading, and the Outcome's example is `mem ok · 3m ago`
  - REASON: scope
