# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The orienting prompt

R16: the prompt exists with its two parts, its note names the duty and where running the agents
stays, both skills name it, and the README calls it the prompt a session reads; only a revert of
the file or the wording could fail it.

```sh
test -f plugins/factory/prompts/orienting.md &&
grep -qx "## Reading and judging" plugins/factory/prompts/orienting.md &&
grep -qx "## The person's session" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'keeping the person oriented' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'the build and land skills' &&
grep -qF 'prompts/orienting.md' plugins/factory/skills/build/SKILL.md &&
grep -qF 'prompts/orienting.md' plugins/factory/skills/land/SKILL.md &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'the first prompt a session reads'
```

## What to read

R17: the reads the supervisor makes, and `status` as one input, its pick its own; only a revert of
the wording could fail it.

```sh
grep -qx "### What to read" plugins/factory/prompts/orienting.md &&
grep -qF '`sdlc.py status`' plugins/factory/prompts/orienting.md &&
grep -qF '`factory.py sweep`' plugins/factory/prompts/orienting.md &&
grep -qF '`factory.py train`' plugins/factory/prompts/orienting.md &&
grep -qF '`factory.py instruct --list`' plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "follow each instruction's own how-to-check words" &&
grep -qx "### Status is one input" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF '`status` is one input, never the answer' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "doesn't explain where its pick differs"
```

## Counted and read

R18: a count kept apart from the supervisor's own reading, which says where and when; only a
revert of the wording could fail it.

```sh
grep -qx "### Counted and read" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'what a command counted' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'where it read it and when'
```

## The order of picks

R19: the seven picks, each with its number, so the order is checked; only a revert of the list
could fail it.

```sh
grep -qx "### The order of picks" plugins/factory/prompts/orienting.md &&
grep -q "^1\. An answer the person owes" plugins/factory/prompts/orienting.md &&
grep -q "^2\. A step only the person can run" plugins/factory/prompts/orienting.md &&
grep -q "^3\. Landing" plugins/factory/prompts/orienting.md &&
grep -q "^4\. A bug that blocks a lane" plugins/factory/prompts/orienting.md &&
grep -q "^5\. The next seed that serves a ranked instruction" plugins/factory/prompts/orienting.md &&
grep -q "^6\. Outside work" plugins/factory/prompts/orienting.md &&
grep -q "^7\. Releases" plugins/factory/prompts/orienting.md
```

## Landing now or waiting

R20: what the landing judgment weighs, and that the scripts give facts, never a pick; only a revert
of the wording could fail it.

```sh
grep -qx "### Landing now or waiting" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF "the host's deploy and cleanup" &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF "the change's nature" &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'what waits on it' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'where they really are' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'landing gate' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF "the machine's load" &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'whether the person is leaving' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'never a forecast or a rule'
```

## Noise to filter

R21: a repeated note said once, a long preview summarized with its file named; only a revert of
the wording could fail it.

```sh
grep -qx "### Noise to filter" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'repeated version note' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'once a session' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'the full file named'
```

## When to update

R22: the triggers, never polling, and the one-line form with its example; only a revert of the
wording could fail it.

```sh
grep -qx "### When to update" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'an agent, gate, check or train ends' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'filed, decided or answered' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'the person asks' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'never by polling' &&
grep -qx "### When nothing changed" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'one line, never the list again' &&
grep -qF '"Nothing needs you; ' plugins/factory/prompts/orienting.md
```

## The update

R23: the update's three parts and the example in the intent's shape, a count apart from a reading;
only a revert of the wording could fail it.

```sh
grep -qx "### The update" plugins/factory/prompts/orienting.md &&
grep -qF '**Focus.**' plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'ticked once, then gone' &&
grep -qF '**Where things stand.**' plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'three to six bullets' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'or none' &&
grep -qF '**Next for you.**' plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'carries `!` before it' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'shown ticked once, then dropped' &&
grep -qx "Focus" plugins/factory/prompts/orienting.md &&
grep -qx "Where things stand" plugins/factory/prompts/orienting.md &&
grep -qx "Next for you" plugins/factory/prompts/orienting.md &&
grep -q "^- \[ \] S4 .*(counted)$" plugins/factory/prompts/orienting.md &&
grep -q "read 10:40)$" plugins/factory/prompts/orienting.md &&
grep -qF '`! ./deploy.sh 011`' plugins/factory/prompts/orienting.md
```

