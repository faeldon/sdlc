# 385-git-reads-memo — entries

## [2026-12-15-13] [nit] Read the git common dir through sdlc.git_common_dir() in closing.py and board.py

Left undone by 385-git-reads-memo, filed as a nit when it landed: `closing.py`'s `_lock_path()` and `board.py` read `--git-common-dir` themselves rather than through `sdlc.git_common_dir()`; R9 named `sdlc.py` alone. Cheap to route through it.
See .sdlc/work/385-git-reads-memo/notes.md in its commit.

Theme: robustness
Paths: scripts/closing.py, scripts/board.py
Cost: S
Value: low
Raised by: 385-git-reads-memo
