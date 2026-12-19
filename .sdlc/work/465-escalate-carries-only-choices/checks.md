# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The approver's prompt gives the new rule

The approver's prompt is prose an agent reads, so only an edit that takes the rule out could fail
it (R15).

```sh
f=plugins/factory/agents/approver.md
tr -s '[:space:]' ' ' < "$f" | grep -qF 'Information is no reason to escalate' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'An open finding of any severity is never a SHOWN line' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF '`- SHOWN: <what> — <why it is worth seeing>`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF -- '- RISK: <critical|high|medium|low>: <what breaks if it is wrong>`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF '`- PERSON: <what, who runs it>`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'That section asks for a restart' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'What escalates still escalates'
```

## Decide offers choices, never seen

The decide skill is prose the session follows, so only an edit that takes the choices out, or
puts `seen` back on a look, could fail it (R16).

```sh
f=plugins/factory/skills/decide/SKILL.md
tr -s '[:space:]' ' ' < "$f" | grep -qF '`accept as built` records `accepted as built`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF '`file it` records `file as seed: <title>`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF '`fix it` records `fix: <words>`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'and its `risk`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'Its answers are its two options, `restart`' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF -- '- `restart`: the person asked to reconsider the approach' &&
! grep -qF '`checked something`' "$f" &&
! grep -qF '`→ decided: seen`' "$f"
```

## The docs say what a look and a shown note are

The land skill, the reference and the factory's README are prose, so only an edit that takes the
rule out of one could fail it (R17).

```sh
land=plugins/factory/skills/land/SKILL.md
ref=docs/REFERENCE.md
readme=plugins/factory/README.md
tr -s '[:space:]' ' ' < "$land" | grep -qF '`Shown at landing:`, the approver' &&
tr -s '[:space:]' ' ' < "$land" | grep -qF '`Looks filed:`, each look the person answered' &&
tr -s '[:space:]' ' ' < "$ref" | grep -qF 'Shown at landing:' &&
tr -s '[:space:]' ' ' < "$ref" | grep -qF 'Looks filed:' &&
tr -s '[:space:]' ' ' < "$ref" | grep -qF '`decide D<n>` for each `look` the approver escalated for' &&
tr -s '[:space:]' ' ' < "$ref" | grep -qF '`restart it: /sdlc-factory:build NNN`' &&
tr -s '[:space:]' ' ' < "$ref" | grep -qF '`accepted` (`accepted as built`), `filed` (`file as …`), `fixed` (`fix: …`)' &&
tr -s '[:space:]' ' ' < "$readme" | grep -qF 'with three choices: `accept as built`, `file it`' &&
tr -s '[:space:]' ' ' < "$readme" | grep -qF 'autopilot never answers one' &&
tr -s '[:space:]' ' ' < "$readme" | grep -qF 'no call of autopilot'"'"'s carries it any more' &&
! grep -qF 'a look as seen' "$readme"
```
