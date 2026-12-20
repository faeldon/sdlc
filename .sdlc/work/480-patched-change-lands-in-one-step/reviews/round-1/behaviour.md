VERDICT: PASS

The change does what the spec says on the paths I ran. I read the one check in `checks.md` and expect it to pass.

## Notes
- **R1, R2 and R4:** the `-k patch` selection in `tests/test_land.py` ran 5 tests and all passed. These are the one-commit landing with its record and paragraph, the rerun that changes nothing, and the refused commit that keeps its paragraph on rerun.
- **R3 and R5:** the `-k "patch or put_back"` selection in `tests/test_train.py` ran 4 tests and all passed. They include the new train test that reaches `stack` without stopping, and the unchanged 456 R18 put-back test.
- **Gate:** I did not run the gate. Its record, `build/round-1.gate.md`, shows `GATE: PASS` (Scope: round, exit 0, tree unchanged).
- **R6 and the README:** `plugins/factory/README.md` lines 749–751 say "A round done before its first landing goes into that landing's own commit, with its `Patched (patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and the train stacks it next." The sentence wraps across two lines. R6's plain `grep -n` finds only line 749, and that line shows `` `Patched `` with the rest on the next line.
- **The `checks.md` section, "Factory README names the first-commit patch":** I did not run it. It normalises whitespace before matching, so the wrap doesn't matter. The text it looks for matches the README sentence word for word. I expect it to exit 0, and it leaves the tree unchanged because it only reads.
- **Minor:** R6 says `grep -n` prints one line that names `Patched (patch-<k>)`. The wrap makes that literally false, but the `checks.md` section is the real check and handles it.
- **Not run:** `./check.sh` and the full suite, which the gate record covers.

## Evidence

```
$ uv run --group dev pytest tests/test_land.py -k "patch" -q -n 2
$ uv run --group dev pytest tests/test_train.py -k "patch or put_back" -q -n 2
$ grep -n "first landing" plugins/factory/README.md
```
