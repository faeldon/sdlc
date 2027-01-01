ACCEPT: PASS

## Attempt 1

Held: Only tests changed: `git diff --quiet "$SDLC_BASE" -- . ':(exclude)tests' ':(exclude).sdlc/work/820-landing-tests-check-one-answer-directly'` isn't read-only: `$` outside single quotes
Build: ab7614a60ecd2ee5
By: precheck

- held: Only tests changed: `git diff --quiet "$SDLC_BASE" -- . ':(exclude)tests' ':(exclude).sdlc/work/820-landing-tests-check-one-answer-directly'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: ab7614a60ecd2ee5

- The cut tests are gone and their cover stays: exit 0, passed, 0.3s
    (no output)
- Only tests changed: exit 0, passed, 0.0s
    (no output)

## Attempt 3

Verdict: PASS
Build: a36a90fac6f06330
By: train

- The cut tests are gone and their cover stays: exit 0, passed, 0.3s
    (no output)
- Only tests changed: exit 0, passed, 0.0s
    (no output)
