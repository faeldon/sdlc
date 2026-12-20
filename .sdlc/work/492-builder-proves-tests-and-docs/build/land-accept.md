ACCEPT: PASS

## Attempt 1

Held: The builder proves each new requirement's test can fail: `tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '**Prove it can fail.**' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'fail on its assertion' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'Cite only the green run'` isn't read-only: `<` outside single quotes
Build: b3b6410d841c5237
By: precheck

- held: The builder proves each new requirement's test can fail: `tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '**Prove it can fail.**' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'fail on its assertion' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'Cite only the green run'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: b3b6410d841c5237

- The builder proves each new requirement's test can fail: exit 0, passed
    (no output)
- The builder checks the counts and lists its docs restate: exit 0, passed
    (no output)
- The factory README names both steps: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: dbb11dc509ba74fe
By: train

- The builder proves each new requirement's test can fail: exit 0, passed
    (no output)
- The builder checks the counts and lists its docs restate: exit 0, passed
    (no output)
- The factory README names both steps: exit 0, passed
    (no output)
