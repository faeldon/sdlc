# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The marker's reader is gone

Only putting back the code that parsed the `SDLC-OWED:` marker, or dropping the shim's entry,
could fail it (488 R16).

```sh
! grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills && test "$(grep -c '^\[\[shim\]\]' .sdlc/deprecations.toml)" -ge 1 && tr -s '[:space:]' ' ' < .sdlc/deprecations.toml | grep -qF 'where = "scripts/sdlc.py older_deploy" test = "tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped"'
```

## The docs say two states

Only a revert of the docs to the marker and the old states could fail it (488 R17).

```sh
! grep -n 'SDLC-OWED' AGENTS.md README.md docs/FEATURES.md plugins/factory/README.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/autopilot/SKILL.md && ! grep -n 'land_deploy' -A3 scripts/sdlc.py | grep -q 'SDLC-OWED' && test "$(grep -c 'SDLC-OWED' docs/REFERENCE.md)" -eq 1 && grep -n 'SDLC-OWED' docs/REFERENCE.md | grep -q 'no longer read' && for f in docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; do grep -q 'deploying' "$f" && grep -q 'stopped' "$f" && grep -q 'sdlc.py deployed' "$f" || exit 1; done && ! grep -nE "deploy[^.]*\b(owed|pending)\b|\b(owed|pending)\b[^.]*deploy" docs/REFERENCE.md skills/close/SKILL.md plugins/factory/skills/land/SKILL.md
```
