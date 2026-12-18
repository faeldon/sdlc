ACCEPT: PASS

## Attempt 1

Held: Today's release tests stand: `! git diff "$(git merge-base HEAD main)" -- tests/test_release.py tests/test_deprecations.py | grep -E '^-[^-]'` isn't read-only: `$` outside single quotes
Build: 65293aefad65641e
By: precheck

- held: Today's release tests stand: `! git diff "$(git merge-base HEAD main)" -- tests/test_release.py tests/test_deprecations.py | grep -E '^-[^-]'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 65293aefad65641e

- Today's release tests stand: exit 0, passed
    (no output)
- The release question names each unit: exit 0, passed
    (no output)
- Units are documented: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 7a1079676293730b
By: train

- Today's release tests stand: exit 0, passed
    (no output)
- The release question names each unit: exit 0, passed
    (no output)
- Units are documented: exit 0, passed
    (no output)
