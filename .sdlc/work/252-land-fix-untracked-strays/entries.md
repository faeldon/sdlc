# 252-land-fix-untracked-strays — entries

## [2026-12-04-36] [idea] Vouch land-fix's untracked list in the records ledger

Left undone by 252-land-fix-untracked-strays, carried forward when it landed: `build/land-<k>.untracked` sits in the change's folder, where the builder could edit it during its round, and the records ledger doesn't vouch for it. It guards against an accidental stray (a gate run's leftover), not a builder that rewrites the list. Vouching it (`RECORD_GLOBS`) would close that, if it's ever worth it.
See .sdlc/work/252-land-fix-untracked-strays/notes.md in its commit.
Raised 2026-12-04.

## [2026-12-04-37] [idea] Have `_ship_args()` call `_untracked_outside()`

Left undone by 252-land-fix-untracked-strays, carried forward when it landed: `_ship_args()` builds the same "untracked outside the folder and `STATE_FILES`" list inline; it could call `_untracked_outside()`. Left alone: out of this change's scope, and 250 is editing nearby.
See .sdlc/work/252-land-fix-untracked-strays/notes.md in its commit.
Raised 2026-12-04.
