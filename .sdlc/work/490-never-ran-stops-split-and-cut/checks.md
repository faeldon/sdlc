# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The behaviour check cites only its own calls

R11: the prompt's three rules are prose an agent reads, which no test of the code could show;
only an edit that took them out fails this.

```sh
f=plugins/factory/agents/reviewer-behaviour.md
tr -s '[:space:]' ' ' < "$f" | grep -qF '`## Evidence` holds only calls this session made, each copied from the call as it was sent' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'never a command composed for the person, such as a `cd <path-to-clone> && …` line, a script you didn' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'or a pipe or a flag added after the run' &&
tr -s '[:space:]' ' ' < "$f" | grep -qF 'A command for the person to try goes under `## Notes`, with no `$ `'
```

## The never-ran record and the chain reading are documented

R14: each doc names the new record and the reading; only an edit that took the lines out fails
this.

```sh
grep -qF '`never_ran`' docs/REFERENCE.md &&
grep -qF '`by_shape`' docs/REFERENCE.md &&
grep -qF '`unshaped`' docs/REFERENCE.md &&
grep -qF 'runs/never-ran.jsonl' docs/RETRO-SCORECARD.md &&
grep -qF 'runs/never-ran.jsonl' plugins/factory/README.md &&
grep -qF 'A chain read as its commands (490 R8)' plugins/factory/scripts/evidence.py &&
grep -qF 'Never-ran shapes (490 R1, R6)' plugins/factory/scripts/evidence.py
```
