# 481 — Plan

> Written after reading `plugins/factory/scripts/evidence.py`, the slot functions in
> `plugins/factory/scripts/factory.py`, their copies in `scripts/factory_records.py`, and
> `scripts/sdlc.py`'s hand gate. Tier 1 with a plan because the Approach reaches across many files.

## Files to change

- `plugins/factory/scripts/evidence.py`
  - `_split()` and `_still_open()`: a third quote state, `$'` (ANSI-C), opened by an unquoted
    `$'`, in which `\` escapes the next character and `'` alone closes it, the same rule
    `_quoted_words()` applies (477). Substitutions, `#`, `(`/`)` and separators inside it are
    literal, as inside `'…'`.
  - A new `_lines(text)`: lines broken at `\n`, `\r\n` and `\r` only, a break that ends the text
    opening no line (as `splitlines()`). `\r` stays a break because every reader of the record
    and of a reply reads it through `read_text()`, whose universal newlines turn a lone `\r` into
    `\n` (and `vouched()` hashes that read), so a `\r` kept inside a line would read back changed.
    For a key `\r` is ASCII whitespace either way, so a citation matches alike.
  - `_lines()` replaces `splitlines()` where a call's text is written into or read out of the
    record (`_indented()`, `read_evidence_record()`, `record_runs()`, the `## Run` count in
    `write_evidence_record()`), and where a reply's citations are read (`cited_commands()`), so a
    raw U+2028 in a citation stays in its line too. As built, the output's tail is cut by
    `_lines()` too (and `evidence_problems()`' printed lines read by it), so a call's output reads
    back as it was printed.
  - With no U+2028, U+2029, U+0085, U+001C–U+001E, `\v` or `\f` in the text, `_lines()` is
    `splitlines()`, so every record written before reads, and is written, byte for byte as today.
- `plugins/factory/scripts/factory.py`: `step_weight()`, `gate_turns()`, `slot_range()`,
  `slot_pick()`, `take_plan()`, `_use_text()`, `_take_place()` and `machine_slots()` lose the
  `gate_jobs` argument; `machine_of(slots)` loses its parameter and the dict's key; the comments
  that said "one, since no config sets it" say the one turn plainly. `REMOVED_KEYS`' `gate_jobs`
  entry stays (it warns of a host's stale line).
- `scripts/factory_records.py`: the same signatures in its pinned copies.
- `scripts/sdlc.py`: `_machine_at()` returns no `gate_jobs`; the hand gate's two calls lose it.
  `FACTORY_KEYS`' `gate_jobs` entry stays (setup's drift of a host's stale line).
- Tests: every call passing a turn count or reading the key, in `tests/test_machine.py`,
  `test_hand_gate.py`, `test_gate_queue.py`, `test_factory_gate.py`, `test_factory_park.py`,
  `test_factory_ui.py`, `test_factory_loop.py`, `test_board.py`, `test_unrun.py` and
  `test_modules.py`.

## Work order

1. **ANSI-C quoting in the splitter.** Red: `_split("echo $'it\\'s' && true")` gives two parts and
   `_still_open("echo $'it\\'s'")` is False; a `$'…'` holding `(`, `` ` ``, `#` or `;` is one
   word. Green: the quote state in both scanners.
2. **Record lines broken at `\n` alone.** Red: a call holding U+2028 (and U+0085, U+001C, `\v`)
   round-trips through `evidence_run_text()`/`read_evidence_record()` unchanged, and a citation
   of `$'\u2028'` matches a recorded call holding the character, through `evidence_problems()`.
   A record with none of them is byte for byte what `splitlines()` writes. Green: `_lines()`.
3. **No `gate_jobs`.** Red: a test that `inspect.signature` of each slot function, in both
   scripts, has no `gate_jobs`, and `machine_of(12)` / `_machine_at()` hold no key. Green: drop the
   parameter everywhere, then rewrite each test that passed a turn count to the one-turn pool
   (`test_gate_jobs_gates_fit_and_one_more_waits` and
   `test_gate_jobs_still_bounds_the_gates_at_once` keep their one-turn cases; `HAND_TWO` becomes a
   two-slot one-turn pool).

## Tests

- Slice 1: `test_an_ansi_c_word_splits_where_the_shell_does` (Outcome 1).
- Slice 2: `test_a_line_break_inside_a_call_stays_in_its_line`,
  `test_a_citation_of_a_line_separator_matches_its_call` (Outcome 2, 3; and an existing fixture's
  bytes unchanged).
- Slice 3: `test_no_slot_function_takes_gate_jobs` (Outcome 5); the rewritten machine tests prove
  the weights and turns are those of today's one-turn pool; `tests/test_modules.py`'s pins hold.
  As built: `test_gate_jobs_gates_fit_and_one_more_waits` is `test_one_gate_fits_and_one_more_waits`,
  `test_gate_jobs_still_bounds_the_gates_at_once` is `test_one_turn_bounds_the_gates_at_once`;
  `test_a_gate_on_its_fixed_weight_still_waits_for_a_turn` (which ran three turns) holds the one
  turn by hand with nine slots free; the three two-slot tests that leaned on a second turn
  (`HAND_TWO`'s, and `test_an_uncontested_gate_starts_as_before` and the grace test in
  `tests/test_gate_queue.py`) hold the slot past the turn, or put an agent's ticket ahead, and
  take the turn.

## Rollback

`git revert` undoes all of it. A record written after this change holding one of the named
characters inside a call reads under the old code as it would have been read had it been written
then (split there), so nothing is stranded.
