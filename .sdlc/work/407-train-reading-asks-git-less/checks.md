# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## Reading profile

R1: notes.md holds the before profile, one table row per plain reading of the train of three (12). Only deleting the notes could fail it.

```sh
f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Reading profile (before)' "$f" && test "$(awk '/^## /{on = ($0 == "## Reading profile (before)")} on && /^\| [0-9]+ \|/' "$f" | wc -l | tr -d ' ')" -eq 12
```

## Cuts named

R2: notes.md names each cut, by the profile rows it answers, and holds the after profile. Only deleting the notes could fail it.

```sh
f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Cuts' "$f" && grep -qx '## Reading profile (after)' "$f" && awk '/^## /{on = ($0 == "## Cuts")} on && /^Rows: /' "$f" | grep -q .
```

## Train tests unchanged

R5: among the lines the change removes from tests/test_train.py, there are only the three bound constants and the comment lines just above them. Only a later edit to this diff could fail it.

```sh
base=$(git merge-base HEAD main) && allowed=$(git show "${base}:tests/test_train.py" | grep -B6 -E '^(READING|TRAIN|STEP)_GIT_BOUND = ' | grep -E '^(# |(READING|TRAIN|STEP)_GIT_BOUND = )') && removed=$(git diff -U0 "$base" -- tests/test_train.py | grep '^-' | grep -v '^---' | cut -c2-) && test -z "$(printf '%s\n' "$removed" | grep -v '^$' | grep -vxF "$allowed")"
```

## Nothing kept

R6: the diff of the factory's scripts adds no top-level assignment, and no state key that the base files don't already have. Only a later edit to this diff could fail it.

```sh
base=$(git merge-base HEAD main) && ! git diff -U0 "$base" -- plugins/factory/scripts/ | grep -E '^\+[A-Za-z_][A-Za-z0-9_]* *(: [^=]+)?= ' && keys=$(git diff -U0 "$base" -- plugins/factory/scripts/ | grep '^+' | grep -v '^+++' | grep -oE '(state|mine)\["[a-z_]+"\]|mine\.update\([a-z_]+=' || true) && for k in $keys; do git show "${base}:plugins/factory/scripts/landing.py" "${base}:plugins/factory/scripts/factory.py" | grep -qF "$k" || exit 1; done
```

## Test durations

R7: notes.md gives tests/test_train.py's summed durations, before and after. Only deleting the notes could fail it.

```sh
f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Test durations' "$f" && test "$(grep -cE '[0-9]+\.[0-9]+s summed' "$f")" -ge 2
```
