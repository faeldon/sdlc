# 541 — Notes

- [x] `status`'s `■ Bugs` count leaves out a bug an open change fixes, read from `analyze()`'s → dropped: the same fault as the `pre-existing:` item below, which is filed
  `open`, so a bug a shipped change fixes counts as open until its close. Left as it is: the
  intent keeps every other reader of `open` unchanged.

- [x] pre-existing: scripts/sdlc.py:15373: `status`'s `■ Bugs` figures still read `a["open"]` alone, so a bug whose fix has shipped but not closed is still counted as open and pointed at `/sdlc:bug`, while Next up now counts it as being built. → nit: 2026-12-23-20
