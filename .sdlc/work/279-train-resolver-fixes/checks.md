# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The resolver's and the builder's briefs say to edit with the Edit tool, never sed -i

Each brief gains one sentence, which only an edit taking it out again could remove.

```sh
grep -q 'Edit with the Edit tool, never `sed -i`' plugins/factory/agents/resolver.md && grep -q 'Edit files with the Edit tool, never `sed -i`' plugins/factory/agents/builder.md
```
