# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Seen while building

- [x] `plugins/factory/README.md` still picks 53 of 74 test files: its file name, `README.md`, → seed: 2026-12-12-14
  is also the core README's, which many tests name. R1 drops the `factory` folder word as the
  spec asks, but the file-name needle stays. A file name shared across folders could match on
  its path below the top level instead (`factory/README.md`); out of this change's scope.
- [x] A parameter is read as what calls in the same module pass it (round 1), but not across → seed: 2026-12-12-15
  modules: a function in a `tests/` helper taking a path reads nothing for its callers in a test
  file. Rule (e)'s `_starts()` still reads no parameter at all; reading them with `_arguments()`
  would widen it the same way.

- [x] code: [correctness] .sdlc/round-tests.py:618: the kept local-variable fix works only when the passed value, and each value it resolves to, is a bare name. A larger expression is handed to the helper's scope with the caller's locals unresolved, so the folder still reads as scratch. With `def _f(d): d.glob("*.md")`, `lists()` returns False for `skills/ship/SKILL.md` in these cases: `skills = ROOT / "skills"; for d in skills.iterdir(): _f(d)`; `base = ROOT / "skills"; d = base / "ship"; _f(d)`; `base = ROOT / "skills"; _f(base / "ship")`; and `r = ROOT; _f(r / "skills" / "ship")`. The same loop with `d.glob` written inline returns True. This drops a test the diff can affect, against R3, although no test in this repo has the shape today. Fix: for every name a passed expression reads (not only when the expression is that name), resolve the caller's `_assigned()` values or passed parameter, recursively and guarded by `seen`, and make them readable where the callee evaluates the expression (adding to the values, so it only widens). Add the loop-over-a-local case and one local-inside-an-expression case to `WIDE_LISTERS`. → seed: 2026-12-12-16
