# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The groom pass says its steps

R19: the side file's prose is what the model follows, so only a rewrite that dropped a step could
fail this: it runs `groom` first, sends Explore agents in one message for the moved seeds alone,
proposes keep, reword, retire or retag, hands a retag to `/sdlc:bug --retag`, leaves a claimed
seed, and takes each group's command from `groom --group`, storing only an `After:` line.

```sh
t=$(tr -s '[:space:]' ' ' < skills/idea/groom.md) && for s in 'scripts/sdlc.py groom' 'Run `groom` first, before any agent' 'Only the seeds whose `moved` is true' 'Explore agent' 'sent in one message' '**keep**' '**reword**, an idea alone' '**retire**, with its kind' '**retag**' '/sdlc:bug --retag <id> <tag>' 'whose `taken_by` names an open change is named and left' 'groom --group "<id> <id>"' 'as an `After: <id>` line'; do printf '%s' "$t" | grep -qF -- "$s" || { echo "groom.md lacks: $s"; exit 1; }; done
```

## Status picks Groom due after Retro due

R20: the order of picks is prose the status skill follows, so only a revert could move or drop the
new pick or the count of picks that give a step.

```sh
t=$(tr -s '[:space:]' ' ' < skills/status/SKILL.md) && printf '%s' "$t" | grep -qF 'step for each item under picks 1 to 9,' && printf '%s' "$t" | grep -qF 'nothing left in its groups. 9. `Groom due` — `/sdlc:idea --groom`' && printf '%s' "$t" | grep -qF '10. The first `Ready to build` line'
```

## The docs name the groom

R21: the reference, the process map and the README each name the groom; only a revert of the
docs could drop one.

```sh
r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && for s in 'groom_after_changes = 10' 'sdlc.py groom' '■ Groom due: <why> /sdlc:idea --groom' '`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir' 'on its `Retire` commit. A groom of the register gets `Sdlc-Groomed: open=<entries before> updated=<n> retired=<n>`'; do printf '%s' "$r" | grep -qF -- "$s" || { echo "REFERENCE.md lacks: $s"; exit 1; }; done && tr -s '[:space:]' ' ' < docs/PROCESS.md | grep -qF '/sdlc:idea --groom<br/>calls: groom' && tr -s '[:space:]' ' ' < README.md | grep -qF '`/sdlc:status` says **Groom due**: `/sdlc:idea --groom`'
```
