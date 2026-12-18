# Notes

- [x] Tests that assert a short word is absent from a builder prompt can fail on the worktree's own name, because the prompt carries the script's path (`check_line()`). In round 1, `test_rework_hands_the_builder_its_cheap_nits` matched `later` in `…-moves-later`. Other `not in prompt` assertions could be swept for the same fragility. → seed: 2026-12-18-12
