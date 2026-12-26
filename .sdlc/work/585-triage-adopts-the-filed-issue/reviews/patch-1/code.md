VERDICT: PASS

I read the diff and the builder's report. I ran no tests, so the report's test results are the builder's, not checked by me.

## Notes
- D5 is covered. `record_filed_issue()` now also records the issue when `closes` says `filed_unread` with `NOT_OPEN_UNREAD`. `test_an_own_issue_closed_before_start_keeps_its_signal` pins the constant to core's wording by calling `_closes_report` itself. It also deletes the intent's `idea:` line and still expects the `issue` signal.
- D6 is covered. `view()` takes `adopted` and `adopting()` reads the `adopt:<id>:<N>` keys. The new test covers the fallback with no key, the `problems()` line, and the end-to-end plan that sends a new seed's entry to another issue. All twelve `view()` callers with a root pass `adopting(...)`.
- Recording more issues in the ledger errs toward the `issue` signal, which matches the `_closes_report` docstring ("It errs towards the factory's `issue` signal").
- The README and REFERENCE edits match the new behaviour.
- NIT: scripts/register_github.py:433: `adopting()` returns every `adopt:` key ever recorded. An entry later retired while its issue stays open would keep showing the "entry isn't posted yet" problem. I didn't check whether `give_back` or a retire clears the key. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:5843: the closed check is a substring match on `filed_unread` text. That is brittle, though the new test pins the wording. {robustness S low}
- Done well: the test helpers (`_factory`, `_naming_its_seed`, `_closed`) are shared cleanly, and each new test has a failure the builder showed by reverting the code.
- Tests and commands: none run by me.
