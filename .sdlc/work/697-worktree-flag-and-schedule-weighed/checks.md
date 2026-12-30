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

## The worktree entry marks the --worktree flag keep

The marker is prose in the feature map; only an edit undoing it could fail this.

```sh
grep -qzE 'clean\.[[:space:]]+Overlaps:[[:space:]]+`flag:--worktree`[[:space:]]+\(keep\)\.[[:space:]]+Specified:[[:space:]]+`guide/process\.md`' docs/FEATURES.md
```

## The autopilot entry marks the schedule command keep

The marker is prose in the feature map; only an edit undoing it could fail this.

```sh
grep -qzE 'Overlaps:[[:space:]]+`command:schedule`[[:space:]]+\(keep\)\.[[:space:]]+Specified:[[:space:]]+`plugins/factory/skills/autopilot/SKILL\.md`' docs/FEATURES.md
```

## Neither marker is left unevaluated

Both markers carry a state; only an edit setting one back could fail this.

```sh
grep -czE '`(flag:--worktree|command:schedule)`[[:space:]]+\(unevaluated\)' docs/FEATURES.md | grep -qx 0
```

## The reference says what claude --worktree is for beside a change's worktree

A paragraph of prose; only its removal could fail this.

```sh
grep -qzE '\*\*Beside[[:space:]]+`claude[[:space:]]+--worktree`\*\*[[:space:]]+\(697\)' docs/REFERENCE.md
```

## The factory README says what /schedule is for beside autopilot

A paragraph of prose; only its removal could fail this.

```sh
grep -qzE '\*\*Why[[:space:]]+autopilot[[:space:]]+runs[[:space:]]+here,[[:space:]]+not[[:space:]]+on[[:space:]]+a[[:space:]]+schedule\*\*[[:space:]]+\(697\)' plugins/factory/README.md
```

## The evaluation ends the worktree's half with a keep verdict

The change's own evaluation; only rewriting its verdict could fail this.

```sh
grep -qzE '##[[:space:]]+Verdict:[[:space:]]+a[[:space:]]+change.s[[:space:]]+worktree[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/697-worktree-flag-and-schedule-weighed/evaluation.md
```

## The evaluation ends autopilot's half with a keep verdict

The change's own evaluation; only rewriting its verdict could fail this.

```sh
grep -qzE '##[[:space:]]+Verdict:[[:space:]]+autopilot[[:space:]]+\*\*Keep\.\*\*' .sdlc/work/697-worktree-flag-and-schedule-weighed/evaluation.md
```
