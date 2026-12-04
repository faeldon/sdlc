---
id: 279
slug: train-resolver-fixes
tier: 1
impact: patch
stage: shipped
created: 2026-12-04
opened: 2026-12-04T13:04Z
updated: 2026-12-05
shipped: 2026-12-05
idea:
depends_on:
fixes: [2026-12-04-59, 2026-12-04-60]
serves: [O6]
origin: self
---

# 279 — A train's resolver leaves no stray files, and a fixed refusal lets the train go on

## Problem

Two faults stopped the 261–268 landing train on 2026-12-04 and cost 262 its place in it.

"The train's resolver (`agent <NNN> --task train-resolve`) resolved 262-reconsider-note-clears's
stacking conflict in `scripts/factory_records.py` and `tests/test_modules.py` correctly, but
edited them with `sed -i -E …`. BSD `sed` on macOS reads `-E` after `-i` as the backup suffix, so
it left `scripts/factory_records.py-E` and `tests/test_modules.py-E` beside the real files. The
resolution check then refused it." (bug 2026-12-04-59)

"When a landing command refuses a change in a train, `_train_fail()`
(`plugins/factory/scripts/landing.py`) sets the change's `failed`, and the next reading names
`eject`. The refusal for a resolution that strayed says 'undo those edits …, then factory.py
resolve <NNN> --continue, or eject <NNN> from the train'. After the stray files were removed and
`resolve 262 --continue` finished the rebase cleanly, `train` still read `next: eject` with the
old reason: nothing but `train --eject` clears `failed`." (bug 2026-12-04-60) So 262, a correct
change with a correct resolution, was ejected.

## Outcome

- The resolver's and the builder's briefs (`plugins/factory/agents/resolver.md`, `builder.md`)
  say to edit files with the Edit tool, never `sed -i`.
- A resolution check that finds only a sed backup (`<conflicted file>-E`, `-e`, `.bak` beside a
  conflicted file) says so in its refusal, naming the backups to delete.
- A change's `failed` clears when the step it failed on later succeeds (a `resolve --continue`
  that finishes, a rerun `commit` that lands), so the train's next reading goes on; a refusal
  names only ways on that work.
- Tests: a resolution with a `-E` backup is refused naming it; after removing it and `resolve
  --continue`, `train` names the next step, not `eject`.
- **Moves O6:** a landing stops for its person only for what needs them, and the way on it names
  works.

## Approach

- One sentence in each brief.
- In `landing.py`, where a stray path is refused, recognise a backup of a conflicted file and say
  so; where `resolve --continue` (and a rerun commit) succeeds for a train change, clear its
  `failed` and write the train.
- Tests in `tests/test_train.py`.

## Constraints

- `landing.py` is `[review] sensitive`: full depth.
- The train's state stays in the git common dir; no agent edits it.
- An ejection the person chose is never undone by a later success.

## Open questions

- Should the script delete a recognised sed backup itself, or only name it?
