VERDICT: PASS

## Notes
- The spec names no end-to-end command. The change is internal to `evidence.py`, so the closest path is the tests that cover the module.
- Check `_wrong() takes (text, run) …`: I expect it to pass.
  - `def _wrong(text: str, run: Run) -> str | None:` is at line 1300.
  - `wrong := _wrong(part or command, run):` is at line 1383.
  - No `_wrong(` line mentions `role`.
- Check `The evidence note says whose replies are checked …`: I expect it to pass. Joined, the concatenated string literals contain the exact required sentence. The note still ends with "Never edited: `land` refuses a record it didn't write."
- No test pins the note's words. `EVIDENCE_NOTE` appears in the tests only in `tests/test_modules.py`, where it is a name in a list, and its name is unchanged.

## Evidence
- I read the diff from `ad4f1fea…` to HEAD for `plugins` and `tests`. The only code change is in `plugins/factory/scripts/evidence.py`: the `EVIDENCE_NOTE` rewording, and `_wrong()` dropping `role` from its signature, docstring and its one caller in `_judged()`.
- `.sdlc/work/578-evidence-note-and-unused-role/build/land-2.gate.md` is the gate's record for this round. It reads `GATE: PASS`: `./check.sh --remote` exited 0, attempt 1.
- I ran `SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests -k "evidence_note or EVIDENCE_NOTE or modules"`. It ran 203 tests, all passed, and exited 0, including `tests/test_modules.py`.
- I did not run `checks.md`; I read both checks against the code, as above.
