# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Its limits

R26: the limits of landing through a pull request name the three commands that still commit on the
local base branch and none of the three that no longer do, and the section describes the new way.
Prose that only a revert would take back.

```sh
set -e
way=$(awk '/^### Landing through a pull request/{p=1; print; next} /^### /{p=0} p' docs/REFERENCE.md)
limits=$(printf '%s\n' "$way" | awk '/^\*\*Its limits:\*\*/{p=1; next} p' | tr -s '[:space:]' ' ')
test -n "$limits"
for name in /sdlc:idea /sdlc:bug /sdlc:triage; do
  printf '%s' "$limits" | grep -qF "$name"
done
if printf '%s' "$limits" | grep -qiE 'setup|retrospective|`Drop`|a drop'; then exit 1; fi
for name in Sdlc-Counted sdlc-records.json sdlc-retro- sdlc-setup- refs/sdlc/dropped/; do
  printf '%s' "$way" | grep -qF "$name"
done
```

## pr-check

R27: a repo whose base branch holds a setup refresh, a retrospective and a drop is told nothing about
any of them. `pr-check` never named them, so only a change that adds one could fail it.

```sh
set -e
from="$PWD"
at=$(mktemp -d)
trap 'rm -rf "$at"' EXIT
git init -q --bare -b main "$at/remote.git"
git init -q -b main "$at/repo"
cd "$at/repo"
git config user.name Ada
git config user.email ada@example.com
mkdir .sdlc
printf '[git]\nland = "pr"\n\n[archive]\ntarget = "none"\n' > .sdlc/config.toml
git add -A
git commit -q -m "Set the repo up for the sdlc plugin"
for said in "Refresh the sdlc setup for 1.0.0" "Retrospective 2026-01-02" "Drop 001-reopen-drafts"; do
  git commit -q --allow-empty -m "$said"
done
git remote add origin "$at/remote.git"
git push -q -u origin main
git update-ref refs/sdlc/dropped/001-reopen-drafts HEAD
said=$(uv run --quiet --script "$from/scripts/sdlc.py" pr-check || true)
printf '%s' "$said" | grep -qF '"prerequisites"'
if printf '%s' "$said" | grep -qiE 'retro|setup|drop'; then exit 1; fi
```
