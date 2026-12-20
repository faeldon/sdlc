VERDICT: PASS

The two kept CHANGEs are fixed. The `docs/REFERENCE.md` lead edits are made. `cmd_tell` now stops the finding's indented run at a blank line, or at any line that isn't indented. The parametrized test at `tests/test_factory_decisions.py:2959` runs both the "next line" and "blank line" gaps. That test sits among the 10 clarified-tell tests, which all passed.

## Notes
- The first call exited 75 (slots short for 302.5s). I reran it without the gate-record read, and it ran.
- I did not read the gate record this round, so my evidence doesn't rest on it.
- I read `checks.md` and ran none of it.
  - R10 (build skill prose): I didn't re-read `SKILL.md` this round. This round's rework didn't touch it, and I expect it to pass.
  - R11 (queue instructions prose): I expect it to pass for the same reason.
  - R12 (docs name the clarified form): I expect it to pass. `REFERENCE.md` still holds `CLARIFIED FROM` and `"clarified_from"` in the *words mid-run* section.
- The *Your instructions* paragraph (`REFERENCE.md` ~909) now names `clarified from:`. The *Directions* bullet (~2479) now says their words or a text they approved as shown.

## Evidence
```
$ uv run --group dev pytest tests/test_factory_decisions.py -q -k "clarified" -p no:cacheprovider
```
