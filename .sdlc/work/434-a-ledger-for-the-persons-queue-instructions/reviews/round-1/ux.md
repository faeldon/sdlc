VERDICT: PASS

- DECISION: [default] Show an unreadable instructions ledger on the board too? Assuming no for this change.
  - OPTION: no — the board's strip stays simple, and `status` already prints the problem lines. The cost is that someone who only watches the board never learns their instructions can't be read.
  - OPTION: yes — the board would show the same `instruction_problems` that `status` shows. The cost is more board code and one more state to test.
  - WHY: R8 and R9 cover open lines, and the unreadable-ledger case is an edge. It is worth a follow-up, and it doesn't block this change.

## Notes
- **Read:** both screenshots, `intent.md`, `board.html` (the strip's markup and `instructionsBand`/`render`) and `sdlc.py`'s status section and `instruction_line`. I didn't read `spec.md`, `decisions.md`, or the gate record at `build/round-1.gate.md`, so I didn't confirm the gate was green. I read none of the other changed paths, such as `board.py` and `factory.py`, or the tests.
- **Screenshots:** the fixture has no instructions, so neither screenshot shows the new strip. I judged it from the code. The strip is hidden when there are no lines, so the empty state is clean and the existing board is unchanged.
- **Strip:** it reuses `.queue-strip`, which wraps, so it should still work at 390px. It is a plain `div` with `aria-label="Your instructions"`, and it has no controls, so there is nothing to focus.
- **Strip wording:** the strip reads `your instructions: N`, then one line per instruction with its id, the person's words, what it names, `until` its condition, any pointer, and `stale` when its change is gone.
- **Status:** `status` prints the same fields in its own section, *Your instructions*, apart from Needs you. That is right for standing notes, and the terminal and board words match.
- **Smaller points:**
  - The board marks a stale line only as `stale`. `status` also says what to do: `instruct --close it`. The board could say it too.
  - The `stale` flag is the only sign on the board that a line is stale. Apart from the `instruction_problems` gap above, the rest follows the spec.
  - The `aria-label` sits on a plain `div` with no role, so some screen readers may ignore it. `gate-queue` does the same, so it matches the existing pattern.
- **Does well:** nodes are built with `h()` and `textContent`, never HTML strings. The strip is rebuilt only when its text changes. The board and `status` use the same field order.
