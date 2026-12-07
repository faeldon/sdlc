# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## No test is removed or renamed (R7)

Only deleting a `def test_` line from the change's diff of `tests/`, without adding it back under the same name, would fail it.

```sh
base=$(git merge-base main HEAD) && d=$(git diff "$base" -- tests/) && for t in $(printf '%s\n' "$d" | sed -nE 's/^-[[:space:]]*def (test_[A-Za-z0-9_]+).*/\1/p'); do printf '%s\n' "$d" | grep -qE "^\+[[:space:]]*def $t\(" || { echo "removed: $t"; exit 1; }; done
```

## No test is skipped (R7)

Only adding a `skip`, `skipif` or `xfail` mark to the change's diff of `tests/` would fail it.

```sh
base=$(git merge-base main HEAD) && ! git diff "$base" -- tests/ | grep -E '^\+.*pytest\.mark\.(skip|skipif|xfail)'
```
