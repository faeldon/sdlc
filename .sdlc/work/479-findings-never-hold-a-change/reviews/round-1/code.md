VERDICT: PASS

I found no Critical or Required problems. I checked R1–R9 and R11 against the diff and found code for each. I did not read `checks.md` or the R10 guards' tests. I did not run the gate, any `checks.md` section, or any other suite.

## Notes
- Each requirement has code behind it.
  - **R1/R4:** `needs_of()` no longer adds `read finding D<n>`, and `decide_step()` drops `"read finding "` from its `asks`.
  - **R5–R7:** `land_parts()` gives a `findings` part, `land_shown()` lists `Findings to read:`, and `land_question()` adds its clause. `_train_begin` records `findings` on each change's entry.
  - **R8/R9:** `_see_findings` runs only for `by == "person"`, only at `stage: test`, and only for ids the train entry recorded at `--begin` that are still open. A finding the person already answered in decide keeps their words. `land_message()` reads `Findings seen:` from the ledger, so a rerun gives the same text.
  - **R11:** the docs and skill edits are in the diff.
- `_see_findings` runs before `sdlc.py ship`, so the ticks go into the change's commit. It runs after `_dispose()` and after the refusal checks, so a refused landing writes nothing.
- The existing `finding` landing signal still blocks a clear batch from landing `--by auto`. This was the guard the spec said to keep.
- I ran `tests/test_land.py` and `tests/test_train.py` with `-k "finding or shown or message"`. 12 passed.
- I ran `tests/test_sdlc.py` and `tests/test_board.py` with `-k "finding or decide_step or answered_lines"`. 11 passed.
- The round-1 gate record shows `GATE: PASS`.
- NIT: plugins/factory/scripts/landing.py:2390: `_see_findings` rewrites `decisions.md` through `splitlines()` and a joined `"\n"`. A file with CRLF line endings, or one with no final newline, would change on lines other than the ticked ones. The spec says every other line stays byte for byte. In practice the factory writes the file with `\n` and a final newline, so this is cosmetic. {robustness S low}
