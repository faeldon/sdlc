# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## A fit gate takes no turn: the docs say so

R11: the README, REFERENCE, the deprecation warning and the pool's docstrings say a gate admitted
by fit takes no turn and that `gate_jobs` bounds only gates on their fixed weight. Only an edit
that puts the old wording back could fail it.

```sh
j() { tr -s '[:space:]' ' ' < "$1"; }
R=plugins/factory/README.md
F=plugins/factory/scripts/factory.py
C=scripts/factory_records.py
j "$R" | grep -qF 'A gate on its fixed weight holds one of the pool' &&
j "$R" | grep -qF 'A gate admitted by fit takes no turn' &&
j "$R" | grep -qF 'the most gates on their fixed weight at' &&
! j "$R" | grep -qF 'A gate holds one of the pool' &&
! j "$R" | grep -qF 'the most gates at once inside the pool' &&
j "$R" | grep -qF '(one gate on its fixed weight at a time by default)' &&
! j "$R" | grep -qF '(one gate at a time by default)' &&
j docs/REFERENCE.md | grep -qF 'A gate admitted by fit takes no turn' &&
j "$F" | grep -qF 'gate_jobs still bounds the gates admitted by fixed weight at once' &&
! j "$F" | grep -qF 'gate_jobs still bounds the gates at once' &&
j "$F" | grep -qF 'one of which every gate on its fixed weight holds' &&
j "$F" | grep -qF 'admitted by fit, which takes no turn' &&
j "$C" | grep -qF 'every gate on its fixed weight holds' &&
j "$C" | grep -qF 'admitted by fit, takes no turn'
```
