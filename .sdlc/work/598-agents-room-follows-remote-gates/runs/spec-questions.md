
The intent's open questions:
- **How large is the agents' room when gates run remotely first?** Answered with a different design from the intent's recommendation. Agents' `small` commands get every slot except the gates' turn (17 of 18). Every other hold keeps today's 6. The measured-fit reservation would give 7 here (history p90 is about 11 cores, so a fit weight of 12), which doesn't meet the Outcome. See R1, R2 and the first alternative.
- **Does a local fallback gate wait for running agents or rank ahead of queued ones?** Answered as recommended. While any gate or accept ticket waits, `small` commands keep to the agents' room. No running command is held back (R5).
- **Does the room follow config alone, or recent fallbacks too?** Answered as recommended: config alone, `round_check` and `round_remote` on the base branch. `land_remote` doesn't widen it (last alternative).
- **Should `slots full` say which room is full?** Answered no, against the intent's recommendation. The queue line and the board card already name the kind, and the new room figures make the wait checkable without changing the shared `CAUSE_WORDS`.

Left for you:
- **The intent's first Constraint can't hold strictly.** "No gate that runs locally waits longer than it does today because agents took its room" can't hold literally once the room is any wider than today. On a remote-first host, a local gate (a fallback, `accept`, `precheck`, hand gate, or a `Weighed: … so here` run) can now wait for `small` commands already running below the agents' room. No new one starts there while it waits, and each ends within its Bash call's timeout. Your options:
  - Accept that bound.
  - Keep a few slots below the wide room for gates as well (for example, keep the gates' weight less the agents' room). That gives agents less than 17 and may miss the Outcome's eleven-step load.
  - Keep today's room and close the bug as wording only. That misses the Outcome.
- **Should `small` commands fill a fixed share rather than everything but the turn?** For example, half the pool. That leaves more room for a local gate in exchange for fewer free slots for agents. I chose everything but the turn because the Outcome's load needs at least 11 slots beside the remote gates.

Design notes:
- The notes' corrected reading has two parts: size the agents' room by how gates run (R1–R3) and show it on the machine line (R8, R9).
- Their first reading, a `turn` cause, is withdrawn by their own correction and listed under Alternatives rejected.
- The notes and the intent don't disagree. The notes name no image or file I couldn't read.

Other notes:
- The intent's Affected list names `_remote_check()` and the landing gate's remote path. This design leaves both unchanged: remote gates keep their one slot in the agents' room.
- The intent says "13 slots held back". It's 12 slots outside the agents' room (0–11): the gate's weight of 13 includes one agent slot.
- Nits: the prompt offered none and the intent names none, so none are taken and there's no `Nits taken in:` line.
