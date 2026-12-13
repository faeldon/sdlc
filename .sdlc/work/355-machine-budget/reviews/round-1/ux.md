VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:5225: an agent may lock only the agents' share of the pool (slots 6–9 of 10), but a full share prints `waiting for an agent slot (4 of 10 in use)`, then `place 1 in line`. The person sees 6 slots free and can't tell why nothing starts. Say that agents' room is full and how big it is, for example `waiting for an agent slot (4 of the 4 agents may hold are in use; 4 of 10 in the pool)`.

## Notes

**What I read**
- Both `index` screenshots (1280x800 and 390x844).
- The intent, spec and decisions.
- `board.html`'s `gateQueue()` and its styles.
- The wait, expiry and config-warning paths in `factory.py`.
- `status`'s Gate queue section and the hand gate's `_hand_slot()` in `sdlc.py`.
- The budget text in the factory README and REFERENCE, and the agent prompts' share paragraphs.

**What I couldn't see**
- Neither screenshot has anything waiting, so the board's queue strip is judged from code. It is hidden when empty, wraps with `flex-wrap` at phone width, and builds its text with `textContent`.
- The terminal wait, timeout and warning messages are also judged from code. I ran nothing.

**Smaller findings**
1. `scripts/sdlc.py:12161`: `status` prints `agent (1)`, a bare number. The board says `agent (1 slot)`; `status` should use the same words.
2. `plugins/factory/scripts/factory.py:6633`: `no agent session ran: … the machine's slots stayed short past the wait` doesn't say what to do next. Adding "rerun the step once the queue has drained (`sdlc.py status`)" would help. The `precheck` and `accept` refusal at `factory.py:8225` could say the same.
3. `plugins/factory/scripts/factory.py:971`: the `gate_jobs` deprecation warning never says what to do. "Remove it; set `[machine] slots` only if the default is wrong" would.
4. `scripts/board.html:734`: the strip and `status` still say "gate queue", though they now list agents and accepts too. The spec keeps the name, so this is only worth knowing.
5. `plugins/factory/scripts/factory.py:5140`: an `accept` step prints `waiting for 7 accept slots`, an internal kind name. "7 slots for the acceptance checks" reads better.

**What it does well**
- A full pool or memory pressure never leaves a silent wait. Each says what it is waiting for and its place in line, and memory pressure is named as its own reason.
- The hand gate also states its time limit, and on expiry says nothing was judged and to run it again.
- The board and `status` show each waiting step's kind, so someone can tell a waiting agent from a waiting gate.
