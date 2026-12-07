I've finished reading the code changes. Security review below.

VERDICT: PASS

## Notes

This change adds a queue for the gate slots. Nothing exploitable at Critical or High is in it. The only thing a forged or tampered input can do is change which gate gets a slot next: it reaches no data, runs nothing and removes nothing outside the queue's own files.

**Trust boundaries the change touches:**
- **Ticket files in the git common dir** (`sdlc-factory-gate-ticket-<token>.json` / `.lock`). Every process run by the same user writes and reads them.
  - Tampering: a forged ticket only moves gates around in the queue. `read_ticket()` (`plugins/factory/scripts/factory.py`, copied in `scripts/factory_records.py`) checks every field's type, allows only `land` or `normal` as the level, and refuses `bool` passed off as `int` and dependents below 0. A ticket that won't read is skipped and never stops a gate.
  - Path safety: the token comes from a filename that `glob` returned, so it can't hold `/`. A dead ticket's files are removed only under the two exact names built from that token.
  - The board and `status` call `_queue_tickets(..., clear=False)`, so they remove nothing. They hold a ticket lock only for an instant, and only one no process holds. At worst a factory reader sees a dead ticket as alive for one poll.
- **The urgent marks** (`sdlc-factory-gate-urgent.json`). `cmd_urgent()` refuses under a live autopilot run (`autopilot_running()`) and for an unknown change. It writes by temp file and `os.replace()`. A file that won't read marks nothing, so a corrupt file can't stop a gate.
- **Display:**
  - On the board, the change name, level and wait reach the page only through `h()`, which uses `createTextNode`. There is no HTML sink.
  - `status` prints the change name from a ticket as plain text in the terminal. A same-user forger could put control characters in it. That is Low, and below the trust line the repo already draws.
- **Denial of service by starvation:**
  - A `normal` ticket counts as urgent after `URGENT_AFTER`.
  - `land` tickets always go first, but only a landing's gate writes one, and those come in bounded numbers.
  - A process that holds a live ticket and stalls can block those behind it. Only a process actually waiting for a gate can hold a ticket, and that process can already hold a slot today. `SLOT_WAIT` and the hand gate's own `wait` still bound the gates behind it.

**Medium (not blocking):** "Urgent is the person's alone" is enforced against autopilot's own children, not against a builder session. The builder has `Bash` (`plugins/factory/agents/builder.md:5`). `child_env()` removes the autopilot marker, so a builder could run `factory.py urgent <id>`, or write the urgent file or a `land` ticket directly, and the refusal would never fire. The effect is limited to queue order, and it matches the same-user limit AGENTS.md already states for `--by autopilot` ("a guard against inheriting the marker by accident, not a boundary"). If you want this closed, the cheap fix is a test that no agent prompt or skill names `factory.py urgent`, like `test_only_autopilot_names_by_autopilot`. It would not be a boundary against a builder that writes the file itself.

**Robustness (not security):** in both `gate_slot()` and `_hand_slot()`, `place = next(i for ... if t["token"] == token)` has no default. If the gate's own ticket JSON vanishes (for example, something clears the common dir by hand), `StopIteration` inside the generator becomes a `RuntimeError` and the gate crashes rather than putting its ticket back. Nothing in this change removes a live ticket, so this is only reachable from outside.

- NIT: plugins/factory/scripts/factory.py:5356: `next(...)` with no default crashes the gate (a `RuntimeError` from the generator) if its own ticket file is removed while it waits; fall back to writing the ticket again or to the last place {robustness S low}
- NIT: scripts/sdlc.py:12314: `status` prints a ticket's `change` exactly as the file holds it, control characters included; print `repr` or strip them for a terminal {robustness S low}

**Done well:**
- A ticket's lock is taken before its content is written, so no reader ever sees a ticket without a live holder.
- The writes are atomic.
- The read-only callers (board, `status`) never clear anything.
- `_unlock` now does a real `LOCK_UN`, which keeping one descriptor open across retries needs.
- The board builds every node through `h()`, never from a string of HTML.

**What I checked:**
- The full diff from `0e4fbb3e` across `factory.py`, `sdlc.py`, `factory_records.py`, `board.py` and `board.html`, including the conflict the landing resolved in `tests/test_board.py` (a test file only).
- `decisions.md`: D1–D3 are all settled.
- `h()` in `board.html`, `autopilot_running()`, and the builder's tool list.
- The gate's record `build/land-1.gate.md`: PASS. I did not run the gate. The change adds no dependency and no destructive operation outside the queue's own temporary files.
