ACCEPT: PASS

## Attempt 1

Held: Factory README names the first-commit patch: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "done before its first landing goes into that landing's own commit, with its \`Patched (patch-<k>): …\` paragraph"` isn't read-only: `<` outside single quotes
Build: 8438920a77b1ad72
By: precheck

- held: Factory README names the first-commit patch: `tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "done before its first landing goes into that landing's own commit, with its \`Patched (patch-<k>): …\` paragraph"` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 8438920a77b1ad72

- Factory README names the first-commit patch: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 176497defc1990dd
By: train

- Factory README names the first-commit patch: exit 0, passed
    (no output)
