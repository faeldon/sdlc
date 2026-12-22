# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The docs name checkout

R24: only taking the sentences out again could fail it.

```sh
for f in skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qF 'sdlc.py checkout' || { echo "$f"; exit 1; }
done
```

## No existing test was edited

R25: the diff touches no test file that was there but `tests/test_proposal_lifecycle.py` and
`tests/test_modules.py`, and those only by added lines.

```sh
set -- tests/test_proposal_lifecycle.py tests/test_modules.py
others=$(git diff --name-only --diff-filter=a "$SDLC_BASE" -- tests ":!$1" ":!$2") || exit 1
[ -z "$others" ] || { echo "edited: $others"; exit 1; }
counts=$(git diff --numstat "$SDLC_BASE" -- "$1" "$2") || exit 1
cut=$(echo "$counts" | awk 'NF && $2 != 0')
[ -z "$cut" ] || { echo "lines removed: $cut"; exit 1; }
```
