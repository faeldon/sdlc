# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Escape findings read by names

R9: the reference and the retro skill describe each escape's findings by `names`, call `on_paths`
sharing a file, and the skill's layers read `names`; only a rewrite of that prose could undo it.

```sh
for f in docs/REFERENCE.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'each finding marked `names` when the bug' || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qE '`on_paths` [^.]*shares a file' || exit 1; done && tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -qF 'no finding that `names` it'
```

## Profile recorded

R10: the change's notes hold the git reads one `retro()` made, before the memo and after it, each
a table with its total; only deleting them could fail it.

```sh
awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"])}'
```
