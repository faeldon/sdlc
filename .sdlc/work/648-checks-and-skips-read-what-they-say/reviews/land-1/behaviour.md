VERDICT: PASS

- FINDING: `skipped_reviews()` now reads any reason whose first word is `none` or `n/a` as no skip. A genuine reason such as `- SKIP REVIEW: ui: none of the pages changed` also reads as no skip, so ui review stays in the panel. That matches the intent's rule and errs towards keeping a review. A builder who wants a skip must not open its reason with "none".

## Notes
- This change has no `checks.md`, so there are no acceptance checks to read.
- I did not run the gate. Its record, `build/round-1.gate.md`, is `GATE: PASS`.

## Evidence
The spec's path is `sdlc.py accept` running each check under errexit, plus `skipped_reviews()` reading 627's line.

- **Errexit tests.** I ran the new tests `test_accept_fails_a_check_any_of_whose_commands_fails` and `test_accept_keeps_the_forms_errexit_leaves_alone`. Both passed.
  - The first confirms a `false`/`true` check now fails.
  - The second confirms `if` tests, `||`, `!`, `false | true` and a multi-line `for` still pass.
- **Errexit by hand.** `sh -e -c 'set -e; false⏎true'` exits 1.
- **Skip reading, test.** The parametrized test `test_a_skip_whose_reason_is_none_keeps_the_reviewer` passed. It includes 627's exact line, which no longer skips behaviour review, and a real `ux` skip beside it still reads.
- **Skip reading, by hand.** `skipped_reviews('- SKIP REVIEW: ui: none of the pages changed')` returned `([], None)`, which is the finding above.
- **Scope.** `_sh()` is unchanged, and only `cmd_accept` prefixes `set -e; `. The reference doc, `templates/checks.md`, `builder.md` and the factory README all describe the errexit behaviour and the skip rule.
