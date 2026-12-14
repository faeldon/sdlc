# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## User-only steps are documented

R13: each doc says, in a sentence of its own, that a user-only skill's steps are never run by hand
and that the plugin's hook keeps it so; only a revert of that sentence could fail it.

```sh
tr -s '[:space:]' ' ' < guide/process.md | grep -qF "steps are never run by hand" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF "refuses them outside the skill the person started" && tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF "the hook ships with the plugin" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "**The user-only guard.**" && grep -qF "scripts/guard.py" docs/REFERENCE.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "the person's own way to run a step" && grep -qF "guard.py" AGENTS.md && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "The plugin's two hooks" && grep -qF '**`the user-only guard`**' docs/FEATURES.md && ! grep -qF "the plugin's one hook" docs/FEATURES.md
```
