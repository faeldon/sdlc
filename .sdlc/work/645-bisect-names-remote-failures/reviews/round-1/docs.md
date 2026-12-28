VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:159: the edited paragraph's line runs past the 100-column wrap the surrounding text keeps; re-wrap it. {docs S low}
- NIT: docs/CONTRIBUTING.md:158: "from a remote gate, the remote's own failures block, whole, with `FAILED` lines alone" is dense. Say it as "a remote gate's failures block, uncut, with only `FAILED` lines (no `ERROR`, lint or format line)". {docs S low}

Done well: the `check.sh` header comment and the CONTRIBUTING paragraph both say that a remote block cut short falls back to the whole suite. The paragraph at CONTRIBUTING.md:217 still holds, since `--failed --remote` asks `failed_gate.py` first. Nothing in README, REFERENCE or AGENTS names `named()`'s rules, so none of them goes false.

Read: the diff of `check.sh`, `CONTRIBUTING.md` and `remote_gate.py`, `intent.md`, and the grep hits for `--failed` in the four named docs. I didn't read the `failed_gate.py` or test diffs, so I haven't confirmed the code matches what the docs now say.
