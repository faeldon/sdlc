DECISION: READY

**Why**
- Round 2 is `VERDICT: PASS` from code, behaviour, docs, ui and ux.
- The one kept change is made: `docs/REFERENCE.md:2033` now says "kind and step, which wait it is".
- No Critical or High finding is open.
- The only departures from the spec's literal wording are D1/D7 and D3. The builder flagged both and reasoned them through, and the reviewers passed them.
- I read the files only and ran no tests.

**Open items**
- None. The round-2 nits are notes only, not CHANGEs.

**Decisions to confirm**
- SETTLED: D2: A hold's `step` is already the history's key, which `measured_cores()` reads. The spec's *Rename the fallback's step* rejection says to protect it, so the new `label` field follows the spec.
- CONFIRM: D1: The build sets `urgent_by` to None on a `land` ticket, where R12 literally says `marked`. The reason is shown only after `urgent`, so a value there would never show. It is an internal display field, and the person's yes at the landing is enough.
- CONFIRM: D7: This repeats D1 as the code reviewer's entry. The same assumption stands, and the same yes confirms it.
- CONFIRM: D3: A waiting card's title keeps its `waiting for the machine: place … · kind · wait ·` prefix, with the wait's words in place of the cause's. R14's check still fails if the cause's words show where `said` is given. Keeping the prefix keeps the place and time waited in the hover, so a yes is enough.

**Acceptance check `## The docs name each kind of wait`**
- Rewrite it before it lands, though not to compare against `"$SDLC_BASE"`.
- It checks that a phrase is present, not a change against the base, so a base comparison adds nothing.
- The risk is `grep -qF 'cores booked'`, which matches one line at a time. A rewrap in a stacked change could split "cores" and "booked" across two lines and fail a right change.
- Make the three `cores booked` lines whitespace-tolerant, for example `grep -qzE 'cores[[:space:]]+booked' plugins/factory/MACHINE.md`, and do the same for `docs/REFERENCE.md` and `plugins/factory/README.md`.
- `behind`, `deciding` and `fallback` are single words, so a rewrap can't split them. Leave them.

**What the person should see at the landing**
- SHOWN: D4/D8 — A gate on its turn with the whole pool held reads `gates' turn held by …`, never `slots full`. This follows R5's order and is expected.
- SHOWN: D5 — A `short` slots wait's free count can lag behind the slots actually free, because the wait is rewritten only when its kind or names change (R10).
- SHOWN: D6/D9 — 661 hasn't landed and also edits `board.html` and `tests/test_board.py`. Whichever lands second rebases.
- SHOWN: The docs example `1. 003 gate · memory pressure · waited 2m` leaves out the step, which the prose now names. The ux review accepted that.

**For the person at ship**
- Start with `plugins/factory/scripts/machine_pool.py` (`machine_slots()` and the "behind in line" ordering) and `scripts/run_records.py` (`slot_wait()`, `step_label()`, `wait_words()`, `queue_order()`).
- Then read the board's `gateQueue()` in `scripts/board.html`.
- The change adds a field to the machine ticket. `cause` keeps its four values, so older readers still work.
- No published interface needs the person's earlier approval.

- IMPACT: patch — the queue's wait wording and the step and urgency on each row get better, and `cause` is unchanged for older readers.

**Undone items**
`notes.md` doesn't exist, so there are no unticked `- [ ]` items.
