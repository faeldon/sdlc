ACCEPT: PASS

## Attempt 1

Held: The docs name a running patch round: `flat() { tr -s '[:space:]' ' ' < "$1"; } flat plugins/factory/README.md | grep -qF 'patch round <k> is running: wait for it' && flat plugins/factory/README.md | grep -qF 'never clear until a done patch round names them' && flat plugins/factory/README.md | grep -qF 'signal, on a change a train put back too' && flat plugins/factory/skills/land/SKILL.md | grep -qF 'or a running patch round' && flat plugins/factory/skills/land/SKILL.md | grep -qF 'until a done patch round names it' && flat docs/REFERENCE.md | grep -qF '→ the factory is patching it, in patch round <k>: wait for it' && flat docs/CONTRIBUTING.md | grep -qF '`PATCH_LIFECYCLE` in `scripts/run_records.py` declares them once' && flat docs/CONTRIBUTING.md | grep -qF 'tests/test_patch_lifecycle.py'` isn't read-only: `(` outside single quotes
Build: 9ff31d3f06028b21
By: precheck

- held: The docs name a running patch round: `flat() { tr -s '[:space:]' ' ' < "$1"; } flat plugins/factory/README.md | grep -qF 'patch round <k> is running: wait for it' && flat plugins/factory/README.md | grep -qF 'never clear until a done patch round names them' && flat plugins/factory/README.md | grep -qF 'signal, on a change a train put back too' && flat plugins/factory/skills/land/SKILL.md | grep -qF 'or a running patch round' && flat plugins/factory/skills/land/SKILL.md | grep -qF 'until a done patch round names it' && flat docs/REFERENCE.md | grep -qF '→ the factory is patching it, in patch round <k>: wait for it' && flat docs/CONTRIBUTING.md | grep -qF '`PATCH_LIFECYCLE` in `scripts/run_records.py` declares them once' && flat docs/CONTRIBUTING.md | grep -qF 'tests/test_patch_lifecycle.py'` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 9ff31d3f06028b21

- The docs name a running patch round: exit 0, passed
    (no output)
