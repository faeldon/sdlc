# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The skill tells the person how to resume

R11: the skill's Step 3 prose names each piece of `--begin`'s `resume` and what the scheduled task
needs; only a revert of those lines could remove them.

```sh
grep -qF '`resume.every`' plugins/factory/skills/autopilot/SKILL.md
grep -qF '`resume.folder`' plugins/factory/skills/autopilot/SKILL.md
grep -qF '`resume.prompt`' plugins/factory/skills/autopilot/SKILL.md
grep -qzE 'scheduled[[:space:]]+task[[:space:]]+in[[:space:]]+Claude[[:space:]]+Desktop' plugins/factory/skills/autopilot/SKILL.md
grep -qzE 'the[[:space:]]+computer[[:space:]]+awake' plugins/factory/skills/autopilot/SKILL.md
grep -qzE 'plugin[[:space:]]+proposes[[:space:]]+none' plugins/factory/skills/autopilot/SKILL.md
grep -qzE 'missed[[:space:]]+run[[:space:]]+is[[:space:]]+made[[:space:]]+up[[:space:]]+once' plugins/factory/skills/autopilot/SKILL.md
grep -qzE 'stops[[:space:]]+the[[:space:]]+run[[:space:]]+for[[:space:]]+good' plugins/factory/skills/autopilot/SKILL.md
grep -qzE 'task[[:space:]]+can[[:space:]]+be[[:space:]]+deleted' plugins/factory/skills/autopilot/SKILL.md
```

## The docs name the resume

R12: the factory README, `docs/FEATURES.md` and `autopilot.py`'s docstring each name `--resume` and
what it brings; only a revert of those lines could remove them.

```sh
grep -qzE '[*][*]Resuming[[:space:]]+after[[:space:]]+a[[:space:]]+crash[*][*][[:space:]]+[(]755[)]' plugins/factory/README.md
grep -qF '`loop.log`' plugins/factory/README.md
grep -qzE 'read[[:space:]]+between[[:space:]]+steps[[:space:]]+and[[:space:]]+as[[:space:]]+a[[:space:]]+loop[[:space:]]+starts' plugins/factory/README.md
grep -qzE 'a[[:space:]]+local[[:space:]]+timer[[:space:]]+now[[:space:]]+resumes' plugins/factory/README.md
grep -qzE "machine's[[:space:]]+own[[:space:]]+scheduler" plugins/factory/README.md
grep -czE 'it[[:space:]]+could[[:space:]]+resume[[:space:]]+a[[:space:]]+begun' plugins/factory/README.md | grep -qx 0
grep -qzE 'factory[.]py[[:space:]]+autopilot[[:space:]]+--resume' docs/FEATURES.md
grep -qzE '`--resume`[[:space:]]+[(]`resume[(][)]`, 755[)]' plugins/factory/scripts/autopilot.py
```
