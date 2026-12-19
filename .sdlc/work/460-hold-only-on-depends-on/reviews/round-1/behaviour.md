VERDICT: PASS

I found no failures. `tests/test_holding.py` passes in full (83 tests), including the rewritten and new tests that pin 460's rule.

## Notes

- **End-to-end path.** The spec's path is `start` → `held_question()` → `release_state()`, which only the holding tests exercise. I ran `tests/test_holding.py` and not the whole suite. Those tests cover R1–R9:
  - A same-code `edits` overlap gets `hold: false`, its `touched` list is kept, and `yes` comes first.
  - A `depends_on` wait still holds.
  - An unread path still holds.
  - A released hold's yes survives a new `edits` wait and is voided by a new `depends_on` wait.
  - `SEEN:` and the `runs/held.md` record keep their shape.
- **Gate.** The gate record, `build/round-1.gate.md`, shows `Scope: round`, `Verdict: PASS`, `Exit: 0`. I did not rerun the gate.
- **checks.md, "The hold rule where it is read".** I did not run it. I expect it to pass, because each of its five phrases is on a single line in the files it names. I confirmed that with a search of my own, not the check's `grep` calls:
  - `holding.py:547` has "true for `depends_on` alone".
  - `SKILL.md` lines 218 and 580 have "only for a `depends_on:` wait", and line 228 has "a new overlap stops nothing".
  - `README.md` line 52 has "only for a `depends_on:` wait", and lines 72 and 972 have "a new overlap stops nothing".
- **Not run.** I did not run the README or SKILL docs pins separately. The docs-pin tests that named `holding.py` ran in the suite above.

## Evidence

```
$ uv run --group dev pytest tests/test_holding.py -q -n 2
$ grep -n 'depends_on. alone\|only for a .depends_on:. wait\|a new overlap stops nothing' plugins/factory/scripts/holding.py plugins/factory/skills/build/SKILL.md plugins/factory/README.md
```
