I've dealt with all three kept changes and both nits. I added three tests and widened one existing test. The 13 tests this change owns pass. So do `test_modules`, `test_feature_map`, `test_nothing_local` and `test_skills` (776 between them), ruff, and the `checks.md` check. I didn't run the full suite; the gate runs it on this round. Nothing is committed.

The security nit was a real bug. A record entry that wasn't a dict crashed `read_shown()` with an `AttributeError` instead of coming back as a warning, as R8 requires. The widened test went red on that before the fix, and it now checks the type first.

## Kept changes

- **No test for the `−` side or for repeated items.** Two new tests:
  - `test_land_check_names_a_line_gone_and_one_changed` runs `--asking` and removes a `- SHOWN:` note. The next question must say `0 added, 1 gone` with `  − Shown at landing: a test may flake`. It then rewords a note and expects `1 added, 1 gone` with one `+` line and one `−` line.
  - `test_two_copies_of_an_item_count_as_two` checks that an item shown twice and now once counts as one gone, and shown once and now three times counts as two added. It calls `shown_changes()` directly: `shown_items()` drops a repeated `- SHOWN:` note, so no real block can hold two of them.
- **An entry missing `lines`.** `test_a_broken_shown_record_is_a_warning_never_a_refusal` now also covers a record with the right top-level keys whose entry has no `lines`, and one whose entry isn't a dict. It checks `read_shown()` directly: no record and a warning. Then it checks that `land-check` exits 0 with a warning.
- **The AGENTS.md pointer.** After "the three writes made with no WAIT", one sentence now names `land-check --asking`. It says the command runs once in the land skill's Step 2, records what the question shows in the git common dir, and is refused in an agent's session and under autopilot. The "three writes" wording stays, because `test_modules.py` checks for it. At line ~347, "a read-only reading" now says "read-only but under `--asking`".

## Nits

- **`SINGLE_LINE_RE` falling out of step with `land_blocks()`.** New test `test_every_single_line_land_blocks_writes_is_an_item_of_its_own`. It builds a block with every one-line part, checks their labels against the expected list, and checks each becomes its own item. A new one-line part in `land_blocks()` fails the label list.
- **The `entry()` guard order.** Fixed as described above.

## Proving each test can fail

I broke the code for each, saw the test fail on its assertion, restored the code, and reran it green:

| Break | Test that failed |
|---|---|
| `entry()` checks `asked` only | `test_a_broken_shown_record_is_a_warning_never_a_refusal`: `read_shown()` returned the record with no `lines` |
| `gone` forced to `[]` | `test_land_check_names_a_line_gone_and_one_changed`: read `unchanged` |
| `Counter(set(...))` in place of `Counter(...)` | `test_two_copies_of_an_item_count_as_two`: read `unchanged`, not `0 added, 1 gone` |
| `Host's probe` dropped from `SINGLE_LINE_RE` | `test_every_single_line_land_blocks_writes_is_an_item_of_its_own`: the probe line was glued onto the cases item |

`plan.md` now lists the new tests and the wider R8 cases. Nothing was added to `notes.md`. No new decisions. Round 1's two `[default: spec]` decisions still stand. `- UNTESTABLE: none`

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py -k "without_asking or terms_are_the_same or broken_shown or asking_records or keeps_each_change or line_gained or joined_and or leads_with or carries_its_parts_head or refused_to_an_agent or gone_and_one_changed or two_copies or every_single_line"
$ uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
$ grep -q "sdlc-factory-land-shown" plugins/factory/README.md && grep -q "land-check\`'s \`preview\`" AGENTS.md && ! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md
```
