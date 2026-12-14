I made the one kept change. The `gates.mix` passage in `docs/REFERENCE.md`'s *Retrospectives* section now uses the reviewer's wording:

- **`mix` true:** no class moved as far the same way, so the machine mix made the trend.
- **`mix` null:** no class ran in both windows, so it can't be told whether the mix made it.
- **`mix` false:** otherwise.
- **Shares:** every note carries each window's `shares`, which the report prints unless `mix` is false.

This round touched only that one doc, so I didn't rerun the code tests or the full suite. I reran the checks that read the docs:
- **Acceptance check:** the `checks.md` check passes, so the line's documentation in all three places still holds, including `gates.mix` in *Retrospectives*.
- **Doc guards:** the feature-map and local-names tests pass, 18 of 18.

Nothing is committed and nothing is left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ sh -c "$(awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/372-record-the-machine/checks.md)"
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
