# 617-release-paths-stay-literal — entries

Retire 2026-12-26-46: taken in by 617-release-paths-stay-literal

## [2026-12-27-4] [nit] give `_git_call()` the same stderr handling as `_git()`

Left undone by 617-release-paths-stay-literal, filed as a nit when it landed: `plugins/factory/scripts/factory.py`'s `_git_call()` decodes git's stderr strictly as `_git()` did. It is on no release path, so the intent's open question leaves it out here. It could take the same fix if one of its callers ever passes a name that isn't UTF-8.
See .sdlc/work/617-release-paths-stay-literal/notes.md in its commit.

Theme: code
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 617-release-paths-stay-literal
