VERDICT: PASS

The end-to-end path is the factory's record append, and it behaves as the intent says. A symlinked record path is refused, and the file the link names is left alone. The link is left in place. Plain and missing record files still append.

## Notes
- **`checks.md`** has one check: `SINCE_RE` and `FENCE_RE` are each bound once, and the strict `SINCE_RE` is the one in force. I expect it to pass.
  - `SINCE_RE` is bound once, at line 7179, with the `\d{4}-…Z` stamp pattern.
  - `FENCE_RE` is bound once, at line 10314.
  - The check's `grep -qF` for `SINCE_RE = re.compile(r"^SINCE: (\d{4}-` should find that line.
  - I did not run the check. I ran `grep` for the same bindings separately.
- **Code reviewed:**
  - `_record_write()` raises `OSError` on a symlink (the `is_symlink()` check). `O_NOFOLLOW` is used only where `os` has it, so Windows still works.
  - It keeps `newline="\n"`.
  - The removed bindings were the dead ones, so no reader's match changes.
- **Gate:** I read `build/round-1.gate.md`. It records `./check.sh` as PASS with exit 0. I did not run the suite again.

## Evidence
```
$ grep -n '^SINCE_RE = \|^FENCE_RE = ' plugins/factory/scripts/factory.py
$ grep -c 'SINCE_RE = re.compile(r"^SINCE: (\\d{4}-' plugins/factory/scripts/factory.py
$ uv run --group dev pytest tests/test_machine.py::test_a_record_append_never_follows_a_symlink -q -p no:cacheprovider
```
