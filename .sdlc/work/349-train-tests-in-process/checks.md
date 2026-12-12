# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## No test is deleted from the train and landing files (R11)

Only removing or renaming a `def test_` the base branch has could fail it.

```sh
base=$(git merge-base main HEAD)
for f in tests/test_train.py tests/test_land.py; do
  for t in $(git show "$base:$f" | grep -o '^def test_[a-z0-9_]*' | cut -c5-); do
    grep -q "^def $t(" "$f" || { echo "gone: $f::$t"; exit 1; }
  done
done
```

## The in-process mode and its marker are documented (R12)

Only a revert of the docs, the marker's registration or the helper could fail it; each file is
grepped on its own, so one match can't stand in for another.

```sh
grep -q real_processes docs/CONTRIBUTING.md && grep -q real_processes pyproject.toml && grep -q real_processes tests/in_process.py && ! tr -s '[:space:]' ' ' < tests/train_driver.py | grep -qF "can't reach the agents"
```
