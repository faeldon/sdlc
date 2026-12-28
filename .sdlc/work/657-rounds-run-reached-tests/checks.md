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

## Nothing builds the map and nothing is added

R14: only a deliberate edit could make a gate, a runner or the workflow run the builder, add a
package, or give `tests/impact_gate.py` an import from outside the standard library and `tests/`.

```sh
grep -hv '^[[:space:]]*#' check.sh .github/workflows/gate.yml | grep -cF impact_map | grep -qx 0
cat tests/conftest.py tests/remote_gate.py | grep -cE "import impact_map|from impact_map|impact_map(\.py)?[\"']" | grep -qx 0
git diff --quiet "$SDLC_BASE" -- .github/workflows/gate.yml pyproject.toml uv.lock
grep -E '^[[:space:]]*(import|from) ' tests/impact_gate.py | grep -cvxE '(from __future__ import annotations|import (datetime as dt|json|os|re|subprocess|static_gate)|from pathlib import Path)' | grep -qx 0
```

## The docs name the map

R15: only a deliberate edit could drop the map and its rebuild from the places that say what a
round leaves out.

```sh
grep -qE 'impact_map\.py build|impact-map\.json' check.sh
grep -qE 'impact_map\.py build|impact-map\.json' tests/round_gate.py
grep -qE 'impact_map\.py build|impact-map\.json' tests/remote_gate.py
grep -qE 'impact_map\.py build|impact-map\.json' .sdlc/config.toml
grep -qzE 'a[[:space:]]+round[[:space:]]+leaves[[:space:]]+out[[:space:]]+more[[:space:]]+\(657\):[[:space:]]+after[[:space:]]+the[[:space:]]+`TRIGGERS`[[:space:]]+leave-out,[[:space:]]+every[[:space:]]+test[[:space:]]+none[[:space:]]+of[[:space:]]+whose[[:space:]]+reads[[:space:]]+the[[:space:]]+round.s[[:space:]]+changed[[:space:]]+paths[[:space:]]+hold\.[[:space:]]+The[[:space:]]+map,[[:space:]]+`impact-map\.json`' docs/CONTRIBUTING.md
grep -qzE 'A[[:space:]]+round[[:space:]]+whose[[:space:]]+impact[[:space:]]+map[[:space:]]+narrows[[:space:]]+it[[:space:]]+here[[:space:]]+\(657,[[:space:]]+\*The[[:space:]]+gate\*[[:space:]]+above:[[:space:]]+`impact-map\.json`,[[:space:]]+rebuilt[[:space:]]+by[[:space:]]+`tests/impact_map\.py[[:space:]]+build`' docs/CONTRIBUTING.md
```

The two CONTRIBUTING lines match sentences only *The gate* and *The round gate off this machine*
hold, each naming the map.
