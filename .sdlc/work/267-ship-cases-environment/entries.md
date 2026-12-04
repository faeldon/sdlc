# 267-ship-cases-environment — entries

## [2026-12-04-61] [idea] Raise the cases sandbox's missing git with the plugin eval harness

Left undone by 267-ship-cases-environment, carried forward when it landed: The cases' sandbox still has no working `/usr/bin/git` (xcrun's stub is refused the Command Line Tools): a case's scaffold can set neither the session's `PATH` nor the sandbox's read list, so every run depends on the session finding a git itself. Worth raising with the `plugin eval` harness, or worth a case-side remedy if it ever honours a workspace's settings `env`.
See .sdlc/work/267-ship-cases-environment/notes.md in its commit.
Raised 2026-12-04.
