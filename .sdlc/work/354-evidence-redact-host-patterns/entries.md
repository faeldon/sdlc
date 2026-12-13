# 354-evidence-redact-host-patterns — entries

## [2026-12-13-11] [idea] Redact a host's [evidence] redact patterns in filed replies too

Left undone by 354-evidence-redact-host-patterns, carried forward when it landed: A reply (`build/round-N.md`, a behaviour check) is filed through `_placeholders()` but not `[evidence] redact`, so a citation holding a host's pattern stays in the committed reply; it can be edited by hand, unlike the record. Redacting filed replies too (in `_defused()`'s path, with `forbidden_lines()` naming the host's matches before approve) would close it; see the build's `[default]` decision.
See .sdlc/work/354-evidence-redact-host-patterns/notes.md in its commit.
Raised 2026-12-13.
