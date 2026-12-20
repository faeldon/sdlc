VERDICT: PASS

I made no `- CHANGE:` findings. All three changes kept last round are fixed.

## Notes

- **`factory.py` `cmd_tell` (was :8867):** The rework fixed the blank-line bug. The loop now stops at the first line whose first character isn't a space or tab (`lines[end][:1] in (" ", "\t")`). A `"\n"` line therefore ends the run, and `  - CLARIFIED FROM:` stays under its own finding. `test_factory_decisions.py:2959` now covers both a next-line and a blank-line gap. I only read the code and the test and ran neither.
- **`docs/REFERENCE.md:909`:** The *Your instructions* paragraph now lists "a clarified line's `clarified from:` words" before the how-to-check words.
- **`docs/REFERENCE.md:2479`:** The *Directions* bullet now says the line holds "their words or, with `--clarified` (below), a text they approved as shown."
- **Screenshots:** I read `index-390x844.png`. It is the board's phone-width view, and it renders cleanly. I did not read the 1280 shot, and this change doesn't touch the board page's layout. I judged the new `clarified from:` text from the code and docs only, because there is no rendered view of it.
- **States:** The refusals in `cmd_tell` give plain reasons, such as an empty words file, a multi-line file, or a `tell-from.md` that doesn't match `--clarified`. Each one says what to fix, so the person isn't left with a raw error.
- **Strength:** The person's own words are kept verbatim under the clarified text, and the person approves the wording as shown. The write is one person's-write row, and the refusals say how to correct the input.
