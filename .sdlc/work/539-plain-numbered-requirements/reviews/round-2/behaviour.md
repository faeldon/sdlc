VERDICT: CHANGES

The rework handles both kept points, but it breaks a shape that used to work. A spec whose items open `1. **R1. Title.**` is now read as a plain list.

- CHANGE: plugins/factory/scripts/factory.py:495: `REQ_SHAPE_RE` no longer counts `1. **R1. Title.** text` as an `R<n>` item, because `REQ_LABEL` needs the bold closed right after the id. `REQ_ITEM_RE` at `HEAD` does count it. The section is therefore read as plain: item text now starts `**R1. Title.**`, and `change R2 to:` writes `2. <words> (changed by D1)`, which removes the `R2.` id and title. 72 of 299 `spec.md` versions in history that have `R<n>` items now read differently, one with 14 items where `HEAD` reads 12. This breaks the intent's "A spec holding any `R<n>` item reads exactly as it does today". Fix: make every `<n>.` line that `REQ_ITEM_RE` matches, including `**R<n>.` with the bold still open, count as an `R<n>` item. Have `_plain_words()` handle that opening without garbling it, for example `**R2. Title.** x` to `**Title.** x`, so an edit's words still can't unread a plain list. Add a test with `1. **R1. Title.** text` items.

## Notes

- **Kept point C1 (words that unread a plain list):** made. For every opening I tried, including `R2 (the list)`, `**R2 (list)**` and `R1 (save)`, a change and an add left the ids reading `R1`, `R2`, ….
- **Kept point C2 (indented wrapped lines):** made. With the lines `R1)`, `R1 (saving)`, `R1.`, `R1:` and `**R1**`, the plain path was taken, and move and drop kept all three ids.
- **History script:** `edge.py` exited 1 on its own assertion, at the first history spec affected by the failure above. `hist.py` then counted them all against `HEAD`'s reader.
- **Tests:** the change's plain, wrapped, amend, rewrite and move tests pass (93), so none of them covers the bold-title shape.
- **`checks.md`:** the change folder has none, and no `spec.md` (Tier 1).
- **Gate:** I relied on `build/round-2.gate.md` and did not rerun it.

## Evidence

```
$ uv run --group dev python $TMPDIR/beh539/edge.py $TMPDIR/beh539
$ uv run --group dev python $TMPDIR/beh539/hist.py
$ uv run --group dev pytest -q -n 1 tests/test_factory_loop.py -k "plain or wrapped or amend or rewrite or move"
```
