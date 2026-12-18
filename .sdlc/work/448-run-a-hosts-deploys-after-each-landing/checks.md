# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## REFERENCE.md documents the host's deploy

Only a revert of the doc could drop the key, its exit contract, its states and `deployed` (R19).

```sh
t=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && for s in 'commands.land_deploy' 'land_deploy = "make deploy {id}"' '`SDLC-OWED: <command>`' '`pending`' '`owed`' '`failed`' 'sdlc.py deployed <NNN>' 'Close never retries a deploy'; do printf '%s' "$t" | grep -qF -- "$s" || exit 1; done
```

## AGENTS.md's Closing paragraph names the deploy step and its record

Only a revert of the map could drop them (R19).

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'is the one host command close runs for a landed change (`_step_deploy()`)' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`DEPLOY_RECORD` in the git common dir' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'is a report key, never a failed close'
```

## AGENTS.md's factory paragraph says land --close runs the deploy through close

Only a revert of the map could drop it (R19).

```sh
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "so \`land --close\` runs the host's deploy through \`sdlc\`'s close"
```

## The factory README names the before-build marker and the deploy stop

Only a revert of the README could drop them (R19).

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`- PERSON: [before build] <step>`' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A deploy that is owed (its last line `SDLC-OWED: <command>`) or failed stops the train'
```

## The builder's prompt says when to write the marker

Only a revert of the prompt could drop it (R19).

```sh
tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '`- PERSON: [before build] <what, who runs it>`' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'Write the marker only for a step the slow gate really needs first'
```

## The build skill says a before-build step is filed as a blocking line

Only a revert of the skill could drop it (R19).

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'a blocking line, `Before the slow gate: <step>`'
```

## The land skill reports the deploy stop

Only a revert of the skill could drop it (R19).

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'deploy owed or failed (the change has landed' && tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'then `sdlc.py deployed <NNN>` for the person to run'
```

## The close skill's question names the deploy and its report says each state

Only a revert of the skill could drop them (R19).

```sh
tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -qF 'then run its deploy <deploy.command> from the main checkout' && tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -qF 'With `deploy.state` `owed`' && tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -qF 'With `deploy.state` `failed`'
```

## landing.py's docstring names the deploy

Only a revert of the docstring could drop it (R19): it is read up to its closing quotes.

```sh
sed -n '1,/^"""$/p' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -qF "The host's deploy, the base branch's \`[commands] land_deploy\`, is never one of the factory's" && sed -n '1,/^"""$/p' plugins/factory/scripts/landing.py | grep -qF '_deploy_stop()'
```

## The feature map has the deploy, and deployed is a command

Only a revert could drop the entry or the command (R20); `retro`'s surface reads `COMMANDS`.

```sh
grep -qF -- '- **`land deploy`**: ' docs/FEATURES.md && grep -F -- '- **`land deploy`**: ' docs/FEATURES.md | grep -qF 'Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:close`, `Needs you`.' && grep -qF '    "deployed",' scripts/sdlc.py
```
