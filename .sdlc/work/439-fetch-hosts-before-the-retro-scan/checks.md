# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Docs name the fetch

R12: the five docs name `hosts --fetch` or `read.at`, and CONTRIBUTING.md no longer says the scan
never fetches; only a revert of their edits could undo it.

```sh
for f in AGENTS.md docs/CONTRIBUTING.md docs/REFERENCE.md docs/FEATURES.md skills/retro/SKILL.md; do
  tr -s '[:space:]' ' ' < "$f" | grep -qE 'hosts --fetch|read\.at' || { echo "missing in $f"; exit 1; }
done
! tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'never a host command, a fetch or a write'
```

## Retro names the fetch

R13: the retro skill's Step 7 ends with the line naming `sdlc.py hosts --fetch` when a host was
read at its local base; only a revert of the skill's edit could remove it.

```sh
tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -qF 'host repo(s) read at their local base: run sdlc.py hosts --fetch in a terminal before the next retrospective to read them at their remote'"'"'s.'
```