## Standing instructions

R24: an unranked line applied as written, named only when it changes a pick, never listed every
time; only a revert of the wording could fail it.

```sh
grep -qx "### Standing instructions" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'applied as written' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'only when it changes what the supervisor does' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF '"not deploying the docs site: S1"' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'never listed in every update' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'The board and `instruct --list` show them all'
```

## How to check

R25: the how-to-check drafted, shown and followed, naming anything, nothing guarding it; only a
revert of the wording could fail it.

```sh
grep -qx "### How to check" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'drafts its how-to-check words from what the repo already has' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'shows them to the person' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'At each update it follows them' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'outside the repo included' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'Nothing guards what it runs or reads' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'the person allows a write outside the repo'
```

## Recording instructions

R26: recorded on the person's words, behind a question, done and ranked only by the person; only
a revert of the wording could fail it.

```sh
grep -qx "### Recording instructions" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "only on the person's words" &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'behind its own question' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'only the person marks one done' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'the supervisor may propose it' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'through `instruct --set`'
```

## Claude Code's own features

R27: `/goal` and `/loop` optional and the person's, the task list unused, checkboxes for Next for
you; only a revert of the wording could fail it.

```sh
grep -qx "### Claude Code's own features" plugins/factory/prompts/orienting.md &&
grep -qF '`/goal`' plugins/factory/prompts/orienting.md &&
grep -qF '`/loop`' plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "both optional, both the person's to start" &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'task list is not used' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "it is off on current models, and it isn't a record" &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'markdown checkboxes render *Next for you*'
```

## After a summary

R28: the file is read again after a context summary, with the hook's open instructions; only a
revert of the wording could fail it.

```sh
grep -qx "### After a summary" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'read this file again' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'with the open instructions the factory' &&
grep -qF '`instruct --hook`' plugins/factory/prompts/orienting.md
```

## The docs say the new instruct

R29: no doc or factory skill still gives the old `--until` or `--points` form, the README and the
reference name `--set` and `--rank`, and AGENTS.md and the README name the `compact` hook and
`instruct --hook`; only a revert of the wording could fail it.

```sh
! tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'instruct --names <ids> --until' &&
! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'instruct --names <ids> --until' &&
! tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'instruct --names <ids> --until' &&
! tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'instruct --names <ids> --until' &&
! grep -rqF 'instruct --names <ids> --until' plugins/factory/skills &&
! grep -rqF -- '--points <pointer>' AGENTS.md docs/REFERENCE.md docs/FEATURES.md plugins/factory/README.md plugins/factory/skills &&
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'instruct --set S<n>' &&
grep -qF -- '--rank' plugins/factory/README.md &&
tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'instruct --set S<n>' &&
grep -qF -- '--rank' docs/REFERENCE.md &&
grep -qF '`compact` matcher' AGENTS.md &&
grep -qF 'instruct --hook' AGENTS.md &&
grep -qF '`compact` matcher' plugins/factory/README.md &&
grep -qF 'instruct --hook' plugins/factory/README.md
```

## One change or several

R30 (added by D2): beside the landing judgment, the judgment of whether work is one change or
several before a seed is filed or an intent drafted; only a revert of the wording could fail it.

```sh
grep -qx "### One change or several" plugins/factory/prompts/orienting.md &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'before filing a seed or drafting an intent' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'pass or fail together' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'only where' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'open calls' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'contract or sensitive-path risk' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF "need for the person's eyes at landing" &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'hold the others back' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qiF 'size alone is never a reason' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'small related parts' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'stay grouped' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'joins what was split back into one train' &&
tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF 'costs reviews and stops but not gates'
```
