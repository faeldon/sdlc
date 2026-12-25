ACCEPT: PASS

## Attempt 1

Held: No new switch: `test "$(sed -n '/^REMOTE_PAIRS = {/,/^}/p' plugins/factory/scripts/factory.py | grep -c '_remote", ')" = 3 && git diff --quiet "$SDLC_BASE" -- scripts/sdlc.py defaults && ! git grep -nqE '(accept_remote|remote_factor|remote_threshold|remote_pays) *=' -- '*.toml' docs plugins/factory/README.md && grep -q '^REMOTE_PAYS = 2$' plugins/factory/scripts/factory.py` isn't read-only: `$` outside single quotes
Build: 0ae92365f0ac880b
By: precheck

- held: No new switch: `test "$(sed -n '/^REMOTE_PAIRS = {/,/^}/p' plugins/factory/scripts/factory.py | grep -c '_remote", ')" = 3 && git diff --quiet "$SDLC_BASE" -- scripts/sdlc.py defaults && ! git grep -nqE '(accept_remote|remote_factor|remote_threshold|remote_pays) *=' -- '*.toml' docs plugins/factory/README.md && grep -q '^REMOTE_PAYS = 2$' plugins/factory/scripts/factory.py` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 0ae92365f0ac880b

- No new switch: exit 0, passed
    (no output)
- The docs say when a remote pays: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 5cb1ea2cf41afe18
By: train

- No new switch: exit 0, passed
    (no output)
- The docs say when a remote pays: exit 0, passed
    (no output)
