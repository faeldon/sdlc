VERDICT: PASS

No doc is made false by this change. The diff only touches the regex patterns in ten grader files under `evals/` and adds tests in `tests/test_evals.py`. `docs/CONTRIBUTING.md` (lines 483–490) says how graders are written: they check outcomes rather than tools, and a file is graded on the file itself. None of that changed. No doc names the old `set up` pattern or says how a grader matches a path.

## Notes
- The new tests are self-describing, so I found nothing in CONTRIBUTING.md that needs a pointer to them.
- Done well: the change stays inside the cases and their offline tests, and the intent says why it doesn't add a "never mark a path" rule to the skills.
- Read: `intent.md`, the full diff stat, the `evals/setup` diff, AGENTS.md, and the grader and case passages of CONTRIBUTING.md and REFERENCE.md. I did not read the other nine grader diffs or the `tests/test_evals.py` additions, because they can't make a doc false.
