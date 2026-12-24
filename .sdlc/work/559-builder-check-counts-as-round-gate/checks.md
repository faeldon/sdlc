# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs say a check can stand for the round's gate

Only a revert of the words could fail it: the builder's prompt, the factory's README and the
reference each name the attempt's `From: check` line, and neither the README nor `factory.py` still
says a check records nothing.

```sh
for f in plugins/factory/agents/builder.md plugins/factory/README.md docs/REFERENCE.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qF 'From: check' || { echo "$f: no From: check"; exit 1; }
done
for f in plugins/factory/README.md plugins/factory/scripts/factory.py; do
  if tr -s '[:space:]' ' ' < "$f" | grep -qE 'records nothing|recording nothing'; then
    echo "$f: still says a check records nothing"
    exit 1
  fi
done
```
