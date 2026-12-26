ACCEPT: PASS

## Attempt 1

Held: The budget warning is documented: `for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md; do grep -q 'SDLC-REMOTE-WARN:' "$f" || exit 1; done && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'admin:org' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'budget --fresh' && grep -q 'REMOTE_WARNING' plugins/factory/README.md` isn't read-only: `$` outside single quotes
Build: c60946ba568eef62
By: precheck

- held: The budget warning is documented: `for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md; do grep -q 'SDLC-REMOTE-WARN:' "$f" || exit 1; done && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'admin:org' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'budget --fresh' && grep -q 'REMOTE_WARNING' plugins/factory/README.md` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: c60946ba568eef62

- The budget warning is documented: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: b1dfdd0a3e58d990
By: train

- The budget warning is documented: exit 0, passed
    (no output)
