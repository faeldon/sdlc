# 581-landing-yes-covers-patch-rounds — entries

## [2026-12-26-25] [idea] patch-mend for a train round's unreadable arbiter verified.md

Left undone by 581-landing-yes-covers-patch-rounds, carried forward when it landed: A train round whose arbiter writes a `verified.md` the script can't read stops the train (`cause` `patch`) rather than mending it once, as a landing round's `mend` does. A `patch-mend` for the arbiter's own reply would keep the train going.
See .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-26] [idea] move the land skill's commit-bullet dispositions to a side file

Left undone by 581-landing-yes-covers-patch-rounds, carried forward when it landed: The land skill sits at 32,992 of its 33,000 bytes: the next addition to Step 3 needs another side file, or the `commit` bullet's disposition list moved to one.
See .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-27] [nit] D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip".

Raised by the code review of 581-landing-yes-covers-patch-rounds, round 2: plugins/factory/scripts/train.py:451: D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip". This is still an open default. Tick D1, or amend the spec when the change lands.

Theme: docs
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 581-landing-yes-covers-patch-rounds (correctness)
