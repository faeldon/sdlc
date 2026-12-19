---
id: 459
slug: machine-reading-says-its-age
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T07:37Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-17
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-19-17]
---

# 459 — The Machine strip says how old its reading is, and never shows a stale one as current

## Problem

The board's Machine strip reads as live when it isn't (2026-12-19-17). `machineLine()` in
`scripts/board.html` shows `mem ok`, `mem pressure` or `mem –`, and the `cpu <load>/<cores>`
figure beside it, from `st.machine.reading`. `sdlc.py`'s `machine_use()` reads that from the
factory's `MACHINE_READING` file in the git common dir, which a heavy factory step writes only as
it waits for slots. Between steps nothing refreshes it, so the label can be an hour old while it
looks current; its age is only in the hover title (`read at …`). During 456's first landing the
board said `mem ok` from a reading taken at 06:27:43Z while at 07:11Z the machine's
memory-pressure level read 2 (warning) and a test sat stuck in the memory wait: the one place a
person looked to ask "is the machine the problem?" said no. `status`'s `■ Machine` line prints the
same reading's `cpu` figure with no age either.

The strip's duration helper has a smaller flaw of its own on the same page (nit 2026-12-19-14):
`dur()` has no unit above hours, so a long wait reads `751h 12m`.

## Outcome

- The strip says the reading's age beside its labels (`mem ok · 3m ago`), from the reading's `at`
  and the time `state.json` was served, so no reading reads as current without saying when it was
  taken.
- Past a fixed staleness bound (a constant in `board.html`, named and commented), the memory and
  CPU labels are drawn muted and say `stale`, never in the `ok` style and never in the `over`
  (warning) colour, and the CPU bar is left out, so an old reading can't pass for a live one
  either way. The title still gives the exact `read at` stamp.
- `status`'s `■ Machine` line says the reading's age after its `cpu` figure, the same way.
- `dur()` gives days past 48 hours (`31d 7h`), so no duration on the board reads in hundreds of
  hours.
- Tests prove each: a fresh reading shows its age and its usual style, a reading past the bound
  is drawn stale with no bar, and `status` prints the age; `dur()`'s units at the boundaries.

## Adds or removes

Adds an age to a label that already exists, and one staleness bound. Reading memory live when the
board serves `state.json` would remove the staleness altogether, but it makes the read-only board
run a platform command on every poll, and a CPU reading needs the factory's sampling, which
`sdlc.py` doesn't have; saying the age keeps the board a reader of files.

## Affected

- **Area:** the board's Machine strip and `status`'s Machine line.
- **Files & components:** `scripts/board.html` (`machineLine()`, `dur()`), `scripts/sdlc.py`
  (`status`'s `■ Machine` line; `machine_use()` only if `state.json` needs the serving time it
  doesn't already carry), the board's fixtures and tests (`tests/test_board*.py`,
  `tests/fixtures/board/`), and `tests/test_sdlc.py` or wherever `status`'s Machine line is
  pinned.
- **Downstream:** a person reading the board or `status`; nothing reads these labels as data.
- **Contracts:** the board writes nothing, serves `127.0.0.1` alone, and builds every node with
  `textContent`; state is never said by colour alone; `factory_records.read_reading()` is a pinned
  copy of `factory.py`'s parsing and stays unchanged.

## Constraints

- No new write anywhere, and no command run by the board or `status`.
- The labels keep their words (`mem ok`, `mem pressure`, `mem –`) for a fresh reading, so the
  strip reads as it does today when the reading is current.

## Open questions

- What staleness bound fits: a few minutes, or tied to how often a step takes a reading
  (`SLOT_GRACE_POLL`, `MEMORY_POLL`)?

## Approach

In `machineLine()`, compute the reading's age from `r.at` against `state.json`'s own served-at
time (add it to the state if it isn't there), and append ` · <dur(age)> ago` to the `mem` label
(and to the `cpu` span's text when shown). Add `MACHINE_STALE_SECONDS` (a commented constant,
about 5 minutes unless the bound question says otherwise); past it, give both spans a `stale`
class drawn in the muted text colour, say `mem stale · <age> ago` / `cpu stale · <age> ago`
rather than `ok` or the over colour, and drop the CPU bar. In `sdlc.py`'s `status`, append the
same age to the `■ Machine` line's `cpu` part. Extend `dur()` with days past 48 hours. Tests: the
board's existing Machine-strip tests get a fresh and a stale fixture reading; `status`'s Machine
line gets the age; `dur()` at 59s, 59m, 47h and 49h.
