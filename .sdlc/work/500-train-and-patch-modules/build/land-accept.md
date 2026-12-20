ACCEPT: PASS

## Attempt 1

Held: The docs point to the two modules: `grep -q 'train\.py' AGENTS.md && grep -q 'patch_round\.py' AGENTS.md && grep -q 'train\.py' plugins/factory/README.md && grep -q 'patch_round\.py' plugins/factory/README.md && grep -qF '| `plugins/factory/scripts/train.py` |' docs/CONTRIBUTING.md && grep -qF '| `plugins/factory/scripts/patch_round.py` |' docs/CONTRIBUTING.md && ! grep -F '| `plugins/factory/scripts/landing.py` |' docs/CONTRIBUTING.md | grep -q 'and train' && awk 'NR > 1 && /^"""$/ {exit} {print}' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -q 'train\.py' && awk 'NR > 1 && /^"""$/ {exit} {print}' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -q 'patch_round\.py' && ! grep -n 'landing\.py' scripts/board.py scripts/factory_records.py scripts/retro.py` isn't read-only: `!` isn't a read-only program the list names
Build: c177479fca0f4f56
By: precheck

- held: The docs point to the two modules: `grep -q 'train\.py' AGENTS.md && grep -q 'patch_round\.py' AGENTS.md && grep -q 'train\.py' plugins/factory/README.md && grep -q 'patch_round\.py' plugins/factory/README.md && grep -qF '| `plugins/factory/scripts/train.py` |' docs/CONTRIBUTING.md && grep -qF '| `plugins/factory/scripts/patch_round.py` |' docs/CONTRIBUTING.md && ! grep -F '| `plugins/factory/scripts/landing.py` |' docs/CONTRIBUTING.md | grep -q 'and train' && awk 'NR > 1 && /^"""$/ {exit} {print}' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -q 'train\.py' && awk 'NR > 1 && /^"""$/ {exit} {print}' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -q 'patch_round\.py' && ! grep -n 'landing\.py' scripts/board.py scripts/factory_records.py scripts/retro.py` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: c177479fca0f4f56

- The docs point to the two modules: exit 0, passed
    (no output)
- `landing.py` is shorter by what moved: exit 0, passed
    (no output)
- Tests changed only in how they reach a moved name: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 62446a276419faf0

- The docs point to the two modules: exit 0, passed
    (no output)
- `landing.py` is shorter by what moved: exit 0, passed
    (no output)
- Tests changed only in how they reach a moved name: exit 0, passed
    (no output)
