- KEPT: code: C1: plugins/factory/scripts/factory.py:3412: change or add words that open `R2 (list)`, `**R2 (list)**` or `R1 (save)` are written into a plain spec as given, and `requirement_items()` then returns no requirements at all
- KEPT: code: C2: plugins/factory/scripts/factory.py:491: an indented wrapped prose line that starts with an id counts as an `R<n>` item, so a plain spec reads as empty, or as one bogus `R1` when the line starts `R1.`

## Notes

**What I ran:** I read the diff of `factory.py` and `metrics.requirements()`. I then called `requirement_items()`, `rewrite_spec()` and `amend_spec()` directly on small plain specs, with no files written.

- **C1:** all three `(` forms returned `[]` after both change and add. The words `R2)`, `R2.`, `R2 says` and `**R2**` came through fine.
- **C1, one more form:** words `R2**` also returned `[]`. The builder's fix should cover every shape `REQ_SHAPE_RE` matches, not only the parenthesised one.
- **C2:** indented `R1)`, `R1 (saving)` and `R1:` lines made the factory read `[]` while metrics still read the items. An indented `R1.` line made the factory read only `['R1']`.
- **C2, for the builder to check:** `ITEM_START_RE` (line 493) also matches an indented `R<n>.` line. Once the section reads as plain, that line would still cut the item short in `requirement_items()`, so the test should assert the item's full text, not only the ids.
- **C2, not covered:** an unindented wrapped `R1) does.` also reads as `[]`. The change asks only about indented lines, and the suggested pattern would still match this one.

**Gate:** `build/round-1.gate.md` records a pass for `./check.sh --round` (scope `round`). I didn't run it, and the part of its output I saw doesn't show a test count.

**A slip on my side:** I left a stray `cat > /dev/null` in one probe command, so it hung and was moved to the background. I stopped only that `cat` process, which was my own, and the rest of the command then finished. The completion notice that arrived afterwards is for that command and changes nothing above.
