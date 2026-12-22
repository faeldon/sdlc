# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs say release lands this way

R22: each is a line of prose or a table's row, which nothing but an edit of the doc takes away.

```sh
set -e
flat() { tr -s '[:space:]' ' '; }
part() { awk -v h="$2" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' "$1" | flat; }
if flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch'; then exit 1; fi
part docs/REFERENCE.md '## Releases' | grep -qF 'sdlc-release'
part docs/REFERENCE.md '### Landing through a pull request' | grep -qF 'A release goes the same way'
rule=$(flat < AGENTS.md | sed 's/.*\*\*Only the named steps push\*\*//; s/Ship never pushes\..*//')
for name in _push _push_change _push_tags _propose_release _drop_release_branch; do
  printf '%s' "$rule" | grep -qF "\`$name()\`"
done
grep -qE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md
```
