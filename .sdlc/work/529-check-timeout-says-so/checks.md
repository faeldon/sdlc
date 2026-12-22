# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The limit is documented

The reference names the key and its range and no longer says a fixed 300 seconds, and the template
and the builder's copy of its note name the optional line. Only a revert of the prose could fail it.

```sh
grep -q '^timeout = 300 .*1 to 1800' docs/REFERENCE.md && grep -q 'timeout_set' docs/REFERENCE.md && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'within 300 seconds' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Timeout: 600' && tr -s '[:space:]>' ' ' < templates/checks.md | grep -qF 'Timeout: 600' && tr -s '[:space:]>' ' ' < plugins/factory/agents/builder.md | grep -qF 'Timeout: 600'
```

## The skills name a timeout

Ship, the land skill's resume steps, the build skill and the factory README each say what a check out
of time is. Only a revert of the prose could fail it.

```sh
grep -q 'timed_out' skills/ship/SKILL.md && grep -q 'timeout_set' skills/ship/SKILL.md && grep -q 'timed_out' plugins/factory/skills/land/resume.md && grep -q 'timed_out' plugins/factory/skills/build/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'timed out and at what limit' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Timed out: <name>'
```
