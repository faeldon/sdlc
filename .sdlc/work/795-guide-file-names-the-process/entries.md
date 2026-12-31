# 795-guide-file-names-the-process — entries

## [2026-12-31-63] [nit] uninstall's mentions should also read guide_passage()'s present

Left undone by 795-guide-file-names-the-process, filed as a nit when it landed: Uninstall lists mentions from `docs.policy` and `docs.context` alone (R9 as written), so a passage setup put in a guide a `CLAUDE.md` only imports (`docs/GUIDE.md`, R3's step 3) is never listed. Reading `guide_passage()`'s `present` too would close it.
See .sdlc/work/795-guide-file-names-the-process/notes.md in its commit.

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 795-guide-file-names-the-process

## [2026-12-31-64] [nit] uninstall's `mentions` reads only `docs.policy` and `docs.context`, so a passage in an imported guide such as `docs/GUIDE.md` is never listed.

Raised by the code review of 795-guide-file-names-the-process, round 1: scripts/sdlc.py:17975: uninstall's `mentions` reads only `docs.policy` and `docs.context`, so a passage in an imported guide such as `docs/GUIDE.md` is never listed. The builder already flagged this in `notes.md`. Reading `guide_passage()`'s `present` and `target` would close it.

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 795-guide-file-names-the-process (correctness)
