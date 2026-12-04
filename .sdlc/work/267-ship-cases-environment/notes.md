# Notes

- [x] The cases' sandbox still has no working `/usr/bin/git` (xcrun's stub is refused the Command → seed: 2026-12-04-61
  Line Tools): a case's scaffold can set neither the session's `PATH` nor the sandbox's read list,
  so every run depends on the session finding a git itself. Worth raising with the `plugin eval`
  harness, or worth a case-side remedy if it ever honours a workspace's settings `env`.
