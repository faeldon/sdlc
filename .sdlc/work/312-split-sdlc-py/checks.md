# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## sdlc.py is at least 600 lines smaller (R13)

Only putting the moved code back would bring the net deletions under 600.

```sh
git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py | awk '{ n = $2 - $1 } END { exit !(n >= 600) }'
```

## Nothing outside the scripts, the tests and the two docs changed (R14)

Only an edit to one of these paths, which the change never makes, could fail it.

```sh
git diff --quiet "$(git merge-base HEAD main)" -- hooks/ skills/ plugins/ scripts/trackers/ defaults/ templates/ guide/ .sdlc/config.toml docs/REFERENCE.md .claude-plugin/
```
