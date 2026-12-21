VERDICT: PASS

I ran the spec's end-to-end path through the tests (22 passed). The three kept changes from last round are in, and nothing needs rework.

- **`−` side and multiples:** `test_land_check_names_a_line_gone_and_one_changed` asserts the exact `0 added, 1 gone` line and the `  − Shown at landing: …` line. It also asserts a reworded note as `1 added, 1 gone`. `test_two_copies_of_an_item_count_as_two` asserts that two copies reduced to one is one gone, and one copy grown to three is two added.
- **Record entry missing `lines`:** `test_a_broken_shown_record_is_a_warning_never_a_refusal` now includes entries with no `lines` and entries that aren't dicts. `read_shown` already checks each entry (`entry()` requires `asked` and `lines`). The test pins that it returns none plus a warning, with exit 0 from `land-check`.
- **AGENTS.md:** the "Writes before a WAIT" paragraph now has a pointer for `land-check --asking`, naming `write_shown()` and the refusals in an agent's session and under autopilot. The "read-only reading" sentence now says "read-only but under `--asking`".

## Notes
- **`checks.md`:** its one check is "The docs name the landing's shown record". It greps for `sdlc-factory-land-shown` in the factory README, for ``land-check`'s `preview` `` in AGENTS.md, and for the absence of the old ``land-check`'s `shown`), and as text`` wording. I expect it to exit 0, because the README and AGENTS.md hold those strings. As a read-only check of the docs I ran the same grep chain once, and it exited 0. It is not run through `accept`.
- **Gate:** the gate record for this round, `build/round-2.gate.md`, shows PASS. I didn't run the suite again.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_land.py -k "shown or gone or two_copies or asking or changed or preview or single_line"
```
