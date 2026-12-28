# 659-tidy-after-trimmed-reviews — entries

## [2026-12-28-35] [nit] Carry the light listing in train tests that overwrite config.toml whole

Left undone by 659-tidy-after-trimmed-reviews, filed as a nit when it landed: Tests that overwrite `.sdlc/config.toml` whole after `_repo()` (`_commit(root, {".sdlc/config.toml": ...})` and friends) drop the light listing and run at the full depth, as before this change; each could carry the listing too, if the suite is to read light throughout.
See .sdlc/work/659-tidy-after-trimmed-reviews/notes.md in its commit.

Theme: tests
Paths: tests/test_train.py
Cost: M
Value: low
Raised by: 659-tidy-after-trimmed-reviews
