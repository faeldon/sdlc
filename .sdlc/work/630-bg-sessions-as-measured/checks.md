# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The README states what the spike measured, with its version and date

Prose only a rewrite of the paragraph could undo.

```sh
f=plugins/factory/README.md
t=$(tr -s '[:space:]' ' ' < "$f")
for s in 'claude 2.1.352 (2026-12-27)' '`--bg and --print conflict`' 'ignores `--session-id`' 'once `claude stop` runs' '26% more input' 'cost 7.6% more' 'a single sample'; do
  printf '%s' "$t" | grep -qF -- "$s" || { echo "missing: $s"; exit 1; }
done
```

## The README no longer says a background session runs in a worktree of its own

The old claim, gone, and what was seen in its place.

```sh
t=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
! printf '%s' "$t" | grep -qF 'runs in a worktree of its own rather than the change' &&
printf '%s' "$t" | grep -qF 'ran in the directory it was started in' &&
printf '%s' "$t" | grep -qF '`claude rm` deletes a session'
```

## The verdict stands and the feature map keeps `--bg` at keep

The verdict sentence and the marker are unchanged.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'and the factory keeps its own call' &&
tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF '`flag:--bg` (keep)'
```
