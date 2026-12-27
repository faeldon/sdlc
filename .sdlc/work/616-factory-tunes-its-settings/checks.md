# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The tune skill holds its rules

R17: the skill's rules are prose in its `SKILL.md` and its side file, which only a deliberate edit
could drop.

```sh
s=plugins/factory/skills/tune/SKILL.md && p=plugins/factory/skills/tune/pr.md && t=$(tr -s '[:space:]' ' ' < "$s") && q=$(tr -s '[:space:]' ' ' < "$p") && for w in 'Each proposal cites its figure and `n`' 'Nothing is proposed from a `few` row, or from a key whose `figures` are empty unless the person asked about that key' 'starts `lightens review:`' 'each proposal that lightens a review starting `lightens review:`, as the `preview`' 'An edit to `.sdlc/factory.toml`' 'printed as a `/sdlc:idea …` line the person types' 'printed as a `/sdlc:bug …` line naming nothing about this repo' 'With no edit to propose, print any seed and bug lines, say so and stop**: it asks nothing and writes nothing' 'as `pr.md` says'; do printf '%s' "$t" | grep -qF -- "$w" || { echo "SKILL.md lacks: $w"; exit 1; }; done && printf '%s' "$q" | grep -qF -- 'is the JSON'"'"'s `commits`, word for word' && printf '%s' "$q" | grep -qF -- 'tune --commit --approved <approves>'
```

## The docs name the factory's tune

R20: AGENTS.md, the factory README and MACHINE.md name what this change added, which only a
deliberate edit could undo.

```sh
a=$(tr -s '[:space:]' ' ' < AGENTS.md) && r=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) && m=$(tr -s '[:space:]' ' ' < plugins/factory/MACHINE.md) && printf '%s' "$a" | grep -qF '`instruct`, `spike` and `tune`) have exactly one heading containing `WAIT`' && printf '%s' "$a" | grep -qF 'but for `tune --commit`, which commits `.sdlc/factory.toml` alone through `sdlc`'"'"'s own `setup-commit`' && printf '%s' "$a" | grep -qF '`machine_pool.py`, `tuning.py` and `run_state.py` are each loaded by path' && printf '%s' "$r" | grep -qF '### Tuning the settings' && printf '%s' "$r" | sed -n 's/.*### Tuning the settings\(.*\)## Autopilot.*/\1/p' | grep -qF '`/sdlc-factory:tune`' && printf '%s' "$r" | sed -n 's/.*### Tuning the settings\(.*\)## Autopilot.*/\1/p' | grep -qF '`factory.py tune`' && printf '%s' "$r" | sed -n 's/.*### Tuning the settings\(.*\)## Autopilot.*/\1/p' | grep -qF -- '--commit`' && printf '%s' "$m" | grep -qF '`/sdlc-factory:tune` puts `[machine] slots`'
```
