ACCEPT: PASS

## Attempt 1

Held: User-only steps are documented: `tr -s '[:space:]' ' ' < guide/process.md | grep -qF "steps are never run by hand" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF "refuses them outside the skill the person started" && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF "the hook ships with the plugin" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "**The user-only guard.**" && grep -qF "scripts/guard.py" docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "the person's own way to run a step" && grep -qF "guard.py" AGENTS.md && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's two hooks" && grep -qF '**`the user-only guard`**' docs/FEATURES.md && ! grep -qF "the plugin's one hook" docs/FEATURES.md` isn't read-only: `<` outside single quotes
Build: ab5835dc6f7ccf56
By: precheck

- held: User-only steps are documented: `tr -s '[:space:]' ' ' < guide/process.md | grep -qF "steps are never run by hand" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF "refuses them outside the skill the person started" && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF "the hook ships with the plugin" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "**The user-only guard.**" && grep -qF "scripts/guard.py" docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "the person's own way to run a step" && grep -qF "guard.py" AGENTS.md && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's two hooks" && grep -qF '**`the user-only guard`**' docs/FEATURES.md && ! grep -qF "the plugin's one hook" docs/FEATURES.md` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: ab5835dc6f7ccf56

- User-only steps are documented: exit 0, passed
    (no output)
