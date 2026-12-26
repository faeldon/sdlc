VERDICT: PASS

The board's next step for a begin stop now matches the spec, and every other stop keeps its old words.

- FINDING: The builder's D1 (a default, not yet answered) starts the next step with `the landing stopped at begin:` instead of the Approach's `the train left it out at begin:`. The card now opens the way its need does, but it isn't the Approach's literal words. If the person wants the Approach's prefix, that's a small edit.
- FINDING: `needs_of()` swaps commas for semicolons in the problem, because `status` joins needs with commas. The board's next step doesn't. It quotes the problem as recorded, so the card and the need differ in punctuation but not in wording. The intent's open question only asks that they agree in substance.

## Notes
- The spec names no end-to-end command. I ran the closest path, the board card's next step, through the change's own test.
- `checks.md` doesn't exist, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` is `GATE: PASS` for attempt 1 (round scope). I didn't rerun it.

## Evidence
I read `intent.md`, `decisions.md`, the gate record and the diff of `scripts/board.py`, `tests/test_board.py` and `docs/REFERENCE.md`. In `next_action()`, the `landing.get("kind") == "land" and landing.get("stopped")` branch now checks `after == run_records.BEGIN_AFTER`. When it matches, it returns `the landing stopped at begin: <first problem>`. It adds `, then /sdlc-factory:land NNN` unless the problem already names the landing. With no problem recorded, it says `the train left it out: bring it up to date with /sdlc:ship NNN from its worktree, or sdlc.py resolve`. Other stops still return the `fix what it names, then … by hand` words.

I ran `pytest tests/test_board.py -k "left_out_at_begin or stopped_landing"`, and all 11 tests passed. The new test `test_a_change_left_out_at_begin_names_its_own_way_on` covers four cases. Each runs at both `test` and `shipped` stages.
- A begin stop has no `by hand` in its next step.
- A begin stop with no problem recorded gets the fallback words.
- A begin stop whose problem names no landing gets the landing appended.
- A stop at `gate` still ends in ` by hand`.

I also read `needs_of()` in `sdlc.py`. It words the same begin stop from `problems[0]` and `BEGIN_AFTER`, so the card and the need now take their reason from the same record.
