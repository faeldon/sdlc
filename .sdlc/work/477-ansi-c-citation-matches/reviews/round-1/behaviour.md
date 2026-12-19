VERDICT: PASS

The change does what the intent says. A `$'\u00a0'` citation now matches a call recorded with the NBSP character, and the reverse. A near miss still fails, and a refusal shows each non-ASCII space as its escape. I ran `_command_key()` directly on pairs of commands and ran the evidence record's tests. The intent names no CLI path, so the closest path is the evidence check's own tests.

## Notes
- There is no `checks.md` in the change folder, so there were no checks to read.
- The gate record for round 1 (`build/round-1.gate.md`) is green, with `Scope: round`.
- `_command_key()` gave these results on the pairs I tried:
  - `$'\u00a0'` and `$'<NBSP>'` key the same.
  - `$'\u00a0'` and `$'\u00a1'` stay different.
  - NBSP inside `"…"` keys equal across both sides.
  - An unclosed `$'x` keys as before.
  - `a  b` and `a b` still collapse to the same key.
  - `'<NBSP>'` and `'\u00a0'` stay different, since the second is not a `$'…'` word.
- The intent says the tests go in `tests/test_evidence.py`. The change put them in `tests/test_evidence_record.py`, whose 95 tests pass.
- `$'\u00a0'` and a plain quoted `'<NBSP>'` key differently. The intent only asks for `$'…'` words to be decoded, so I did not count this as a failure.

## Evidence
```
$ python3 -I /tmp/e477.py
$ uv run --group dev pytest tests/test_evidence_record.py -q -n 2
```
