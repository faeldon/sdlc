VERDICT: PASS

The spec names no command a person would run. I ran the closest path the change's own tests exercise. A `none` finding files nothing, and an ESCALATE whose reasons are all ticked ledger lines reads as ready on the board. Both tests pass.

## Notes

- **No end-to-end command.** The nearest paths are `test_an_escalation_on_answered_lines_is_ready` (board and `status`) and `test_a_none_finding_files_nothing` (`decisions`).
- **Wider selection.** I also ran a wider selection across `tests/test_board.py`, `tests/test_factory_decisions.py`, `tests/test_sdlc.py` and `tests/test_modules.py`, with `-k "ticked or none or finding or escalat"`. It gave 114 passed and 7 skipped.
- **Gate.** The gate record, `build/round-1.gate.md`, is `GATE: PASS` on `./check.sh --round`, and I didn't rerun it.
- **Code read:**
  - `no_finding()` strips non-word characters and case, so `none`, `None.`, `- none` and empty text all file nothing.
  - `reading()` now returns `refs` from `ledger_refs()`, each marked ticked only when the ledger line carries `→ decided:` or autopilot's decided mark.
  - `needs_of()` skips "read the escalation" only when `refs` is non-empty and every ref is ticked, and nothing else is open.
  - An ESCALATE with no reason, or naming a `D<n>` still open or missing, still reads as needing the person.
  - The `approver.md` sentence is in place.
- **checks.md, one check:** "The approver is told a ticked line is no reason to escalate" greps `plugins/factory/agents/approver.md` for the new sentence. I expect it to exit 0, since the sentence is present. I read it rather than ran it, though I did run the same grep once, which exited 0.
- **One gap.** I didn't confirm that `tests/test_modules.py` pins the new `ledger_refs()` copy. The tests I ran in that file passed, and the change adds no test for it there.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_factory_decisions.py tests/test_sdlc.py tests/test_modules.py -k "ticked or none or finding or escalat"
$ uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_factory_decisions.py -k "answered_lines_is_ready or none_finding"
```
