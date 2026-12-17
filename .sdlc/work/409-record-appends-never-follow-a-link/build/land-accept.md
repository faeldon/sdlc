ACCEPT: PASS

## Attempt 1

Held: factory.py binds SINCE_RE and FENCE_RE once each, the strict SINCE_RE in force: `test "$(grep -c '^SINCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && test "$(grep -c '^FENCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && grep -qF 'SINCE_RE = re.compile(r"^SINCE: (\d{4}-' plugins/factory/scripts/factory.py` isn't read-only: `$` outside single quotes
Build: 2c3e4d104ac45078
By: precheck

- held: factory.py binds SINCE_RE and FENCE_RE once each, the strict SINCE_RE in force: `test "$(grep -c '^SINCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && test "$(grep -c '^FENCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && grep -qF 'SINCE_RE = re.compile(r"^SINCE: (\d{4}-' plugins/factory/scripts/factory.py` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 2c3e4d104ac45078

- factory.py binds SINCE_RE and FENCE_RE once each, the strict SINCE_RE in force: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: ec28088ff91b97c9
By: train

- factory.py binds SINCE_RE and FENCE_RE once each, the strict SINCE_RE in force: exit 0, passed
    (no output)
