VERDICT: CHANGES

- CHANGE: [correctness] .sdlc/round-tests.py:618: the kept local-variable fix works only when the passed value, and each value it resolves to, is a bare name. A larger expression is handed to the helper's scope with the caller's locals unresolved, so the folder still reads as scratch. With `def _f(d): d.glob("*.md")`, `lists()` returns False for `skills/ship/SKILL.md` in these cases: `skills = ROOT / "skills"; for d in skills.iterdir(): _f(d)`; `base = ROOT / "skills"; d = base / "ship"; _f(d)`; `base = ROOT / "skills"; _f(base / "ship")`; and `r = ROOT; _f(r / "skills" / "ship")`. The same loop with `d.glob` written inline returns True. This drops a test the diff can affect, against R3, although no test in this repo has the shape today. Fix: for every name a passed expression reads (not only when the expression is that name), resolve the caller's `_assigned()` values or passed parameter, recursively and guarded by `seen`, and make them readable where the callee evaluates the expression (adding to the values, so it only widens). Add the loop-over-a-local case and one local-inside-an-expression case to `WIDE_LISTERS`.

## Notes

The rework covers the three shapes the kept finding named: a plain local, a loop over an inline listing, and an alias. Each has a test, and `test_list_sorted.py` now covers `sorted(...)`. The new cases list `skills` rather than `skills/ship`, so the folder-name match can't make them pass without the fix.

The four round-2 nits are still true:

- NIT: tests/test_round_tests.py:915: `PROSE_CAP` is compared after removing this test file, so the pinned figure is one below what the selector really picks; say so in D1 or count it {tests S low}
- NIT: .sdlc/round-tests.py:627: `os.path.join(ROOT, "docs")` reads as a scratch folder, so `os.listdir` on it lists nothing; handle `os.path.join` like `joinpath` {robustness S low}
- NIT: .sdlc/round-tests.py:844: `reads_source()` counts `open(path)` but not `path.open()`, so a test reading a script that way is not a source reader; I saw no such test today {robustness S low}
- NIT: .sdlc/round-tests.py:1016: `lists()` re-parses every test file for every changed path; `select()` took 5.0s for one doc path and 17.9s for six, so parse each test once and reuse it {refactor S low}

On the first nit, the test comment and `plan.md` now say this file isn't counted, but D1 and D2 still don't. The timings in the last nit are round 2's. This run measured 9.0s for one doc path and 33.4s for six, on a machine of unknown load.

**What I ran:**
- `uv run --quiet --group dev pytest -q -n auto tests/test_round_tests.py`: 69 passed.
- One-off in-memory probes of `lists()`, `reads_source()`, `_arguments()` and `select()`, writing no files.

I did not run the gate. Its record, `build/round-3.gate.md`, is marked `Scope: round`.
