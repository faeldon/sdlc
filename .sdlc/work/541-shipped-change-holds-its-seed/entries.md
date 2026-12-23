# 541-shipped-change-holds-its-seed — entries

## [2026-12-23-20] [nit] status's Bugs figures should count a shipped, unclosed change's fix as being built

Left undone by 541-shipped-change-holds-its-seed, filed as a nit when it landed: pre-existing: scripts/sdlc.py:15373: `status`'s `■ Bugs` figures still read `a["open"]` alone, so a bug whose fix has shipped but not closed is still counted as open and pointed at `/sdlc:bug`, while Next up now counts it as being built.
See .sdlc/work/541-shipped-change-holds-its-seed/notes.md in its commit.

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 541-shipped-change-holds-its-seed
