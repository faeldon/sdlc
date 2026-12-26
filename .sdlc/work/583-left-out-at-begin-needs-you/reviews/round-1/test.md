VERDICT: PASS

No requirement lacks a test that would fail without it. I read the gate record and the diff and ran no tests myself. The 583 intent has no numbered `R<n>`, so I checked its Outcome and Approach points.

- **Begin records a stop for each change it leaves out.** `tests/test_land.py::test_a_change_left_out_at_begin_records_its_stop` covers it:
  - It seeds an earlier `STEP: recheck` record, as 555 had. It then asserts the stop reads `after == "begin"`, not the old step, and that the problem carries the reason, `/sdlc:ship 001` and `/sdlc-factory:land 001`.
  - It asserts one `ejections.jsonl` row with cause `refusal` and the train's `began`. Reverting `_record_left_out` fails it.
  - It also asserts a begin that refuses outright records nothing.
  - It uses `fresh_branch` returning `refused`, which the intent says 580 keeps.
- **The need's wording.** `tests/test_sdlc.py::test_a_stop_at_begin_names_its_way_on` covers it:
  - It runs at `test` and `shipped`, with the loop idle and not idle. It checks commas become `;`, that an empty problems list falls back to `landing stopped at begin`, and that other stops keep their words.
- **Needs you on `status` and the board, and the need going away.** `tests/test_board.py::test_a_change_left_out_at_begin_needs_you` covers it:
  - It runs at `test` and `shipped` while the run lock is held, so the loop is running. It checks the board column, the `status` placement and the `needs you:` line.
  - It then records a `stack` step and asserts the card returns to the landing column with no needs.
- **The Landing pointer.** The intent says a stop at begin should drop `rebase and ship again`. `_close_line` (`scripts/sdlc.py`) already skips that mark whenever `rec["needs"]` is non-empty. The new stop adds a need, so the mark is dropped. The board test covers the need but nothing asserts the pointer text directly.
- **Open question: does a rerun replace the stop?** `_record_land` rewrites the record, so it does. No test covers a second begin, but the behaviour follows from the shared writer.

The tests can fail. None rests on a mock of the code under test. The only monkeypatch is `fresh_branch`, which is the real boundary to git.

The gate record `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round --remote`, `Scope: round`, exit 0.

No `checks.md` exists, so there are no acceptance checks to judge.

## Notes
- NIT: tests/test_land.py:5297: no test runs begin twice to show the second reason replaces the first, as the intent's open question recommends {tests S low}
- NIT: scripts/sdlc.py:15968: no test asserts that the Landing pointer for a shipped change with a begin stop omits `rebase and ship again` {tests S low}

Well covered: the stale-`recheck` case, the refused-begin case, and the status and board placement with the loop running.

I ran no test command. The gate's count is in its record.
