# 761-a-landing-knows-what-was-reviewed-and-what-moved — entries

## [2026-12-31-30] [idea] A landing's own resolve task tells the resolver about a split file and deleted file

Left undone by 761-a-landing-knows-what-was-reviewed-and-what-moved, carried forward when it landed: A landing's own `resolve` task (outside a train) still tells the resolver nothing about a split file: only `train-resolve` and `train.py`'s `--continue` fence read `split_sides()`, as only they read `deleted_sides()`.
See .sdlc/work/761-a-landing-knows-what-was-reviewed-and-what-moved/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-31] [idea] A put-back change signals a hand edit to any path after its landing commit

Left undone by 761-a-landing-knows-what-was-reviewed-and-what-moved, carried forward when it landed: On a change a train put back, `patch_unreviewed()` still reads only the paths its unamended patch rounds changed: a hand edit to another path after the landing commit is no signal there, as before this change.
See .sdlc/work/761-a-landing-knows-what-was-reviewed-and-what-moved/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-32] [nit] `_hashes_at()` hashes cleaned blobs while snapshots hash checked-out bytes, so a host with eol or LFS filters never clears a reviewed round; say so in its docstring or hash both sides the same way

Raised by the security review of 761-a-landing-knows-what-was-reviewed-and-what-moved, round 1: plugins/factory/scripts/landing.py:1249: `_hashes_at()` hashes cleaned blobs while snapshots hash checked-out bytes, so a host with eol or LFS filters never clears a reviewed round; say so in its docstring or hash both sides the same way

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 761-a-landing-knows-what-was-reviewed-and-what-moved (contract)
