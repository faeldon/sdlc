VERDICT: PASS

## Notes

- Correctness: `_record_write` now refuses a symlink before opening, and also opens with `O_NOFOLLOW` where `os` has it. This closes the window where a link is swapped in after the check. A dangling link also counts as a symlink, so it is refused too. The `OSError` is the one every caller already drops. `newline="\n"` is kept, and `O_BINARY` is added for Windows.
- Regexes: a grep of `^SINCE_RE`/`^FENCE_RE` in `factory.py` finds one binding of each (lines 7179 and 10314). These are the bindings that were in force before, so no reader's match changes. The `checks.md` check covers this. Only re-adding a binding could fail it, so I didn't ask for a suite test. I didn't run it.
- The new test covers a symlinked path pointing outside the tree, and shows the target is unchanged and the link left alone. It also covers an ordinary append and an append to a missing path with a missing folder. It skips where symlinks can't be made.
- NIT: plugins/factory/scripts/factory.py:2158: the reworded comment above `APPROVES_RE` still says `factory_records.py` copies "the first and the last", but the first (`SINCE_RE`) is no longer bound there. It should name which regexes are copied. {docs S low}
- I ran no tests. I read `build/round-1.gate.md`, which records a green `./check.sh`.
