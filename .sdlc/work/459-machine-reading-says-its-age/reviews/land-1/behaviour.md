VERDICT: CHANGES

- CHANGE: scripts/board.html:736: `dur()` still has no unit above hours, so a long wait still reads `751h 12m`. The intent's Outcome says it gives days past 48 hours (`31d 7h`), and the Approach says to test it at 59s, 59m, 47h and 49h. The diff doesn't touch `dur()`, and no test covers it. The new `· <dur(age)> ago` text also depends on it: a reading 3 days old would print `72h 0m ago`.

## Notes

I couldn't run the board in a browser. I read the diff for the rest of the path and found it consistent with the intent:
- `machineLine()` gets the age from `st.at`. `board.py` line 172 puts `at` in the state as seconds, so the units match.
- Past 300s, both words read `stale` with the muted `stale` class, and the CPU bar is left out.
- `status`'s `■ Machine` line appends `· <age> ago` after the `cpu` figure, using `_ago`.
- The gate record `build/round-1.gate.md` is PASS, but it doesn't cover the missing `dur()` change.

The change has no `checks.md`, so there was nothing to read or expect from it.

## Evidence

```
$ git diff a36a09a67b7fa3e5f0f495d9adb7035bfde492e4...HEAD -- scripts docs plugins
$ grep -n "st\.at\|function dur" -A8 scripts/board.html
$ git diff a36a09a67b7fa3e5f0f495d9adb7035bfde492e4...HEAD -- tests
```
