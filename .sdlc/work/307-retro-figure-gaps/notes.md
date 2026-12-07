# Notes

- [x] A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory now gets
  its drift too (round 3, D1: `sdlc.with_hand_spec()` falls back whenever `spec_counts()` has
  no writer, keeping the run's own fields).
- [x] `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer → dropped: a rare miscount that the spec's design already states, and core can't run the factory's placeholder pass to fix it
  holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who
  re-ticks such a line with autopilot's same answer reads as `overturned`. Rare, and stated in
  the spec's design; a fix would compare after the same placeholder pass, which core can't run.
