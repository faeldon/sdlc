# Notes

## The closed card's left-out names (2026-12-28-25)

The seed's premise doesn't hold on the code as 651 left it: `_record_land()` carries the round's
`LEFT-OUT:` lines into every later step of the same landing round, `close` included, and the board
reads them from that record until close removes the folder (no card outlives the close). 651's own
tests pin both halves (`test_land.py`, the `_record_land(tree, folder, "close")` assertion;
`test_board.py::test_a_landing_card_names_the_review_it_left_out`). This change adds the
end-to-end test the Outcome asks for, driven through the factory's own writers
(`record_left_out()` then `_record_land(..., "close")`), and no code: the test goes red when the
keep in `_record_land()` is broken.

## The several-reviewer wording

Since 651 R9 at most one reviewer is ever skippable (`light_reviewers()` adds only `behaviour`
past the floor; a host's own list makes none skippable), so `skills/build/SKILL.md` quotes the
singular form alone: a note for several pushed the skill past its byte budget for a case no config
reaches. The script keeps the several form, as `skip_part()` does, pinned by
`test_the_build_question_names_one_skippable_reviewer_singly`.

## The train fixtures

Seven of the 13 tests that went red on the flip relied on the config's shape, not its depth:
they append `round_check = "true"` to `.sdlc/config.toml`, which landed under the light listing's
`[review]` once it came last. `_repo()` now writes the listing before `[commands]`, so they pass
at the light depth unchanged. Three append a `[review]` table of their own (`_sensitive_bad()`,
two `_of_two(config=...)` tests) and take `light=False`, their own list setting the depth. Three
need every reviewer at the full depth (a resolved conflict's landing round, `set(REVIEWED)`) and
pass `light=False`.

- [x] Tests that overwrite `.sdlc/config.toml` whole after `_repo()` (`_commit(root, {".sdlc/config.toml": ...})` → nit: 2026-12-28-35
  and friends) drop the light listing and run at the full depth, as before this change; each could
  carry the listing too, if the suite is to read light throughout.
