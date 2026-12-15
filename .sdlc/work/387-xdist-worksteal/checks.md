# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## CI's Linux job runs the suite with worksteal, and the Windows job is unchanged

The workflow's two pytest lines are text no code reads, so only an edit to them could fail this.

```sh
grep -qxF '      - run: uv run --group dev pytest -q -n auto --dist worksteal' .github/workflows/check.yml && grep -qxF '      - run: uv run --group dev pytest -q -m portable' .github/workflows/check.yml
```

## The dev group needs an xdist with worksteal

A version floor in `pyproject.toml` (and the specifier `uv.lock` records from it) moves only when
someone edits it.

```sh
grep -qF '"pytest-xdist>=3.2",' pyproject.toml && grep -qF '{ name = "pytest-xdist", specifier = ">=3.2" }' uv.lock
```
