Every place that hands off a factory change now points to `/sdlc-factory:land`. `/sdlc:ship` is named only for a change land refuses, and a new test fails if any of them goes back to saying "ready to ship". Nothing is committed.

The new test failed before the rewording and passes now. The whole `tests/test_skills.py` passes (508), as do the docs-reading tests (147). Ruff check and format are clean on the two Python files I changed.

**What I wrote first.** `plan.md` for this Tier 1 change, since it touches more than a couple of files.

**What I reworded:**
- **Build skill description:** a change now "ends … ready for the person to land with /sdlc-factory:land". The "Not for" clause now reads "Not for committing or landing (/sdlc-factory:land, which the person runs, or /sdlc:ship by hand only for a change land refuses)". It is still over 80 characters and still says when not to use the skill.
- **Decide skill:** the stage-test refusal now says "ready to land". The `ship` outcome now reads "`/sdlc-factory:land`, from the main checkout; `/sdlc:ship NNN` from its worktree only for a change land refuses."
- **Factory README:**
  - The `ready` paragraph now says "the changes ready to land and their order". The intent placed it at line 752; it is now at 836.
  - The overview diagram now ends in `/sdlc-factory:land`, with ship by hand only for what it refuses.
  - The approvals bullet now names land first.
- **Root README:** the factory bullet now reads "you land them with `/sdlc-factory:land`, one or a batch at once, and ship by hand with `/sdlc:ship` only a change it refuses".
- **`factory.py`:** `ready`'s help text is now "the changes ready to land, in the order to land them", and `cmd_ready`'s docstring was reworded to match. The command's name and output are unchanged.
- **Two places the intent didn't name**, which had the same wording:
  - the land skill's description now says "factory changes that are ready to land";
  - the status skill now says an escalated change with every question answered "is ready to land".

**The test.** `test_no_factory_hand_off_says_ready_to_ship` checks those seven files. None may say "ready to ship", "ready for the person to ship" or "order to ship them", wherever a line breaks. The build description and the root README's factory bullet must name `/sdlc-factory:land` before `/sdlc:ship`.

**Left in `notes.md`:**
- The factory's agent prompts still say a person reads their work "at `/sdlc:ship`". They describe where work is read, not a hand-off, so I left them.
- The root README's "have the factory build a change and ship it yourself" paragraph describes mixing the two ways of building, so I left it too.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_skills.py -q -n auto
$ uv run --group dev pytest tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py -q -n auto
$ uv run --group dev ruff check tests/test_skills.py plugins/factory/scripts/factory.py && uv run --group dev ruff format --check tests/test_skills.py plugins/factory/scripts/factory.py
$ uv run --group dev pytest tests/test_skills.py::test_no_factory_hand_off_says_ready_to_ship tests/test_skills.py::test_the_build_report_names_land_before_ship -q && git status --short
