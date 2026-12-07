VERDICT: PASS

## Notes

**Round 1's UX change is made.** `plugins/factory/README.md:274-286` now gives the runnable `uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>` line and the `--clear` form. It says to run it from the main checkout or the change's worktree, and how to find `<factory>` for a clone or a GitHub install. `urgent` takes an id, and the code routes it to that change's worktree, so running it from the main checkout should work.

**The other kept changes are made too.** I checked by reading; I ran nothing.
- `gate_dependents()` now skips an unreadable `intent.md`, and a test writes a non-UTF-8 one.
- The hand-gate tests now cover the urgent file, both timeouts with a dead ticket ahead, and the ticket's `dependents`.
- The place-line test now covers a change of level with the place unchanged.
- The README no longer says that landings never starve builds.

**What I read**
- Both round-2 screenshots (1280x800 and 390x844).
- `spec.md`, `decisions.md`, the round-1 UX review and the round-2 gate record. The gate passed; its last 80 lines show no test count.
- The queue text in the factory README, and the matching lines in `docs/REFERENCE.md`.
- The queue strip in `scripts/board.html`, the `status` section in `scripts/sdlc.py`, and `cmd_urgent()` and `gate_dependents()` in `factory.py`.
- The new tests.

**States I couldn't see**
- Neither screenshot has a gate waiting, so I judged the filled strip from code. It is hidden when the queue is empty, and the board looks as expected.
- `status` also leaves its `Gate queue` section out when nothing is waiting.
- A refused `urgent` says why.

**Smaller findings** (none needs rework here)
1. `status` prints "1 open changes wait on it" and raw seconds, while the board says "1 change waiting on it" with a readable duration.
2. An urgent mark lasts until it is cleared, but shows only while that change has a gate waiting, so a forgotten mark is easy to miss.
3. A gate held by memory pressure is listed in the queue with nothing saying memory is why. Only its own stderr says so.
4. `board.html:228` puts `aria-label` on a plain `div`, which screen readers generally ignore. The visible "gate queue: N" still names the strip.

**Done well:** the README now takes a person from "I want this change first" to a command they can paste. It also says where the mark is kept and that autopilot can't set it.
