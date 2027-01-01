VERDICT: PASS

Both changes kept last round were made, and the gate is green.

- The REFERENCE.md paragraph on what `train --begin` refuses now says that `train --begin --by person` refuses each change the last recorded question didn't ask about, or every change when no record reads. It also says nothing is moved and that a part of the batch still begins.
- The factory README now has the new sentence after "the yes approves them whole." The "difference" reference reads correctly again.

The gate record for this round is `build/round-2.gate.md`. It reads `GATE: PASS`, scope round, exit 0, and the plugin validation passed. I ran nothing myself. I did not map every requirement to a test this round, since the rework changed only docs.

## Notes
- NIT: docs/REFERENCE.md:645: the line "batch still begins, as `leave one out` leaves. It never falls back to proposing: …" is over-long, so the paragraph wraps unevenly. Break it after "leaves." {docs S low}
- NIT: tests/test_train.py:491: a misshapen record still uses only `{"batch": "all"}`. Add a case where `batch` is a list of non-strings, such as `[1, null]`, so `names_change` meets a non-string. Raised again from round 1. {tests S low}
