I've dealt with all four KEPT lines. Three are done as asked. The fourth, the stale culprit (C2), I did differently, because the spec says the opposite. The full gate passes (7253 passed, 69 skipped, ruff clean, both manifests valid), and nothing is committed.

**KEPT lines**
- **ux C1 (the culprit sits in the `nowrap` headline):** the `m-culprit` span is no longer in the headline. It is now a line of its own under the gauge, outside it, because the gauge's `min-width: max-content` would otherwise grow to fit the text. A new `.m-culprit` CSS rule makes it wrap (`white-space: normal; overflow-wrap: anywhere`) and shows it in the wait colour. The span's words are unchanged and it still follows the memory figure.
- **ux C2 (a stale culprit reads as current):** I didn't drop the line on a stale reading, because R15 says the board shows it "fresh or stale (a stale strip already says its age)". R14 prints it in `status` with no age limit.
  - On the board, a stale culprit is now muted and slanted (`m-culprit stale`), like `cpu stale · mem stale`.
  - In `status`, the Machine heading above the culprit line showed the reading's age only when the reading had memory or CPU figures. It now always shows it when the culprit line prints, so an old culprit always has its age just above it.
  - The reason is in `notes.md`, and the decision below asks whether to drop it instead.
- **docs C3:** added the sentence to `docs/REFERENCE.md` after "the same on the board's card", as the reviewer worded it.
- **docs C4:** added to the `Machine:` paragraph in `docs/REFERENCE.md`, after the `, stalled` / `, pressure` / `, critical` sentence. It says that under pressure with a named outside process, `status` prints `Machine` with its age even when no slot is held, then the `memory held by <name>, <x> GB; the factory's own steps hold <y> GB` line. It says the board shows the same words on a line of their own, muted once stale, and points to the factory README's *Parked under memory held outside the factory* for the rule.

**Tests**
- `tests/test_board.py::test_machine_line_names_the_culprit` now checks four more things: the culprit is out of the headline, it is the line right under the gauge, it reads `m-culprit stale` once the reading is stale, and the CSS lets it wrap. It failed before the fix because the culprit text was still in the headline.
- New `tests/test_sdlc.py::test_status_dates_the_culprit_line`, with two cases: with the memory figures and without them. The no-figures case failed before the fix: the heading read a bare `■ Machine`.
- After the fixes: the board's machine and strip tests, 21 passed; the status culprit and machine tests, 7 passed.

**`plan.md`:** the `sdlc.py` and `board.html` entries now give the culprit's place and age handling, and R14's test list includes the new test.

**`notes.md`:** a new "Round 1" line explaining why C2 was done this way, beside the three earlier lines.

- DECISION: [default] Keep naming the culprit on a stale reading, as R14 and R15 say: muted on the board, and in `status` the heading above it gives the reading's age. Going ahead with that unless told otherwise.
  - OPTION: keep it, marked as old — what the spec asks; the person still sees who held the memory last, with its age beside it
  - OPTION: drop it past `MACHINE_STALE_SECONDS` — the board never names a process from an old reading, but it would need R14 and R15 changed
  - WHY: R15 explicitly says "fresh or stale", and the ux reviewer's worry is covered by showing the age and muting the line

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 468
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k "culprit or machine or strip or agent_park_reads"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py -k "culprit or machine or Machine"
```
