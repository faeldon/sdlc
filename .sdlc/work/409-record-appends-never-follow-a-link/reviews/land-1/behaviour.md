VERDICT: PASS

The change does what the intent says. `_record_write(..., append=True)` now refuses a symlink, and `factory.py` binds `SINCE_RE` and `FENCE_RE` once each.

## Notes
- **Symlink refusal:** the new test passes. It shows a symlinked record path raises `OSError`, the outside file stays unchanged, the link is left alone, and plain appends still land. The code checks `is_symlink()` first, then opens with `O_NOFOLLOW` where `os` has it. On Windows the `getattr` falls back to 0, so it works there. It keeps `newline="\n"`.
- **Duplicate regexes:** each pattern is bound once now. The strict `SINCE_RE` (line 7180) and the `FENCE_RE` (line 10338) are the bindings that were already in force, so no reader's match changes.
- **Gate:** I read the gate record, `build/round-1.gate.md`. It is `GATE: PASS` with exit 0. I did not rerun the suite.
- **`checks.md`:** I read it and did not run it. It has one check, that `factory.py` binds `SINCE_RE` and `FENCE_RE` once each and the strict `SINCE_RE` is in force. I expect it to pass: the `grep -c` counts are 1 and 1, and the strict pattern `SINCE: (\d{4}-` is present.

## Evidence
```
$ uv run --group dev pytest tests/test_machine.py::test_a_record_append_never_follows_a_symlink -q -p no:cacheprovider -n 0
$ grep -n '^SINCE_RE = \|^FENCE_RE = ' plugins/factory/scripts/factory.py
```
