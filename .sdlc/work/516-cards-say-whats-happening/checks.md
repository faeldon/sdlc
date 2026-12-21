# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs name the handover

R17: each doc that says what a deploy's record holds and how close reads it names the handover key
and the `waiting` state where it says so (REFERENCE.md's sample, its record's states and the
board's words); only an edit that takes the words out again could fail it.

```sh
has() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2" || { echo "$1 lacks: $2"; return 1; }; }; for f in docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; do has "$f" land_deploy_handover || exit 1; done; has docs/REFERENCE.md 'land_deploy_handover = [77]' && has docs/REFERENCE.md '- `waiting`: it exited with a code' && has docs/REFERENCE.md '`deploy · waiting on you`' && has AGENTS.md '`waiting` on an exit' && has plugins/factory/README.md '`waiting` on you' && has skills/close/SKILL.md '`deploy.state` `waiting`'
```

## The supervisor reads a handover as the person's

R18: the supervisor's picks put a deploy waiting on the person under pick 2, a change waiting on
them, and keep a deploy that stopped under pick 1, the broken pipeline; only a revert of the line
could fail it.

```sh
f=plugins/factory/prompts/orienting.md; one=$(awk '/^1\. /{p=1} /^2\. /{p=0} p' "$f" | tr -s '[:space:]' ' '); two=$(awk '/^2\. /{p=1} /^\*\*To finish/{p=0} p' "$f" | tr -s '[:space:]' ' '); printf '%s\n' "$one" | grep -qF 'a deploy that stopped' && printf '%s\n' "$two" | grep -qF 'a deploy waiting on the person' && ! printf '%s\n' "$one" | grep -qF 'waiting on the person'
```
