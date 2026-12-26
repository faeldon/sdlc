ACCEPT: PASS

## Attempt 1

Held: The spike is documented: `set -e readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) reference=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) guide=$(tr -s '[:space:]' ' ' < guide/process.md) agents=$(tr -s '[:space:]' ' ' < AGENTS.md) printf '%s' "$readme" | grep -qF -- '- **`/sdlc-factory:spike <register id> [question]`**' printf '%s' "$readme" | grep -qF '.sdlc/reports/spikes/<id>/' printf '%s' "$readme" | grep -qF 'runs/spike.jsonl each spike run' printf '%s' "$readme" | grep -qF "**A change's spike rows**" printf '%s' "$reference" | grep -qF 'sdlc.py branch-figures' printf '%s' "$reference" | grep -qF 'seed_kept=' printf '%s' "$guide" | grep -qF '/sdlc-factory:spike' printf '%s' "$agents" | grep -qF 'Eleven, each a named exception' printf '%s' "$agents" | grep -qF '(`cmd_spike()`)' printf '%s' "$agents" | grep -qF '`decide`, `instruct` and `spike`'` isn't read-only: `$` outside single quotes
Build: 4548a85fc5bcb5bc
By: precheck

- held: The spike is documented: `set -e readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) reference=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) guide=$(tr -s '[:space:]' ' ' < guide/process.md) agents=$(tr -s '[:space:]' ' ' < AGENTS.md) printf '%s' "$readme" | grep -qF -- '- **`/sdlc-factory:spike <register id> [question]`**' printf '%s' "$readme" | grep -qF '.sdlc/reports/spikes/<id>/' printf '%s' "$readme" | grep -qF 'runs/spike.jsonl each spike run' printf '%s' "$readme" | grep -qF "**A change's spike rows**" printf '%s' "$reference" | grep -qF 'sdlc.py branch-figures' printf '%s' "$reference" | grep -qF 'seed_kept=' printf '%s' "$guide" | grep -qF '/sdlc-factory:spike' printf '%s' "$agents" | grep -qF 'Eleven, each a named exception' printf '%s' "$agents" | grep -qF '(`cmd_spike()`)' printf '%s' "$agents" | grep -qF '`decide`, `instruct` and `spike`'` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 2a8756053dd00d04

- The spike is documented: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 5f7fece9c71ec680
By: train

- The spike is documented: exit 0, passed
    (no output)
