# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## bisect_check is set

R14: this repo's `bisect_check` is `./check.sh --failed`, with a comment saying a prefix's pass only
settles the bisect; a line in a config file only a revert would take out.

```sh
grep -qx 'bisect_check = "./check.sh --failed"' .sdlc/config.toml && grep -B3 '^bisect_check = ' .sdlc/config.toml | tr -s '[:space:]#' ' ' | grep -qF 'pass only settles the bisect'
```

## docs name bisect_check

R15: each doc the spec names says what the code now does: `bisect_check` or `--failed` in each, and
the land skill's `gate` bullet naming the bisect's scope in place of its old promise of at most
⌈log₂ n⌉ more full gates; prose only a revert takes out.

```sh
for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md .sdlc/SDLC.md docs/CONTRIBUTING.md plugins/factory/scripts/train.py; do grep -qE 'bisect_check|--failed' "$f" || { echo "no bisect_check in $f"; exit 1; }; done && grep -qF 'SDLC_RED_GATE' docs/REFERENCE.md && grep -qF 'SDLC_RED_ATTEMPT' docs/REFERENCE.md && grep -qF 'Scope: bisect' docs/REFERENCE.md && tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF '(step `bisect`, `Scope: bisect`), whose pass lands nothing' && ! grep -qF 'more gates, until' plugins/factory/skills/land/SKILL.md
```
