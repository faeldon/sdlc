# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## The landing's docs say the train patches

R18: each doc that said the landing never edits code now says the train patches in place, with the
cap's fourth round and the changed terms it stops on; only a revert of the docs could fail it.

```sh
for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do
  text=$(tr -s '[:space:]' ' ' < "$f")
  printf '%s' "$text" | grep -qiF 'in place' || { echo "$f: doesn't say the train patches in place"; exit 1; }
  printf '%s' "$text" | grep -qF 'fourth' || { echo "$f: doesn't say a fourth round stops it"; exit 1; }
  printf '%s' "$text" | grep -qF 'terms' || { echo "$f: doesn't say changed terms stop it"; exit 1; }
  if printf '%s' "$text" | grep -qiF 'landing never edits code'; then echo "$f: still says the landing never edits code"; exit 1; fi
done
```
