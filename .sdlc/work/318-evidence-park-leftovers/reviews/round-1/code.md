VERDICT: PASS

I found no Critical or Required issues. All three outcomes in the intent have code and a test.

- **Linked path:** both `_through_links()` copies now mark by the leading part. A directly written path is still marked textually by `_marked()` first, so the linked and direct forms now read alike. A path that leaves the checkout through `..` stays as written.
- **Park notes:** both `read_park()` copies drop control characters from `NOTE` lines.
- **Tampered note:** the new test covers the two-line case.

## Notes

- NIT: plugins/factory/scripts/factory.py:4841: `_through_links()`'s docstring still opens with "each absolute path that resolves under the main checkout" and ends "One that resolves elsewhere … is left", but `.venv/bin/python` resolves elsewhere and is now marked. `_placeholders()` and both copies in `scripts/factory_records.py` use the same wording. Say "whose leading part reaches the checkout" and "one with no such part is left". {docs S low}
- NIT: tests/test_hand_gate.py:316: the new test links only to the checkout's parent, so nothing in it covers the plan's "or a place under it" case, a link straight into a subfolder of the checkout. Add that shape so narrowing the match to the checkout root alone would fail. {tests S low}

**Done well:** the `..` guard is a small, careful rule, and the test would fail without it because the result would read `<path-to-clone>/..`. The two-line note test fills a real gap: the builder reports that it fails when the condition is loosened to `bool(old)`, while the older test still passes. I didn't repeat that mutation, since I change no files.

**Checks run:**
- `test_a_linked_path_to_an_in_checkout_symlink_is_marked`, `test_a_main_checkout_through_a_symlink_is_marked` and `test_a_two_line_note_with_one_line_deleted_stays_unvouched`: 3 passed.
- A `-k "symlink or placeholders"` selection over `tests/test_hand_gate.py` and `tests/test_modules.py`: 3 passed.
- I read the gate record (`build/round-1.gate.md`, PASS). It shows no test count in its last 80 lines. I did not run the gate.
