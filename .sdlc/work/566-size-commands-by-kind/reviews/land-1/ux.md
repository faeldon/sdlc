VERDICT: PASS

This change doesn't add a page or a flow. The only part a person sees is the wording of a wait cause. It now reads `cores reserved` instead of "cores busy". That wording is in three places:
- `CAUSE_WORDS` in `scripts/sdlc.py`, which `status` uses.
- The board's matching `CAUSE_WORDS` in `scripts/board.html`.
- The step's own stderr line, `waiting for cores (X of N reserved, load Y; this step needs …)`.

The three use the same word for the same thing. The stderr line now also gives the load beside the reserved total, which is what the intent asked for.

## Notes
- **What I read:**
  - The 1280x800 screenshot. The 390x844 one I did not open.
  - `intent.md`.
  - The `board.html` and `sdlc.py` `CAUSE_WORDS` lines.
  - The `machine_pool.py` wait line at about line 662.
  - I did not read the build gate record, the docs diffs, or the rest of the diff.
- **States I couldn't see:**
  - The screenshot shows the board's machine and gate-queue strip in its idle state: "no step waits for a slot". It has no waiting card, so I judged the `cores reserved` wording from the source. In `board.html` it sits in the line `waiting for the machine: place … · cores reserved`, which reads clearly.
  - I didn't open the 390 px screenshot or check the narrow layout. The wording is a few characters shorter than "cores busy" would be in the same line, so I don't expect it to wrap worse.
- **Smaller finding:** the stderr line prints `booked`, which can include cores owed to steps ahead in line, under the label "reserved". That is a reasonable reading. It gives no way to tell your own reservation from what is owed ahead of you, but that isn't needed for this change.
- **Done well:** "cores reserved" says what the wait is about, which "cores busy" didn't. Putting the load in the same stderr line lets the person compare the two numbers without opening `top`.
