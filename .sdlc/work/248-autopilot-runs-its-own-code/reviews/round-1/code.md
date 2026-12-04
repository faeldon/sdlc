VERDICT: PASS

## Notes

I checked R1 to R9 against the diff. Each has code and a test that fails without it. The gate record `build/round-1.gate.md` is green. I ran no tests myself, since the gate covers the suite.

- NIT: plugins/factory/scripts/autopilot.py:1491: `code_changed()` rehashes every file of both plugins' own directories on every loop iteration. That includes the large `factory.py`, and it happens at each step completion and each park slice. It could compare file mtimes and sizes first, or only hash when a step ends. {robustness S low}
- NIT: plugins/factory/scripts/autopilot.py:`code_digests`: any stray file under an own directory (a `.DS_Store`, an editor swap file) counts as a change to the code and ends the run. Skipping dotfiles that aren't tracked would avoid a false stop. {robustness S low}

What is done well:
- The check sits before the first `starts()` in the loop, so a resumed `--run` on changed code starts nothing, as R5 requires.
- `state.pop("code_changed")` at the start of the loop re-reads the code against the state's digests on each run.
- A state with no `code` returns `[]`, so a run begun before this change is never checked (R6).
- The hold is independent of `guards`: `hold_causes()` reads `own_paths()` separately.
- `own_paths()` returns `[]` for a plugin read from outside the checkout.
- `test_a_run_ends_when_its_code_changes_under_it` also asserts that a resumed run starts nothing.
