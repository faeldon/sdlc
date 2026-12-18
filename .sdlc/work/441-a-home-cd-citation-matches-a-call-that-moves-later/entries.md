# 441-a-home-cd-citation-matches-a-call-that-moves-later — entries

## [2026-12-18-12] [idea] Sweep `not in prompt` test assertions for worktree-name fragility. Any later change whose slug contains the asserted word would fail the gate, so it is kept as a seed and not a nit.

Left undone by 441-a-home-cd-citation-matches-a-call-that-moves-later, carried forward when it landed: Tests that assert a short word is absent from a builder prompt can fail on the worktree's own name, because the prompt carries the script's path (`check_line()`). In round 1, `test_rework_hands_the_builder_its_cheap_nits` matched `later` in `…-moves-later`. Other `not in prompt` assertions could be swept for the same fragility.
See .sdlc/work/441-a-home-cd-citation-matches-a-call-that-moves-later/notes.md in its commit.
Raised 2026-12-18.
