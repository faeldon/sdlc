ACCEPT: PASS

## Attempt 1

Held: A fit gate takes no turn: the docs say so: `j() { tr -s '[:space:]' ' ' < "$1"; } R=plugins/factory/README.md F=plugins/factory/scripts/factory.py C=scripts/factory_records.py j "$R" | grep -qF 'A gate on its fixed weight holds one of the pool' && j "$R" | grep -qF 'A gate admitted by fit takes no turn' && j "$R" | grep -qF 'the most gates on their fixed weight at' && ! j "$R" | grep -qF 'A gate holds one of the pool' && ! j "$R" | grep -qF 'the most gates at once inside the pool' && j "$R" | grep -qF '(one gate on its fixed weight at a time by default)' && ! j "$R" | grep -qF '(one gate at a time by default)' && j docs/REFERENCE.md | grep -qF 'A gate admitted by fit takes no turn' && j "$F" | grep -qF 'gate_jobs still bounds the gates admitted by fixed weight at once' && ! j "$F" | grep -qF 'gate_jobs still bounds the gates at once' && j "$F" | grep -qF 'one of which every gate on its fixed weight holds' && j "$F" | grep -qF 'admitted by fit, which takes no turn' && j "$C" | grep -qF 'every gate on its fixed weight holds' && j "$C" | grep -qF 'admitted by fit, takes no turn'` isn't read-only: `(` outside single quotes
Build: 44877424578d729f
By: precheck

- held: A fit gate takes no turn: the docs say so: `j() { tr -s '[:space:]' ' ' < "$1"; } R=plugins/factory/README.md F=plugins/factory/scripts/factory.py C=scripts/factory_records.py j "$R" | grep -qF 'A gate on its fixed weight holds one of the pool' && j "$R" | grep -qF 'A gate admitted by fit takes no turn' && j "$R" | grep -qF 'the most gates on their fixed weight at' && ! j "$R" | grep -qF 'A gate holds one of the pool' && ! j "$R" | grep -qF 'the most gates at once inside the pool' && j "$R" | grep -qF '(one gate on its fixed weight at a time by default)' && ! j "$R" | grep -qF '(one gate at a time by default)' && j docs/REFERENCE.md | grep -qF 'A gate admitted by fit takes no turn' && j "$F" | grep -qF 'gate_jobs still bounds the gates admitted by fixed weight at once' && ! j "$F" | grep -qF 'gate_jobs still bounds the gates at once' && j "$F" | grep -qF 'one of which every gate on its fixed weight holds' && j "$F" | grep -qF 'admitted by fit, which takes no turn' && j "$C" | grep -qF 'every gate on its fixed weight holds' && j "$C" | grep -qF 'admitted by fit, takes no turn'` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 44877424578d729f

- A fit gate takes no turn: the docs say so: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: a4ea65648aeaab69
By: train

- A fit gate takes no turn: the docs say so: exit 0, passed
    (no output)
