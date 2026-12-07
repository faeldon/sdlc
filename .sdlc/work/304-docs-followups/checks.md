# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The three docs' prose stays within 100 columns

Only a rewrap undone, or a long line added, could fail it; code fences, table rows and frontmatter
are left as they are, as 295's check of the agents left fences.

```sh
python3 -I -c '
import re, sys
bad = []
for f in ("docs/REFERENCE.md", "plugins/factory/README.md", "plugins/factory/skills/build/SKILL.md"):
    lines = open(f, encoding="utf-8").read().split("\n")
    fence, front = None, lines[0] == "---"
    for i, l in enumerate(lines[1:] if front else lines, 2 if front else 1):
        if front:
            front = l != "---"
            continue
        m = re.match(r"\s*(`{3,}|~{3,})", l)
        if m:
            if fence is None:
                fence = m.group(1)
            elif l.strip() == fence:
                fence = None
            continue
        if fence is None and len(l) > 100 and not l.lstrip().startswith("|"):
            bad.append(f"{f}:{i}")
sys.exit("\n".join(bad) or 0)
'
```

## The factory's agents name the landing as where a person reads their work

Only putting back "at `/sdlc:ship`" alone, or taking out the landing's name, could fail it.

```sh
for a in builder approver arbiter reviewer-code reviewer-docs reviewer-behaviour reviewer-test reviewer-ui reviewer-ux; do
  grep -qF '/sdlc-factory:land' "plugins/factory/agents/$a.md" || exit 1
  ! tr -s '[:space:]' ' ' < "plugins/factory/agents/$a.md" | grep -qE 'reads (it|your evidence|what you dropped) at `/sdlc:ship`|leave at `/sdlc:ship`|person at `/sdlc:ship`|`/sdlc:ship` (reruns it|reviews the diff|runs them)|and `/sdlc:ship` shows it' || exit 1
done
```
