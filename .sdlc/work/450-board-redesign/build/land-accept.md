ACCEPT: PASS

## Attempt 1

Held: Board docs: `ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && machine=$(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md) && readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) && features=$(tr -s '[:space:]' ' ' < docs/FEATURES.md) && ! printf '%s' "$ref" | grep -qF "the board's last column" && printf '%s' "$ref" | grep -qF 'attention band' && printf '%s' "$ref" | grep -qF 'Machine strip' && printf '%s' "$ref" | grep -qF 'collapse switch' && printf '%s' "$ref" | grep -qF 'theme switch' && printf '%s' "$ref" | grep -qF '`Ready to build`' && printf '%s' "$ref" | grep -qF '`Needs a decision`' && printf '%s' "$ref" | grep -qF 'Its files are grouped' && printf '%s' "$ref" | grep -qF '`FAIL→PASS`' && printf '%s' "$machine" | grep -qF "The board's Machine strip" && printf '%s' "$machine" | grep -qF 'Waiting on others' && printf '%s' "$machine" | grep -qF 'Gate queue · N' && printf '%s' "$readme" | grep -qF 'Machine strip' && printf '%s' "$readme" | grep -qF 'Waiting on others' && ! printf '%s' "$readme" | grep -qF 'the board shows it as a strip' && printf '%s' "$features" | grep -qF '**`attention band`**' && printf '%s' "$features" | grep -qF '**`Machine strip`**'` isn't read-only: `$` outside single quotes
Build: fc149b90c093062c
By: precheck

- held: Board docs: `ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && machine=$(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md) && readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) && features=$(tr -s '[:space:]' ' ' < docs/FEATURES.md) && ! printf '%s' "$ref" | grep -qF "the board's last column" && printf '%s' "$ref" | grep -qF 'attention band' && printf '%s' "$ref" | grep -qF 'Machine strip' && printf '%s' "$ref" | grep -qF 'collapse switch' && printf '%s' "$ref" | grep -qF 'theme switch' && printf '%s' "$ref" | grep -qF '`Ready to build`' && printf '%s' "$ref" | grep -qF '`Needs a decision`' && printf '%s' "$ref" | grep -qF 'Its files are grouped' && printf '%s' "$ref" | grep -qF '`FAIL→PASS`' && printf '%s' "$machine" | grep -qF "The board's Machine strip" && printf '%s' "$machine" | grep -qF 'Waiting on others' && printf '%s' "$machine" | grep -qF 'Gate queue · N' && printf '%s' "$readme" | grep -qF 'Machine strip' && printf '%s' "$readme" | grep -qF 'Waiting on others' && ! printf '%s' "$readme" | grep -qF 'the board shows it as a strip' && printf '%s' "$features" | grep -qF '**`attention band`**' && printf '%s' "$features" | grep -qF '**`Machine strip`**'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: fc149b90c093062c

- Board docs: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: e5f872c13759e0ae
By: train

- Board docs: exit 0, passed
    (no output)
