ACCEPT: PASS

## Attempt 1

Held: The copied readers are gone: `test -d plugins/factory/scripts && ! grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|^def (capped_park|shown_items|resolved_files|_terms)\(' plugins/factory/scripts` isn't read-only: `!` isn't a read-only program the list names
Build: f4bf101af32536f2
By: precheck

- held: The copied readers are gone: `test -d plugins/factory/scripts && ! grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|^def (capped_park|shown_items|resolved_files|_terms)\(' plugins/factory/scripts` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: f4bf101af32536f2

- The copied readers are gone: exit 0, passed
    (no output)
- No doc names a removed reader: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 36e715d5ffe6876c
By: train

- The copied readers are gone: exit 0, passed
    (no output)
- No doc names a removed reader: exit 0, passed
    (no output)
