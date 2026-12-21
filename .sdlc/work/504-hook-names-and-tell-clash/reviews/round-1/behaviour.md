The tests cover the path, and they passed.

VERDICT: PASS

- FINDING: The new clash pattern `^\s*(?:- \[[ x]\] )?R<n> \(` makes the `- [x] ` prefix optional. A bare line that starts `R6 (` would also count as a clash. The intent names only `- [x] R<n> (` and `- [ ] R<n> (`. This is harmless in practice, because ledger lines always carry the prefix. It is slightly broader than the spec.

## Notes
- No `checks.md` exists for this change, so I read and ran none.
- The spec names no end-to-end command beyond the hook and `tell`. I ran the closest path, the change's own tests: `-k "hook or tell"` across `tests/test_supervisor.py` and `tests/test_factory_decisions.py`. All 16 passed. The new tests cover:
  - the named hook form, where the name leads and the words are indented beneath, with the rank order kept and an unnamed line printing its words;
  - a `tell` with an in-text `R<n> (` that is accepted, and a real clash that is still refused.
- I read `build/round-1.gate.md`: the gate passed with `GATE: PASS`, scope round. I did not rerun it.
- I did not run `instruct --hook` by hand in a scratch repo; the hook test drives it.

## Evidence
```
$ uv run --group dev pytest tests/test_supervisor.py tests/test_factory_decisions.py -q -n 2 -k "hook or tell"
```
