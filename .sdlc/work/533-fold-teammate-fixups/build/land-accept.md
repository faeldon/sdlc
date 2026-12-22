ACCEPT: PASS

## Attempt 1

Held: The docs say a teammate's commits are folded in: `set -e landing() { awk '/^### /{on = /^### Landing through a pull request/} on' docs/REFERENCE.md; } flat() { tr -s '[:space:]' ' '; } if flat < docs/REFERENCE.md | grep -qF "aren't taken up"; then exit 1; fi landing | flat | grep -qiwE "fold|folds|folded" landing | flat | grep -qF "Co-authored-by" flat < skills/close/pull-request.md | grep -qiwE "fold|folds|folded" flat < skills/close/pull-request.md | grep -qF "Co-authored-by"` isn't read-only: `(` outside single quotes
Build: fe8d62ede4f1f394
By: precheck

- held: The docs say a teammate's commits are folded in: `set -e landing() { awk '/^### /{on = /^### Landing through a pull request/} on' docs/REFERENCE.md; } flat() { tr -s '[:space:]' ' '; } if flat < docs/REFERENCE.md | grep -qF "aren't taken up"; then exit 1; fi landing | flat | grep -qiwE "fold|folds|folded" landing | flat | grep -qF "Co-authored-by" flat < skills/close/pull-request.md | grep -qiwE "fold|folds|folded" flat < skills/close/pull-request.md | grep -qF "Co-authored-by"` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: fe8d62ede4f1f394

- The docs say a teammate's commits are folded in: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 03ce553784448297
By: train

- The docs say a teammate's commits are folded in: exit 0, passed
    (no output)
