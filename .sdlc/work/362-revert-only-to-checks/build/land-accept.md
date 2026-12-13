ACCEPT: PASS

## Attempt 1

Held: The spec-writer sends a revert-only requirement to checks.md: `tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF 'names a `checks.md` section as its check, never a new test in the suite'` isn't read-only: `<` outside single quotes
Build: ccbfec14882d83bd
By: precheck

- held: The spec-writer sends a revert-only requirement to checks.md: `tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF 'names a `checks.md` section as its check, never a new test in the suite'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: ccbfec14882d83bd

- The spec-writer sends a revert-only requirement to checks.md: exit 0, passed
    (no output)
- The spec template asks the same: exit 0, passed
    (no output)
- The spec skill asks the same: exit 0, passed
    (no output)
- reviewer-test asks for checks.md even when the spec names the test: exit 0, passed
    (no output)
- The builder writes checks.md over a spec's suite test, and says so: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: bf17c30057ca8914
By: train

- The spec-writer sends a revert-only requirement to checks.md: exit 0, passed
    (no output)
- The spec template asks the same: exit 0, passed
    (no output)
- The spec skill asks the same: exit 0, passed
    (no output)
- reviewer-test asks for checks.md even when the spec names the test: exit 0, passed
    (no output)
- The builder writes checks.md over a spec's suite test, and says so: exit 0, passed
    (no output)
