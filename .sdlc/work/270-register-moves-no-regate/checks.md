# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The land skill quotes the register-move clause in its question

The skill's Step 2 quotes the script's question as text no test reads, so only an edit taking the
clause out could fail this (R7).

```sh
rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md
```
