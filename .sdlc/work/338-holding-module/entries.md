# 338-holding-module — entries

## [2026-12-12-2] [idea] Remove the duplicate SINCE_RE and FENCE_RE bindings in factory.py

Left undone by 338-holding-module, carried forward when it landed: `factory.py` binds `SINCE_RE` and `FENCE_RE` twice each; the later binding is the one in force, which `held_record()` and `_md_spans()` read as `factory.<name>`. Unchanged here (spec, *Never*); worth a seed of its own.
See .sdlc/work/338-holding-module/notes.md in its commit.
Raised 2026-12-12.
