ACCEPT: PASS

## Attempt 1

Held: Reasons are taught and described: `for f in builder reviewer-code reviewer-security reviewer-test reviewer-behaviour reviewer-ui reviewer-ux reviewer-docs; do t=$(tr -s '[:space:]' ' ' < "plugins/factory/agents/$f.md") for s in '[blocking: spec]' '`policy`' '`scope`' '`version`' '`spec`' '- REASON:' 'decides nothing'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "$f.md lacks $s"; exit 1; } done done t=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) for s in '[blocking: spec]' '- REASON: <word>' 'decides nothing'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "README lacks $s"; exit 1; } done t=$(tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py) printf '%s' "$t" | grep -qF -- 'indented `- REASON:` line after the alternatives' || { echo "factory.py's docstring lacks the reason line"; exit 1; } t=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) for s in '`questions`' '`by_role`' '`by_round`' '`by_reason`' 'filed before reasons were kept'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "REFERENCE.md lacks $s"; exit 1; } done` isn't read-only: `$` outside single quotes
Build: 9ae8931a0b3e2f39
By: precheck

- held: Reasons are taught and described: `for f in builder reviewer-code reviewer-security reviewer-test reviewer-behaviour reviewer-ui reviewer-ux reviewer-docs; do t=$(tr -s '[:space:]' ' ' < "plugins/factory/agents/$f.md") for s in '[blocking: spec]' '`policy`' '`scope`' '`version`' '`spec`' '- REASON:' 'decides nothing'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "$f.md lacks $s"; exit 1; } done done t=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) for s in '[blocking: spec]' '- REASON: <word>' 'decides nothing'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "README lacks $s"; exit 1; } done t=$(tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py) printf '%s' "$t" | grep -qF -- 'indented `- REASON:` line after the alternatives' || { echo "factory.py's docstring lacks the reason line"; exit 1; } t=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) for s in '`questions`' '`by_role`' '`by_round`' '`by_reason`' 'filed before reasons were kept'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "REFERENCE.md lacks $s"; exit 1; } done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 9ae8931a0b3e2f39

- Reasons are taught and described: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 0d6f0da0625406b2

- Reasons are taught and described: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 8811fc6fc7217233
By: train

- Reasons are taught and described: exit 0, passed
    (no output)
