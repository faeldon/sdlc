VERDICT: PASS

The tests cover each requirement and each can fail. I ran the five named tests (`recover_item`, `recover_subject`, `approver_proposes`, `landed_commit_says`) and all passed. The gate record (`build/round-1.gate.md`) is `GATE: PASS` with exit 0. Its 80-line tail shows no pytest count, so I can't quote one.

## Notes

- **Multi-line item** (the intent's 2026-12-04-3): `test_a_recover_item_keeps_the_steps_under_it` fails if the continuation lines are dropped. It asserts the same text in all three places: `land_parts()`'s `recover`, `land_shown()` and the commit's `How to recover:`. The fixture covers a blank line between steps, a nested continuation, a colon-only first line and a one-line item that stays as before.
- **Brace list and glob with a note** (2026-11-23-1): `test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names` checks `recover_subjects()` directly and checks `unrecovered()` with and without the covering item. It also covers unbalanced brackets and nested braces.
- **Unreadable lines and the refusal's wording:** `test_a_recover_item_the_script_cant_read_is_quoted` runs `cmd_land_check` for three cases. These are an unread `- RECOVER:` line, a subject that covers none of the paths (quoted beside all six uncovered paths), and the plain missing-path wording. The old five-path cap is gone, which the `f.sh` case pins.
- **`approver.md`** names the shapes the script now reads. No test pins the doc against the code; that is acceptable.
- **No `checks.md`** exists, and none is needed, because the tests above carry every requirement.
- NIT: tests/test_land.py: the steps fixture and the refusal test have no case for a `- RECOVER:` item whose steps are indented less than the line itself (a dedent edge). The reader would end the item there. {tests S low}
