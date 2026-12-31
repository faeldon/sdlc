# 789-a-patch-round-owns-only-its-own-edits — entries

## [2026-12-31-65] [idea] Let a later new-style patch round win a path over an earlier legacy round that has no DONE-TREE

Left undone by 789-a-patch-round-owns-only-its-own-edits, carried forward when it landed: code: plugins/factory/scripts/landing.py:3906: The rule that a path two rounds own goes to the later one (R5) only covers rounds that have an end tree. A round recorded before 789 (no `DONE-TREE`) keeps every path in its diff, even ones a later new-style round also owns. `newest` is built from `sorted(ends)` alone and only `ends` rounds get filtered. Fix: include legacy rounds in the `newest` computation, so the later round wins for every owned path. Failure scenario: Legacy round 1 (no DONE-TREE) and new round 2 both changed b.py and are both unamended. `_amend_patch` stages b.py for round 1, so round 2's content goes into round 1's amend and its `Patched (patch-1)` paragraph. Round 2's `.amended` record then names b.py again. (minor: this is real, but it only arises while old and new rounds are both waiting to be amended. R8 asks for such a round to read as before, and it did claim the path before. The content still lands; only which round's Patched paragraph names it is off.)
See .sdlc/work/789-a-patch-round-owns-only-its-own-edits/notes.md in its commit.
Raised 2026-12-31.
