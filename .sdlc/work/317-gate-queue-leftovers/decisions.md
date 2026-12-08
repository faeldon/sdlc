# Decisions

- [x] D1 (builder round 1, default): Should a gate behind the head read memory itself, or take the head's last reading? Going ahead with: each gate reads memory itself, and only on a poll where it found a slot free. → settled by the approver: the intent's Approach already says a gate behind the head reads memory pressure on its own poll and parks on `memory`. `gate_slot()` and `_hand_slot()` do that, reading only when they hold a slot or found one free, so a wait with every slot held behaves as before, as the intent's Outcome requires. The security review accepted it as adding no shared state.
  - OPTION: its own reading, only when a slot is free — no new shared state, and no reading while every slot is held, as today; the cost is an extra reading per poll while a slot is free behind a head that hasn't taken it yet
  - OPTION: the head's last reading, shared through a file in the git common dir — one reading for the whole machine; but it adds a file to write and a stale-reading rule to define
  - OPTION: its own reading on every poll — simplest; but it reads memory even while every slot is held, which changes how a busy-slot wait behaves
  - WHY: the intent's Approach says a gate behind the head reads memory "on its poll", and limiting it to polls with a free slot keeps "every other gate behaves as today"
