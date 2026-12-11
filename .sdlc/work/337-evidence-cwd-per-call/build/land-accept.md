ACCEPT: PASS

## Attempt 1

Held: R11: the docs name a copied reply and a move inside the checkout: `for f in plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'copied reply' || exit 1; done && for f in plugins/factory/README.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'inside the checkout' || exit 1; done` isn't read-only: `<` outside single quotes
Build: 1b076095aec3023b
By: precheck

- held: R11: the docs name a copied reply and a move inside the checkout: `for f in plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'copied reply' || exit 1; done && for f in plugins/factory/README.md plugins/factory/scripts/evidence.py; do tr '\n' ' ' < "$f" | tr -s ' ' | grep -q 'inside the checkout' || exit 1; done` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 1b076095aec3023b

- R11: the docs name a copied reply and a move inside the checkout: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 4b5d5af15373db18
By: train

- R11: the docs name a copied reply and a move inside the checkout: exit 0, passed
    (no output)
