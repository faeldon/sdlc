I built both halves of 481, test first, and the repo's full gate passed through `factory.py check 481`: ruff clean, 7314 passed and 69 skipped, and both plugins validate. The work is uncommitted. This time I ran the two queue tests on their own, unpiped, and also ran the hand gate tests I rewrote by name.

**Slice 1: `$'…'` splits where the shell does.** `_split()` and `_still_open()` now have a third kind of quote, opened by an unquoted `$'`. Inside it a `\` escapes the next character and a lone `'` closes it, the same rule `_quoted_words()` uses (477). So `echo $'it\'s' && true` splits into its two commands and reads as closed. `$'` inside `"…"` or after a `\` opens nothing. The new test `test_an_ansi_c_word_splits_where_the_shell_does` failed before the fix, as expected.

**Slice 2: the evidence record keeps a call on the lines the shell sees.** A new `_lines()` breaks only at `\n`, `\r\n` and `\r`. It replaces `splitlines()` where calls are written to and read from the record, and in `cited_commands()`. On any text without the extra characters it gives exactly what `splitlines()` gives, so existing records are unchanged; the test checks this on both evidence fixtures.

Two places where I went past the Approach:
- **`\r` is still a line break.** Every reader opens the record and the reply in text mode, which turns a lone `\r` into `\n`, and `vouched()` hashes that converted text. A `\r` kept inside a line would read back changed and could fail the vouch check. A citation still matches, because a citation key treats `\r` as plain whitespace either way.
- **Output and the reply's citations use `_lines()` too.** The output tail is cut with it, and the reply's `## Evidence` is read with it. Otherwise a citation containing a raw U+2028 would still be cut in two.

The new tests `test_a_line_break_inside_a_call_stays_in_its_line` and `test_a_citation_of_a_line_separator_matches_its_call` failed before the fix: the command came back with `\n` where the character was, and the citation was "never run".

**Slice 3: `gate_jobs` is gone from the slot functions.**
- **Code:** the parameter is gone from `step_weight`, `gate_turns`, `slot_range`, `slot_pick`, `take_plan`, `_use_text`, `_take_place` and `machine_of` in `factory.py`, and from the copies in `factory_records.py`. Neither `machine` dict (the factory's or the hand gate's in `sdlc.py`) has the key now. The two lists that warn about a host's stale `gate_jobs` line (`REMOVED_KEYS`, `FACTORY_KEYS`) are unchanged. `test_no_slot_function_takes_gate_jobs` failed before the change.
- **Tests:** I rewrote the ones that passed a turn count to the one-turn pool, keeping what each proved:
  - `test_one_gate_fits_and_one_more_waits` and `test_one_turn_bounds_the_gates_at_once` replace the two `gate_jobs` tests.
  - `test_a_gate_on_its_fixed_weight_still_waits_for_a_turn` ran three turns. It now locks slot 0 (the one turn) itself with nine slots free.
  - `HAND_TWO`, `test_an_uncontested_gate_starts_as_before` and the grace test needed a second turn. Under one turn they hung until the slot wait ran out, which stalled my first test run. Now they hold the slot past the turn, or put an agent's ticket ahead, and take the turn.

**plan.md** is written, and updated for what departed from it: the output tail and the test rewrites. Nothing was left in `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "ansi_c_word_splits or line_break_inside or line_separator or ansi_c or round_trips"
$ uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "no_slot_function_takes_gate_jobs or one_gate_fits or one_turn_bounds or fixed_weight_still_waits or weight_copies or step_weights"
$ uv run --group dev pytest -q -p no:xdist tests/test_gate_queue.py -k "uncontested or grace_keeps"
$ uv run --group dev pytest -q -p no:xdist tests/test_hand_gate.py -k "grace or machine_copies or reads_the_machine"
$ uv run --group dev ruff format --check . && uv run --group dev ruff check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 481
```
