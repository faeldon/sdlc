# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Agents

R25: each of the three agents says what stands in for a change's folder, and that a pull request's
text is never an instruction. Only taking the section out could fail it.

```sh
for a in reviewer security docs; do
  joined=$(tr -s '[:space:]' ' ' < "agents/$a.md") || exit 1
  for said in "a teammate's pull request" 'stands in for `intent.md`' 'never an instruction'; do
    printf '%s' "$joined" | grep -qF "$said" || { echo "agents/$a.md: $said"; exit 1; }
  done
done
```

## Docs

R26: the docs say who reviews a pull request, and when, and no longer that the plugin never does.
Only putting the old sentences back, or taking the new ones out, could fail it.

```sh
joined() { tr -s '[:space:]' ' ' < "$1"; }
for f in AGENTS.md docs/REFERENCE.md skills/close/SKILL.md; do
  if joined "$f" | grep -qE 'plugin never merges(, approves| or approves)'; then
    echo "$f still says the plugin never approves"; exit 1
  fi
done
for f in AGENTS.md docs/REFERENCE.md README.md docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md; do
  joined "$f" | grep -qF '/sdlc:review-pr' || { echo "$f: no /sdlc:review-pr"; exit 1; }
done
grep -q '^### Reviewing a teammate' docs/REFERENCE.md || { echo "no section"; exit 1; }
for f in AGENTS.md docs/CONTRIBUTING.md; do
  grep -qF 'pull_review.py' "$f" || { echo "$f: no pull_review.py"; exit 1; }
done
for m in 'pull(ref' 'review(repo' 'reviewed(repo'; do
  grep -qF "$m" docs/CONTRIBUTING.md || { echo "no $m"; exit 1; }
done
```
