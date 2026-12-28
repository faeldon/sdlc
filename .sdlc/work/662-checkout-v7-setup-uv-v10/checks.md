# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Every checkout and setup-uv pin is v7.0.1 and v10.4.2, and no old pin is left

The pins are the versions: only a revert of the bump could change them.

```sh
grep -cF 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1' .github/workflows/check.yml | grep -qx 2
grep -cF 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1' .github/workflows/gate.yml | grep -qx 1
grep -cF 'astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2' .github/workflows/check.yml | grep -qx 2
grep -cF 'astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951 # v10.4.2' .github/workflows/gate.yml | grep -qx 1
grep -cE '11d5960a|d0cc045d' .github/workflows/check.yml | grep -qx 0
grep -cE '11d5960a|d0cc045d' .github/workflows/gate.yml | grep -qx 0
```

## Each setup-uv step prunes its cache

setup-uv v9 turned `prune-cache` off by default; only removing the line could turn it off again.

```sh
grep -cF 'prune-cache: true' .github/workflows/check.yml | grep -qx 2
grep -cF 'prune-cache: true' .github/workflows/gate.yml | grep -qx 1
```
