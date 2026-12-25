# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The round gate runs remote and the landing runs in full

R18: a config value, which only an edit back could change.

```sh
grep -qxF 'round_check = "./check.sh --round --remote"' .sdlc/config.toml && ! grep -qE '^[[:space:]]*land_rest[[:space:]]*=' .sdlc/config.toml && grep -q 'tests/remote_gate.py' .sdlc/config.toml
```

## The docs say where the round gate runs

R19: prose in three places, which only an edit back could remove; and the mirror's name, when this
clone sets one, appears in none of them.

```sh
for f in docs/CONTRIBUTING.md .sdlc/SDLC.md; do grep -qF 'gate.mirror' "$f" && grep -qF -- '--remote' "$f" || exit 1; done && grep -qF '### The round gate off this machine' docs/CONTRIBUTING.md && grep -qF './check.sh --round --remote ' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "Protect the mirror's" && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'never skips' && sed -n '/^#### Checks only a person runs/,/^### /p' .sdlc/SDLC.md | grep -qF 'gate.mirror' && m=$(git config --get gate.mirror || true) && { [ -z "$m" ] || ! grep -qiF "$m" docs/CONTRIBUTING.md .sdlc/SDLC.md .sdlc/config.toml .github/workflows/gate.yml tests/remote_gate.py tests/test_remote_gate.py; }
```

## Design philosophy points at the Principles

R20 (nit 2026-12-24-13): the section's opening lines, which only an edit back could change.

```sh
sed -n '/^## Design philosophy/,/^## Layout/p' docs/CONTRIBUTING.md | head -4 | tr -s '[:space:]' ' ' | grep -q 'Principles.*\.sdlc/PRODUCT\.md'
```

## Nothing in the plugin changes

R21: the change's diff from where it began touches none of the plugin's code or shipped docs.

```sh
test -z "$(git diff --name-only "$SDLC_BASE" -- scripts skills agents hooks plugins guide defaults templates .github/workflows/check.yml)" && test -z "$(git ls-files --others --exclude-standard -- scripts skills agents hooks plugins guide defaults templates .github/workflows/check.yml)"
```

## The remote gate's helper gets the deep review

D1: a path in `[review] sensitive`, which only an edit back could remove.

```sh
uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'
```
