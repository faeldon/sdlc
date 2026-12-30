- KEPT: docs: C1: docs/CONTRIBUTING.md:213: The line still says the test "holds the set's run under 5 s". The diff removes that assertion and `BUDGET_S`, so the line is now false. The reword the change suggests fits the new test.

## Notes
I read `docs/CONTRIBUTING.md`, the diff and the `static_gate.offenders()` docstring. I ran no tests. The reword matches the new test, which checks that the run passes exactly the tests in `STATIC`.

The `untouched` flag doesn't apply. The diff doesn't edit this line, but the line is stale because of the diff, not pre-existing.
