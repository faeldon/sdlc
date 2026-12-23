VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:496: the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id. So `1. **R1. Saving.** Keeps a draft.` no longer counts as an `R<n>` item, although `REQ_ITEM_RE` reads it.
  - **Effect:** a section of such lines now reads as plain (`prefix '1.'`, `plain True`); I ran this. It no longer reads as it did before, which the intent's constraint requires. A `change` would replace the bold `R1.` label with the person's words. Where the list number and the id differ (`3. **R7. Title.**`), the requirement is read as `R3`.
  - **Fix:** make any line `REQ_ITEM_RE` matches rule out the plain reading, for example by also testing `REQ_ITEM_RE.match` in `_plain_section()`, with the same indentation handling.
  - **Keep the last fix holding:** `_plain_words()` must also take the unclosed `**R<n>.` off an edit's words, keeping the `**` (`**R2. The list** reads` → `**The list** reads`). Otherwise those words would make the plain list read as an `R<n>` one again.
  - **Tests:** add `"1. **R1. Saving.** "` to `test_a_plain_list_beside_an_id_is_no_requirement`, and `**R2. The list** reads well.` to `test_no_words_an_edit_writes_unread_a_plain_list`.

## Notes

- **Kept changes:** both of last round's changes were made.
  - Words that open with `R2 (…)` or `**R2 (…)**` no longer empty a plain spec through change or add.
  - Indented wrapped lines opening with an id are now read as their item's own text.
- **Done well:** `REQ_LABEL` is shared by the section reading and the word stripping, so the two stay consistent. The new tests check the ids and each edited item's full text.
- **What I ran:**
  - `uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py -k "plain or wrapped"`: 32 passed.
  - A short probe script that called `requirement_items()` on bold-labelled numbered lines. I wrote it to `/tmp` and removed it afterwards.
  - I did not run the gate; its record `build/round-2.gate.md` reads PASS (`./check.sh --round`, round scope).
