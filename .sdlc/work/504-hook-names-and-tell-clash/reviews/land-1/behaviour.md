VERDICT: PASS

The change does what its Approach says. `instruct --hook` now leads a named line with its name, with its words indented beneath. A line with no name prints its words as before, and the rank order is kept. `tell --to direction` no longer refuses when `R<n> (` appears only inside a line's text, and it still refuses a ticked or unticked line that starts with that id, writing nothing.

The spec names no end-to-end path beyond these two behaviours. I ran the two new tests that pin them, and both passed. I did not run the hook command by hand.

One minor point: the narrowed pattern also matches a line that starts with a bare `R<n> (` with no checkbox. That is harmless, because it is still a line start.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round`. I did not run the gate or the whole suite.

## Evidence
```
$ uv run --group dev pytest -q -n 1 tests/test_supervisor.py::test_the_hook_leads_a_named_line_with_its_name tests/test_factory_decisions.py::test_tell_clashes_only_on_an_id_at_a_lines_start
```
