I made both fixes the reviewers kept, in `plugins/factory/README.md`. All 542 tests in the factory docs, feature map and skills test files pass after the edit.

- **docs, README.md:60:** the diagram now quotes `READY or ESCALATE → "ready to land"`. The new wording is the same length, so the diagram's columns still line up.
- **docs, README.md:72:** it now says "the supervisor says it's ready to land" and "the order to land them". The closing "The supervisor never ships: you land them." stays as the reviewer suggested.

I also updated the line in `notes.md`. It no longer lists README lines 60 and 72. It still lists one more "ready to ship" at README line 752, which describes the `factory.py ready` command (its own help text says "ready to ship"). The note also still lists the build skill's `description`, the decide skill (line 45) and the root `README.md` (line 171).

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_skills.py
