VERDICT: PASS

The rework made the kept change. `docs/REFERENCE.md:345-346` now says "and, in the plugin's own repo, a pull that would change code the running process loads, which it leaves to the printed hand command". That is the edit last round asked for, word for word. I found nothing in the rework to raise again.

## Notes
- The gate record `build/round-2.gate.md` shows `Verdict: PASS` for `./check.sh --round --remote` with `Scope: round`. I did not run any tests, since the rework changed only a documentation paragraph.
- Round 1's nit is still true, so I'm raising it again. `tests/test_base_pull.py:193` is the parametrized `LEFT` test. Its last assertion is `out["pull"]["state"] == "left" and out["pull"]["why"]`, which only checks that `why` is non-empty.
- NIT: tests/test_base_pull.py:193: the `LEFT` cases each assert only that `why` is non-empty, not what it says, so a wrong reason would still pass {tests S low}
- No `checks.md` changes were part of this rework.
