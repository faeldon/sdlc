# 415-landing-follow-ups-ignore-retry-and-behind — entries

## [2026-12-17-12] [nit] filter the gate compare and the acceptance digest through `_unlanded()`

Left undone by 415-landing-follow-ups-ignore-retry-and-behind, filed as a nit when it landed: `factory._tree_hashes()` still counts a path the base ignores in its two other readers: the gate's before/after compare (whether the gate changed the tree) and the build's identity digest for acceptance (`accept_build()`). Neither is the review staleness this change was for, but a gate's ignored output written between the build gate and the landing could still move the digest; filter them through `landing._unlanded()` if a landing is ever seen held on it.
See .sdlc/work/415-landing-follow-ups-ignore-retry-and-behind/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py
Cost: S
Value: low
Raised by: 415-landing-follow-ups-ignore-retry-and-behind

## [2026-12-17-13] [nit] begin moves branches before writing train state, so a crash between the two leaves moved branches and no record of them; record the undo first (see Medium)

Raised by the security review of 415-landing-follow-ups-ignore-retry-and-behind, round 1: plugins/factory/scripts/landing.py:3310: begin moves branches before writing train state, so a crash between the two leaves moved branches and no record of them; record the undo first (see Medium)

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 415-landing-follow-ups-ignore-retry-and-behind (contract)
