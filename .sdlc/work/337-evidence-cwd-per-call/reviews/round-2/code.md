VERDICT: PASS

## Notes

All the changes kept from round 1 were made, in both files and in `checks.md`:

- **Echoed exit:** `_home_calls()` no longer treats a call with an echoed exit as failed. The new case expects `CITED_NEVER_RAN`, and the docstring says why.
- **PowerShell paths:** `_inside()` now rejects backslashes, and `:` outside the `own/` prefix. The six new shapes are in `test_a_failed_call_s_move_away_still_leaves`.
- **`_ran_in()` coverage:** both cases are there, one running the command only as part of a chain and one running it bare against a `cd` home citation. Each asserts it is not named copied.
- **Call with no exit:** the background call followed by a bare command is covered.
- **R11:** `checks.md` checks each file separately, with lines joined and spaces squeezed first.

- NIT: tests/test_evidence_record.py:1616: R9 asks that a red citation's problem survive the copied rename, but the test uses only the `behaviour` role, where a red run is never a problem; add a copied builder reask with a red citation {tests S low}
- NIT: plugins/factory/scripts/evidence.py:50: open default D3 assumes the docstring says the evidence for "a failed call moves nothing" is Bash records only, and it doesn't yet; add that to *A move inside the checkout* {docs S low}

**Done well:** both fixes err towards refusing a citation. Where `_inside()` or the exit can't be trusted, the session is read as having moved, as before this change.

**What I ran:** `uv run --group dev pytest -q tests/test_evidence_record.py -k "failed_call or copied or 327 or replaced or only_when"` gave 7 passed. I read the round 2 gate record: PASS, with `Scope: round` (`./round-check.sh`). I did not run the gate or the whole suite.
