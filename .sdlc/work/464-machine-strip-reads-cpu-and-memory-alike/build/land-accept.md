ACCEPT: PASS

## Attempt 1

Held: The docs no longer quote the old strip: `for doc in plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$doc" | grep -qF '`mem ok`' && exit 1; tr -s '[:space:]' ' ' < "$doc" | grep -qF '`cpu 11.7/10`' && exit 1; tr -s '[:space:]' ' ' < "$doc" | grep -qF 'mem ok · 3m ago' && exit 1; done; exit 0` isn't read-only: `<` outside single quotes
Build: 06ee3eadd73ad62c
By: precheck

- held: The docs no longer quote the old strip: `for doc in plugins/factory/MACHINE.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$doc" | grep -qF '`mem ok`' && exit 1; tr -s '[:space:]' ' ' < "$doc" | grep -qF '`cpu 11.7/10`' && exit 1; tr -s '[:space:]' ' ' < "$doc" | grep -qF 'mem ok · 3m ago' && exit 1; done; exit 0` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 06ee3eadd73ad62c

- The docs no longer quote the old strip: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 6f21fb09f197015e
By: train

- The docs no longer quote the old strip: exit 0, passed
    (no output)
