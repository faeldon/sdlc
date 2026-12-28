# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-35] [nit] Carry the light listing in train tests that overwrite config.toml whole

Left undone by 659-tidy-after-trimmed-reviews, filed as a nit when it landed: Tests that overwrite `.sdlc/config.toml` whole after `_repo()` (`_commit(root, {".sdlc/config.toml": ...})` and friends) drop the light listing and run at the full depth, as before this change; each could carry the listing too, if the suite is to read light throughout.
See .sdlc/work/659-tidy-after-trimmed-reviews/notes.md in its commit.

Theme: tests
Paths: tests/test_train.py
Cost: M
Value: low
Raised by: 659-tidy-after-trimmed-reviews

## [2026-12-28-36] [idea] Next up box skips seeds a draft holds

Left undone by 661-register-shows-what-is-free, carried forward when it landed: The drawer's Next up box (`register()`'s `next`, `next_up()`'s `items[0]`) can still name a ready idea or bug a seed draft holds: `items` leaves out only taken nits (the `nits` rule), not a draft's ideas. Out of this change's scope; a later one could skip taken ids in `items` too.
See .sdlc/work/661-register-shows-what-is-free/notes.md in its commit.
Raised 2026-12-28.

## [2026-12-28-37] [bug] A landing that can't reach GitHub closes changes without archiving them, and says nothing

When close starts and GitHub looks unavailable (`gh` not on PATH, or no github.com remote in
`git remote -v`), a base branch with `[archive] target = "github"` treats it as nowhere to archive:
close lands the change and writes a Close commit with no `Closes #N`. The issue stays open at its
first `stage:` label for good. The factory's train never reads close's `archive.kept_because`, so a
landing yes covers the skip unseen, and nothing later notices an open issue whose change has landed.
Fourteen did this between 2026-12-12 and 12-17 (#340–#407), and were closed by hand on 2026-12-28.
To see it: land a change with `gh` off PATH; its Close commit has no `Closes #N` and its issue stays open.

Severity: high
Paths: scripts/closing.py, plugins/factory/scripts/train.py
Theme: landing
